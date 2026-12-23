#!/usr/bin/env python3
"""List every image in a saved HTML page with the problems that hurt image
search and page speed. Standard library only.

Usage
    python check_images.py page.html

It reads <img> tags in the file. Images set as CSS backgrounds are not seen,
which is also how search engines treat them.
"""
import os
import re
import sys
from html.parser import HTMLParser
from urllib.parse import urlsplit

GENERIC = re.compile(r"^(img|image|dsc|dscn|photo|pic|picture|screenshot|untitled|download|file)?[-_ ]?\d*$", re.I)
FILLER = ("image of", "picture of", "photo of", "graphic of", "img of")
OLD = (".jpg", ".jpeg", ".png", ".gif", ".bmp")


class Images(HTMLParser):
    def __init__(self):
        super().__init__()
        self.rows, self.in_picture, self.modern_source = [], False, False

    def handle_starttag(self, tag, attrs):
        a = {k.lower(): v for k, v in attrs}
        if tag == "picture":
            self.in_picture, self.modern_source = True, False
        elif tag == "source" and self.in_picture:
            if any(t in (a.get("type") or "") for t in ("webp", "avif")):
                self.modern_source = True
        elif tag == "img":
            a["_modern"] = self.in_picture and self.modern_source
            self.rows.append(a)

    def handle_endtag(self, tag):
        if tag == "picture":
            self.in_picture = False


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    parser = Images()
    parser.feed(open(sys.argv[1], encoding="utf-8-sig", errors="replace").read())
    print("# Image check")
    print()
    if not parser.rows:
        print("No <img> tags found. If images load by script or as CSS backgrounds, save the rendered page and run again.")
        return
    print("Images %d." % len(parser.rows))
    print()
    print("| # | File | Alt text | Problems |")
    print("|---|---|---|---|")
    clean = 0
    for i, a in enumerate(parser.rows, 1):
        src = a.get("src") or a.get("data-src") or ""
        name = os.path.basename(urlsplit(src).path)
        stem, ext = os.path.splitext(name)
        alt = a.get("alt")
        problems = []
        if alt is None:
            problems.append("no alt attribute")
        elif alt.strip() == "":
            problems.append("empty alt, right only if the image is decoration")
        else:
            if len(alt) > 125:
                problems.append("alt is %d characters, aim for under 125" % len(alt))
            if alt.lower().startswith(FILLER):
                problems.append("alt starts with filler words")
            if alt.strip().lower() in (stem.lower(), name.lower()):
                problems.append("alt is the file name")
            words = alt.lower().replace(",", " ").split()
            if len(words) >= 6 and len(set(words)) <= len(words) / 2:
                problems.append("alt repeats the same words")
        if not src:
            problems.append("no src")
        elif GENERIC.match(stem):
            problems.append("file name says nothing about the image")
        elif "_" in stem or " " in stem or "%20" in stem:
            problems.append("file name uses underscores or spaces, use hyphens")
        if not (a.get("width") and a.get("height")):
            problems.append("no width and height, the page can jump as it loads")
        if i == 1 and (a.get("loading") or "").lower() == "lazy":
            problems.append("first image is lazy loaded, it may be the largest element on screen")
        if i > 3 and (a.get("loading") or "").lower() != "lazy":
            problems.append("not lazy loaded, fine only if it shows without scrolling")
        if ext.lower() in OLD and not a["_modern"]:
            problems.append("%s with no WebP or AVIF version offered" % ext.lower().lstrip("."))
        if not a.get("srcset") and not a["_modern"]:
            problems.append("one size for every screen, no srcset")
        if not problems:
            clean += 1
        shown = "(none)" if alt is None else ('""' if alt == "" else alt)
        print("| %d | %s | %s | %s |" % (i, name or "(none)", shown, ". ".join(problems) if problems else "none"))
    print()
    print("Images with no problems %d of %d." % (clean, len(parser.rows)))
    print("Limits. This reads tags, not pixels. It cannot tell whether an alt text is true to the image, how heavy a file is or which image is largest on screen.")


if __name__ == "__main__":
    main()
