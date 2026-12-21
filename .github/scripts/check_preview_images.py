#!/usr/bin/env python3
"""Fail if a built page advertises a preview image that the build did not write.

Facebook, WhatsApp, Signal and others take the picture of a shared link from og:image. A
missing file breaks nothing visible on the site itself, and lychee does not look at meta
tags, so this is the only place it would be noticed.

    check_preview_images.py PUBLIC_DIR [BASE_URL]
"""

import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit


class PreviewImages(HTMLParser):
    def __init__(self):
        super().__init__()
        self.urls = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "meta" and "og:image" in (attrs.get("property"), attrs.get("name")):
            self.urls.append(attrs.get("content") or "")


def main(public, base_url="https://starship-factory.ch/"):
    public, host = Path(public), urlsplit(base_url).netloc
    checked, failed = 0, False
    for page in sorted(public.rglob("*.html")):
        parser = PreviewImages()
        parser.feed(page.read_text(encoding="utf-8"))
        for url in parser.urls:
            parts = urlsplit(url)
            if parts.netloc not in ("", host):
                continue  # served elsewhere, not part of this build
            checked += 1
            if not (public / unquote(parts.path).lstrip("/")).is_file():
                print(f"::error title=Preview image::{page.relative_to(public)}: {url} was not built")
                failed = True
    if not checked:
        print(f"::error title=Preview image::no og:image found in {public}: is it a finished build?")
        return 1
    print(f"{checked} preview image reference(s) checked.")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(*sys.argv[1:]))
