#!/usr/bin/env python3
"""Post new blog posts to Instagram and the Facebook Page, from the feed Hugo prepares.

Hugo does the content work: layouts/tags/term.rss.xml turns every blog post tagged with
params.social_media.tag into a feed item with a finished caption, an Instagram-ready JPEG and
the text for Facebook. This script only validates that feed and talks to the Graph API.
Standard library only, so the workflow needs no install step.

    social_media.py check FEED [--public DIR]   validate a built feed; used on pull requests
    social_media.py publish [--feed URL|FILE]   post every item that is not online yet

How "new" is decided: the account itself is the record of what was posted. Every caption
contains the post's permalink, so an item whose permalink already appears in one of the
account's recent captions is skipped. That makes publish idempotent — it can run after
every deploy, on a schedule and by hand without ever posting twice, and an item that
failed (or whose page was not live yet) is simply picked up by the next run. Nothing is
written back to the repository.

The Facebook Page works the same way and is checked separately: every Page post contains
the permalink too, so a failure on one network is retried there without reposting on the
other. Facebook is skipped entirely while FB_PAGE_ID is unset.

As a guard against mass-posting (e.g. someone tags old posts, or edits the link out of a
caption on Instagram), only items dated within --max-age-days are considered.

Environment for publish:
    IG_USER_ID        Instagram professional account ID
    META_ACCESS_TOKEN token with instagram_content_publish (never printed)
    IG_API_HOST       graph.facebook.com (Facebook Login / System User token, default)
                      or graph.instagram.com (Instagram Login token)
    META_API_VERSION  Graph API version, default v26.0
    FB_PAGE_ID        Facebook Page ID; optional, switches Facebook posting on. Uses
                      META_ACCESS_TOKEN, which must then be a System User token that also
                      has pages_manage_posts
"""

import argparse
import email.utils
import http.client
import json
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from dataclasses import dataclass
from datetime import datetime, timedelta, timezone
from pathlib import Path

DEFAULT_FEED = "https://starship-factory.ch/tags/social-media/index.xml"
MEDIA_NS = "{http://search.yahoo.com/mrss/}"

# Instagram's limits for single-image feed posts.
MAX_CAPTION = 2200
MAX_HASHTAGS = 30
MIN_WIDTH, MAX_WIDTH = 320, 1440
MIN_RATIO, MAX_RATIO = 4 / 5, 1.91

# How many of an account's latest posts are searched for an item's permalink.
MEDIA_LOOKBACK = 200
USER_AGENT = "starship-factory-social-media/1.0 (+https://github.com/starshipfactory/starshipfactory.github.io)"


@dataclass
class Item:
    title: str
    link: str
    published: datetime
    caption: str
    facebook: str
    image: str | None
    width: int | None
    height: int | None


def parse_feed(xml_text):
    root = ET.fromstring(xml_text)
    items = []
    for node in root.iterfind("channel/item"):
        enclosure = node.find("enclosure")
        media = node.find(f"{MEDIA_NS}content")
        items.append(Item(
            title=(node.findtext("title") or "").strip(),
            link=(node.findtext("link") or "").strip(),
            published=email.utils.parsedate_to_datetime(node.findtext("pubDate")),
            caption=node.findtext("description") or "",
            facebook=node.findtext(f"{MEDIA_NS}description") or "",
            image=enclosure.get("url") if enclosure is not None else None,
            width=int(media.get("width")) if media is not None else None,
            height=int(media.get("height")) if media is not None else None,
        ))
    return items


def problems(item):
    """Everything about an item that Instagram would reject."""
    found = []
    if not item.caption.strip():
        found.append("empty caption")
    if len(item.caption) > MAX_CAPTION:
        found.append(f"caption is {len(item.caption)} characters, Instagram allows {MAX_CAPTION}")
    hashtags = len(re.findall(r"(?<!\S)#\w", item.caption))
    if hashtags > MAX_HASHTAGS:
        found.append(f"caption has {hashtags} hashtags, Instagram allows {MAX_HASHTAGS}")
    if item.link not in item.caption:
        found.append("caption does not contain the permalink, so duplicates cannot be detected")
    if not item.image:
        found.append("no JPEG enclosure: give the post an `images` entry or a JPEG/PNG/WebP image")
    elif not (item.width and item.height):
        found.append("enclosure has no media:content width/height")
    else:
        if not MIN_WIDTH <= item.width <= MAX_WIDTH:
            found.append(f"image is {item.width}px wide, Instagram needs {MIN_WIDTH}-{MAX_WIDTH}")
        ratio = item.width / item.height
        if not MIN_RATIO - 0.005 <= ratio <= MAX_RATIO + 0.005:
            found.append(f"image aspect ratio {ratio:.2f} is outside 0.8-1.91")
    return found


def facebook_problems(item):
    if item.link not in item.facebook:
        return ["Facebook text does not contain the permalink, so duplicates cannot be detected"]
    return []


def marker(link):
    """The part of a permalink that identifies the post inside a caption. The trailing
    slash stays, so /2026/09/19/foo/ does not also match /2026/09/19/foo-2/."""
    return link.split("://", 1)[-1]


# ---------------------------------------------------------------------------- check


def cmd_check(args):
    feed = Path(args.feed)
    if not feed.exists():
        print(f"{feed} does not exist: no post is tagged for social media. Nothing to check.")
        return 0
    items = parse_feed(feed.read_text(encoding="utf-8"))
    failed = False
    for item in items:
        found = problems(item) + facebook_problems(item)
        if item.image and args.public:
            local = Path(args.public) / urllib.parse.urlparse(item.image).path.lstrip("/")
            if not local.exists():
                found.append(f"enclosure {item.image} was not built (expected {local})")
        status = "FAIL" if found else "ok"
        print(f"[{status}] {item.title} — {item.link}")
        for problem in found:
            print(f"::error title=Social media feed::{item.title}: {problem}")
        failed |= bool(found)
    print(f"{len(items)} item(s) checked.")
    return 1 if failed else 0


# -------------------------------------------------------------------------- publish


class GraphError(Exception):
    pass


class Graph:
    def __init__(self, host, version, token):
        self.base = f"https://{host}/{version}"
        self.token = token

    def call(self, method, path_or_url, params=None):
        params = dict(params or {}, access_token=self.token)
        is_url = path_or_url.startswith("https://")
        url = path_or_url if is_url else f"{self.base}/{path_or_url}"
        # For error messages, which must never contain the URL: it can carry the token.
        what = f"{method} {'next page' if is_url else path_or_url}"
        data = None
        if method == "GET":
            url = f"{url}{'&' if '?' in url else '?'}{urllib.parse.urlencode(params)}"
        else:
            data = urllib.parse.urlencode(params).encode()
        request = urllib.request.Request(url, data=data, method=method, headers={"User-Agent": USER_AGENT})
        # Every failure becomes a GraphError, so that it stays confined to one network.
        try:
            with urllib.request.urlopen(request, timeout=60) as response:
                result = json.load(response)
        except urllib.error.HTTPError as error:
            try:
                detail = json.load(error).get("error", {})
                message = f"{detail.get('type')}: {detail.get('message')} (code {detail.get('code')})"
            except (ValueError, AttributeError, OSError, http.client.HTTPException):
                message = error.reason
            raise GraphError(f"{what} failed: HTTP {error.code} {message}") from None
        except OSError as error:  # DNS failure, timeout, dropped connection
            raise GraphError(f"{what} failed: {error}") from None
        except http.client.HTTPException as error:  # the text of InvalidURL quotes the URL
            raise GraphError(f"{what} failed: {type(error).__name__}") from None
        except ValueError:
            raise GraphError(f"{what} failed: the response is not JSON") from None
        if not isinstance(result, dict):
            raise GraphError(f"{what} failed: unexpected response")
        return result

    def create(self, path, params):
        """POST that creates an object; returns its ID."""
        created = self.call("POST", path, params).get("id")
        if not created:
            raise GraphError(f"POST {path} returned no ID")
        return created

    def recent(self, path, fields):
        """The newest MEDIA_LOOKBACK entries of a paged edge."""
        entries = []
        page = self.call("GET", path, {"fields": fields, "limit": 50})
        while True:
            entries += page.get("data", [])
            next_url = page.get("paging", {}).get("next")
            if not next_url or len(entries) >= MEDIA_LOOKBACK:
                return entries
            # The next URL already carries the token; strip it so call() adds it once.
            parts = urllib.parse.urlsplit(next_url)
            query = [(k, v) for k, v in urllib.parse.parse_qsl(parts.query) if k != "access_token"]
            page = self.call("GET", urllib.parse.urlunsplit(parts._replace(query=urllib.parse.urlencode(query))))


class Instagram:
    name = "Instagram"
    problems = staticmethod(problems)

    def __init__(self, graph, user_id):
        self.graph = graph
        self.user_id = user_id

    def recent_texts(self):
        return [media.get("caption") or "" for media in self.graph.recent(f"{self.user_id}/media", "caption")]

    @staticmethod
    def urls(item):
        return [item.link, item.image]

    @staticmethod
    def preview(item):
        return f"image: {item.image}", item.caption

    def post(self, item):
        container = self.graph.create(f"{self.user_id}/media", {"image_url": item.image, "caption": item.caption})
        # Instagram fetches and processes the image asynchronously; publishing before
        # the container is FINISHED fails.
        for _ in range(20):
            status = self.graph.call("GET", container, {"fields": "status_code"}).get("status_code")
            if status == "FINISHED":
                break
            if status in ("ERROR", "EXPIRED"):
                raise GraphError(f"media container {container} ended in status {status}")
            time.sleep(3)
        else:
            raise GraphError(f"media container {container} not ready after 60s")
        media_id = self.graph.create(f"{self.user_id}/media_publish", {"creation_id": container})
        try:
            return self.graph.call("GET", media_id, {"fields": "permalink"}).get("permalink", media_id)
        except GraphError:
            return media_id  # The post is online; only the link for the log is missing.


class Facebook:
    name = "Facebook"
    problems = staticmethod(facebook_problems)

    def __init__(self, graph, page_id):
        self.graph = graph
        self.page_id = page_id

    def recent_texts(self):
        # A Page is read and written with its own token, derived from the System User's.
        token = self.graph.call("GET", self.page_id, {"fields": "access_token"}).get("access_token")
        if not token:
            raise GraphError("no Page access token: is the Page assigned to the System User?")
        self.graph.token = token
        texts = []
        # The attached link also catches posts someone shared on the Page by hand.
        for post in self.graph.recent(f"{self.page_id}/posts", "message,attachments{unshimmed_url}"):
            links = [a.get("unshimmed_url") or "" for a in post.get("attachments", {}).get("data", [])]
            texts.append("\n".join([post.get("message") or "", *links]))
        return texts

    @staticmethod
    def urls(item):
        return [item.link]

    @staticmethod
    def preview(item):
        return f"link: {item.link}", item.facebook

    def post(self, item):
        post_id = self.graph.create(f"{self.page_id}/feed", {"message": item.facebook, "link": item.link})
        return f"https://www.facebook.com/{post_id}"


def fetch(url):
    request = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(request, timeout=60) as response:
        return response.read().decode("utf-8")


def is_live(url):
    request = urllib.request.Request(url, method="HEAD", headers={"User-Agent": USER_AGENT})
    try:
        with urllib.request.urlopen(request, timeout=30) as response:
            return response.status == 200
    except (OSError, http.client.HTTPException):  # includes HTTP errors and timeouts
        return False


def env(name, default=""):
    """An environment variable without the whitespace that copy and paste tends to add."""
    return os.environ.get(name, "").strip() or default


def cmd_publish(args):
    if re.match(r"https?://", args.feed):
        # GitHub Pages sits behind a CDN that caches for up to ten minutes; right after
        # a deploy the cached feed may predate the new post. A unique query string
        # bypasses the cache.
        try:
            xml_text = fetch(f"{args.feed}?t={int(time.time())}")
        except urllib.error.HTTPError as error:
            if error.code != 404:
                raise
            # Hugo only renders the term page while at least one post carries the tag.
            print(f"{args.feed} does not exist: no post is tagged for social media. Nothing to do.")
            return 0
    else:
        xml_text = Path(args.feed).read_text(encoding="utf-8")
    items = parse_feed(xml_text)

    cutoff = datetime.now(timezone.utc) - timedelta(days=args.max_age_days)
    candidates = sorted((i for i in items if i.published >= cutoff), key=lambda i: i.published)
    print(f"{len(items)} item(s) in the feed, {len(candidates)} dated within the last {args.max_age_days} days.")
    if not candidates:
        return 0

    user_id, token = env("IG_USER_ID"), env("META_ACCESS_TOKEN")
    page_id = env("FB_PAGE_ID")
    version = env("META_API_VERSION", "v26.0")
    connected = bool(user_id and token)
    if not connected and not args.dry_run:
        print("::error::IG_USER_ID and META_ACCESS_TOKEN must be set to publish.")
        return 1

    networks = [Instagram(Graph(env("IG_API_HOST", "graph.facebook.com"), version, token), user_id)]
    if page_id:
        networks.append(Facebook(Graph("graph.facebook.com", version, token), page_id))
    else:
        print("FB_PAGE_ID is not set: skipping the Facebook Page.")

    # Every network runs, even if an earlier one failed.
    results = [publish_to(network, candidates, connected, args.dry_run) for network in networks]
    return 0 if all(results) else 1


def publish_to(network, candidates, connected, dry_run):
    """Post every candidate that is not on the network yet. Returns False on any failure."""
    print(f"\n{network.name}")
    texts = []
    if connected:
        try:
            texts = network.recent_texts()
        except GraphError as error:
            # Stop here: without the existing posts there is no way to tell what is new.
            print(f"::error title={network.name}::{error}")
            return False
        print(f"Checked the account's {len(texts)} most recent post(s) for existing links.")
    else:
        print("::warning::No credentials: dry run without the duplicate check.")

    ok = True
    for item in candidates:
        label = f"{item.title} — {item.link}"
        if any(marker(item.link) in text for text in texts):
            print(f"[skip] already on {network.name}: {label}")
            continue
        found = network.problems(item)
        if found:
            for problem in found:
                print(f"::error title={network.name}::{item.title}: {problem}")
            ok = False
            continue
        if not all(is_live(url) for url in network.urls(item)):
            # Not deployed (or not through the CDN) yet. The next run picks it up.
            print(f"::warning title={network.name}::not live yet, will retry on the next run: {label}")
            continue
        if dry_run:
            media, text = network.preview(item)
            print(f"[dry run] would post: {label}\n  {media}\n  text:\n"
                  + "\n".join(f"    {line}" for line in text.splitlines()))
            continue
        try:
            print(f"[posted] {label}\n  {network.post(item)}")
        except GraphError as error:
            print(f"::error title={network.name}::{item.title}: {error}")
            ok = False
    return ok


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    sub = parser.add_subparsers(dest="command", required=True)

    check = sub.add_parser("check", help="validate a built feed")
    check.add_argument("feed", help="path to the built feed, e.g. public/tags/social-media/index.xml")
    check.add_argument("--public", help="build output directory; verifies the JPEGs were written")
    check.set_defaults(run=cmd_check)

    publish = sub.add_parser("publish", help="post items that are not online yet")
    publish.add_argument("--feed", default=DEFAULT_FEED, help="feed URL or local file (default: the live German feed)")
    publish.add_argument("--max-age-days", type=int, default=30, help="ignore items older than this (default: 30)")
    publish.add_argument("--dry-run", action="store_true", help="print what would be posted, post nothing")
    publish.set_defaults(run=cmd_publish)

    args = parser.parse_args()
    sys.exit(args.run(args))


if __name__ == "__main__":
    main()
