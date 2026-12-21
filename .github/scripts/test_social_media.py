#!/usr/bin/env python3
"""Tests for social_media.py's publish command, against a fake Graph API. Nothing here
touches the network. Run with: python3 .github/scripts/test_social_media.py"""

import argparse
import contextlib
import http.client
import io
import json
import os
import tempfile
import unittest
import urllib.error
import urllib.parse
from datetime import datetime, timezone
from email.utils import format_datetime
from unittest import mock

import social_media

LINKS = [f"https://example.org/2026/01/0{n}/post-{n}/" for n in (1, 2)]


def feed():
    now = format_datetime(datetime.now(timezone.utc))
    items = "".join(f"""<item><title>Post</title><link>{link}</link><pubDate>{now}</pubDate>
        <description>caption {link}</description>
        <media:description type="plain">facebook {link}</media:description>
        <enclosure url="https://example.org/a.jpg" type="image/jpeg"/>
        <media:content url="https://example.org/a.jpg" width="1080" height="1080"/></item>"""
                    for link in LINKS)
    return f'<rss xmlns:media="http://search.yahoo.com/mrss/"><channel>{items}</channel></rss>'


class Response(io.BytesIO):
    status = 200


class FakeMeta:
    """Stands in for urlopen. `fail` maps "METHOD path" to an exception or a raw body."""

    def __init__(self):
        self.instagram, self.facebook, self.fail = [], [], {}
        self.page_token = "PAGE-TOKEN"
        self.site_error = None

    def urlopen(self, request, timeout=None):
        url = urllib.parse.urlsplit(request.full_url)
        if url.netloc != "graph.facebook.com":
            if self.site_error:
                raise self.site_error
            return Response()
        path = url.path.split("/", 2)[2]
        query = url.query if request.method == "GET" else request.data.decode()
        call = f"{request.method} {path}"
        failure = self.fail.get(call)
        if isinstance(failure, Exception):
            raise failure
        body = failure or json.dumps(self.answer(call, dict(urllib.parse.parse_qsl(query)))).encode()
        return Response(body)

    def answer(self, call, params):
        page_call = call.startswith(("GET PAGE/", "POST PAGE/"))
        assert params["access_token"] == ("PAGE-TOKEN" if page_call else "SYSTEM-TOKEN"), call
        if call == "GET IG/media":
            return {"data": [{"caption": text} for text in self.instagram]}
        if call == "POST IG/media":
            self.pending = params["caption"]
            return {"id": "CONTAINER"}
        if call == "GET CONTAINER":
            return {"status_code": "FINISHED"}
        if call == "POST IG/media_publish":
            self.instagram.append(self.pending)
            return {"id": "MEDIA"}
        if call == "GET MEDIA":
            return {"permalink": "https://www.instagram.com/p/MEDIA/"}
        if call == "GET PAGE":
            return {"id": "PAGE", **({"access_token": self.page_token} if self.page_token else {})}
        if call == "GET PAGE/posts":
            if "after" not in params:  # an empty first page, so paging is always exercised
                return {"data": [], "paging": {"next": "https://graph.facebook.com/v26.0/PAGE/posts"
                                                       "?access_token=PAGE-TOKEN&after=1"}}
            return {"data": self.facebook}
        if call == "POST PAGE/feed":
            self.facebook.append({"message": params["message"]})
            return {"id": "PAGE_1"}
        raise AssertionError(f"unexpected call: {call}")


class PublishTest(unittest.TestCase):
    def setUp(self):
        self.meta = FakeMeta()

    def publish(self, dry_run=False, **environment):
        variables = {"IG_USER_ID": "IG", "META_ACCESS_TOKEN": "SYSTEM-TOKEN", "FB_PAGE_ID": "PAGE", **environment}
        output = io.StringIO()
        with tempfile.NamedTemporaryFile("w", suffix=".xml", encoding="utf-8") as file, \
                mock.patch.dict(os.environ, variables, clear=True), \
                mock.patch("urllib.request.urlopen", self.meta.urlopen), \
                contextlib.redirect_stdout(output):
            file.write(feed())
            file.flush()
            code = social_media.cmd_publish(argparse.Namespace(feed=file.name, max_age_days=30, dry_run=dry_run))
        self.output = output.getvalue()
        self.assertNotIn("TOKEN", self.output)
        return code

    def assert_posted(self, instagram_count, facebook_count):
        self.assertEqual((len(self.meta.instagram), len(self.meta.facebook)), (instagram_count, facebook_count))

    def test_posts_to_both_once(self):
        self.assertEqual(self.publish(), 0)
        self.assert_posted(2, 2)
        self.assertIn("https://www.facebook.com/PAGE_1", self.output)
        self.assertEqual(self.publish(), 0)
        self.assert_posted(2, 2)

    def test_dry_run_posts_nothing(self):
        self.assertEqual(self.publish(dry_run=True), 0)
        self.assert_posted(0, 0)

    def test_facebook_is_optional_and_catches_up(self):
        self.assertEqual(self.publish(FB_PAGE_ID=""), 0)
        self.assert_posted(2, 0)
        self.assertEqual(self.publish(), 0)
        self.assert_posted(2, 2)

    def test_links_shared_by_hand_are_not_posted_again(self):
        self.meta.facebook = [{"attachments": {"data": [{"unshimmed_url": link}]}} for link in LINKS]
        self.assertEqual(self.publish(), 0)
        self.assert_posted(2, 2)

    def test_instagram_failures_do_not_block_facebook(self):
        failures = {
            "timeout": TimeoutError("timed out"),
            "not JSON": b"<html>",
            "not an object": b"[]",
            "cut off": http.client.IncompleteRead(b""),
            "HTTP error": urllib.error.HTTPError("https://x/?access_token=SYSTEM-TOKEN", 400, "Bad Request", {},
                                                 io.BytesIO(b'{"error": {"message": "denied"}}')),
        }
        for name, failure in failures.items():
            with self.subTest(name):
                self.meta = FakeMeta()
                self.meta.fail["GET IG/media"] = failure
                self.assertEqual(self.publish(), 1)
                self.assert_posted(0, 2)

    def test_facebook_failure_is_retried_only_there(self):
        self.meta.fail["POST PAGE/feed"] = b"{}"
        self.assertEqual(self.publish(), 1)
        self.assert_posted(2, 0)
        self.meta.fail.clear()
        self.assertEqual(self.publish(), 0)
        self.assert_posted(2, 2)

    def test_nothing_is_posted_when_existing_posts_are_unreadable(self):
        self.meta.fail["GET PAGE/posts"] = TimeoutError("timed out")
        self.assertEqual(self.publish(), 1)
        self.assert_posted(2, 0)

    def test_page_not_assigned_to_system_user(self):
        self.meta.page_token = None
        self.assertEqual(self.publish(), 1)
        self.assert_posted(2, 0)

    def test_site_timeout_means_not_live_yet(self):
        self.meta.site_error = TimeoutError("timed out")
        self.assertEqual(self.publish(), 0)
        self.assert_posted(0, 0)
        self.assertIn("not live yet", self.output)

    def test_missing_permalink_is_not_a_failure(self):
        self.meta.fail["GET MEDIA"] = TimeoutError("timed out")
        self.assertEqual(self.publish(), 0)
        self.assert_posted(2, 2)

    def test_whitespace_in_settings_is_ignored(self):
        self.assertEqual(self.publish(IG_USER_ID=" IG\n", META_ACCESS_TOKEN="SYSTEM-TOKEN\n", FB_PAGE_ID="PAGE "), 0)
        self.assert_posted(2, 2)

    def test_invalid_url_does_not_leak_the_token(self):
        # Not mocked: http.client rejects the URL before it connects.
        with self.assertRaises(social_media.GraphError) as caught:
            social_media.Graph("graph.facebook.com", "v26.0", "SYSTEM-TOKEN").call("GET", "PA GE")
        self.assertNotIn("TOKEN", str(caught.exception))


if __name__ == "__main__":
    unittest.main()
