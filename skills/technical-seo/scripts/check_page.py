#!/usr/bin/env python3
"""Check whether one URL can be crawled and indexed, from the raw HTML.
Standard library only.

Usage
    python check_page.py https://example.com/page/
    python check_page.py https://example.com/page/ --html saved-page.html

It follows redirects one hop at a time, reads robots.txt, the X-Robots-Tag
header, the meta robots tag, the canonical, the title, the H1 and hreflang, and
flags signals that disagree. With --html it reads a saved file and skips the
network, which is useful for a rendered copy saved from the browser.
"""
import argparse
import re
import sys
import urllib.error
import urllib.request
import urllib.robotparser
from html.parser import HTMLParser
from urllib.parse import urljoin, urlsplit

AGENT = "Mozilla/5.0 (compatible; seo-page-check/1.0)"


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        return None


class Head(HTMLParser):
    def __init__(self):
        super().__init__()
        self.title, self.in_title = "", False
        self.robots, self.canonicals, self.hreflang, self.h1 = [], [], [], 0

    def handle_starttag(self, tag, attrs):
        a = {k.lower(): (v or "") for k, v in attrs}
        if tag == "title":
            self.in_title = True
        elif tag == "h1":
            self.h1 += 1
        elif tag == "meta" and a.get("name", "").lower() in ("robots", "googlebot"):
            self.robots.append(a.get("content", "").lower())
        elif tag == "link":
            rel = a.get("rel", "").lower()
            if rel == "canonical":
                self.canonicals.append(a.get("href", ""))
            elif rel == "alternate" and a.get("hreflang"):
                self.hreflang.append(a["hreflang"])

    def handle_endtag(self, tag):
        if tag == "title":
            self.in_title = False

    def handle_data(self, data):
        if self.in_title:
            self.title += data


def fetch(url):
    opener = urllib.request.build_opener(NoRedirect)
    req = urllib.request.Request(url, headers={"User-Agent": AGENT})
    try:
        resp = opener.open(req, timeout=20)
    except urllib.error.HTTPError as err:
        resp = err
    return resp.status if hasattr(resp, "status") else resp.code, resp.headers, resp


def main():
    ap = argparse.ArgumentParser(description="Check whether one URL can be crawled and indexed.")
    ap.add_argument("url")
    ap.add_argument("--html", help="read this saved HTML file and skip the network")
    args = ap.parse_args()
    url, findings, facts = args.url, [], []
    header_robots = ""

    if args.html:
        body = open(args.html, encoding="utf-8-sig", errors="replace").read()
        facts.append(("Source", "saved file %s, network not used" % args.html))
        final = url
    else:
        hops, final = [], url
        for _ in range(10):
            try:
                status, headers, resp = fetch(final)
            except Exception as err:  # DNS, TLS, timeout
                sys.exit("Could not fetch %s. %s" % (final, err))
            hops.append((status, final))
            if status in (301, 302, 303, 307, 308) and headers.get("Location"):
                final = urljoin(final, headers["Location"])
                continue
            break
        facts.append(("Status chain", " > ".join("%d %s" % h for h in hops)))
        if len(hops) > 2:
            findings.append(("Major", "redirect chain of %d hops. Point the first URL straight at the last" % (len(hops) - 1)))
        if any(s in (302, 303, 307) for s, _ in hops[:-1]):
            findings.append(("Minor", "a temporary redirect is in the chain. Use 301 or 308 if the move is for good"))
        if status != 200:
            findings.append(("Blocker", "final status is %d, so the page cannot be indexed as it is" % status))
        if final.startswith("http://"):
            findings.append(("Major", "the final URL is served over HTTP. Redirect it to HTTPS with a 301"))
        header_robots = (headers.get("X-Robots-Tag") or "").lower()
        body = resp.read(2_000_000).decode("utf-8", errors="replace")
        parts = urlsplit(final)
        rp = urllib.robotparser.RobotFileParser()
        robots_url = "%s://%s/robots.txt" % (parts.scheme, parts.netloc)
        try:
            req = urllib.request.Request(robots_url, headers={"User-Agent": AGENT})
            rp.parse(urllib.request.urlopen(req, timeout=20).read().decode("utf-8", errors="replace").splitlines())
            allowed = rp.can_fetch("Googlebot", final)
            facts.append(("robots.txt", "allows Googlebot" if allowed else "blocks Googlebot"))
        except Exception:
            allowed = True
            facts.append(("robots.txt", "not found or not readable, so nothing is blocked"))

    page = Head()
    page.feed(body)
    meta_robots = ", ".join(page.robots)
    noindex = "noindex" in meta_robots or "noindex" in header_robots
    canonical = urljoin(final, page.canonicals[0]) if page.canonicals else ""
    facts += [
        ("X-Robots-Tag header", header_robots or ("not read" if args.html else "none")),
        ("Meta robots", meta_robots or "none"),
        ("Canonical", canonical or "none"),
        ("Title", "%s (%d characters)" % (page.title.strip(), len(page.title.strip())) if page.title.strip() else "none"),
        ("H1 count", str(page.h1)),
        ("Hreflang tags", str(len(page.hreflang))),
    ]

    if not args.html and not allowed and noindex:
        findings.append(("Blocker", "blocked in robots.txt and set to noindex. The noindex cannot be read. Allow the crawl and keep the noindex"))
    elif not args.html and not allowed:
        findings.append(("Major", "blocked in robots.txt. If this page should rank, remove the rule. If it should stay out of the index, allow the crawl and use noindex"))
    if len(page.canonicals) > 1:
        findings.append(("Blocker", "%d canonical tags. Search engines may ignore all of them" % len(page.canonicals)))
    if canonical and canonical.rstrip("/") != final.rstrip("/"):
        level = "Blocker" if noindex else "Major"
        note = " and the page is also noindex. Pick one goal for the URL" if noindex else ". This page asks not to be indexed in its own right. Confirm that is intended"
        findings.append((level, "canonical points to another URL" + note))
    elif noindex:
        findings.append(("Major", "noindex is set. Confirm this page should stay out of search"))
    if not canonical:
        findings.append(("Minor", "no canonical tag. Add one that points to this URL"))
    if not page.title.strip():
        findings.append(("Major", "no title tag"))
    if page.h1 != 1:
        findings.append(("Minor", "%d H1 headings in the raw HTML. One is the norm" % page.h1))

    print("# Page check for %s" % url)
    print()
    print("| Check | Found |")
    print("|---|---|")
    for row in facts:
        print("| %s | %s |" % row)
    print()
    order = {"Blocker": 0, "Major": 1, "Minor": 2}
    if findings:
        print("| Severity | Finding |")
        print("|---|---|")
        for f in sorted(findings, key=lambda f: order[f[0]]):
            print("| %s | %s |" % f)
    else:
        print("No conflicts found. The page returns 200, can be crawled, is indexable and names itself as canonical.")
    print()
    print("Limits. Raw HTML only. Tags added or changed by scripts are not seen. Compare with the rendered page in a URL inspection tool.")
    return 1 if any(f[0] == "Blocker" for f in findings) else 0


if __name__ == "__main__":
    sys.exit(main())
