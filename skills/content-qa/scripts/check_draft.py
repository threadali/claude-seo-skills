#!/usr/bin/env python3
"""Count and point at problems in an article draft. Standard library only.

Usage
    python check_draft.py draft.md [--query "main search"] [--title "..."]
                          [--meta "..."] [--min 1200] [--max 1600]

The draft is Markdown. A title and description in frontmatter (title:,
description:) are used when the options are not given. The script points at
lines to read. It does not judge them.
"""
import argparse
import re
import sys

STOCK = ["delve", "landscape", "unlock", "elevate", "seamless", "robust", "leverage", "game changer", "game-changer",
         "game changing", "in today's", "it is important to note", "it's important to note", "when it comes to",
         "in conclusion", "moreover", "furthermore", "look no further", "whether you're", "dive in", "ever-evolving",
         "ever evolving", "testament to", "tapestry", "navigate the", "cutting-edge", "world of"]
VAGUE = ["many", "several", "various", "numerous", "a lot of", "significantly", "often", "most people", "some experts",
         "studies show", "research shows", "experts say", "it is known"]
GENERIC = {"click here", "here", "read more", "learn more", "this", "this page", "this article", "link", "more", "website"}
OWN = re.compile(r"\b(we tested|our (?:own )?(?:study|test|survey|data|research)|in our experience|we found|we measured)\b", re.I)


def plain(text):
    text = re.sub(r"!\[[^\]]*\]\([^)]*\)", "", text)
    text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", text)
    return re.sub(r"[*_`>#|]", " ", text)


def words(text):
    return re.findall(r"[^\W_]+(?:['\u2019.,%-][^\W_]+)*", plain(text))


def has(term, low):
    return re.search(r"(?<!\w)%s(?!\w)" % re.escape(term), low)


def main():
    ap = argparse.ArgumentParser(description="Point at problems in an article draft.")
    ap.add_argument("draft")
    ap.add_argument("--query", default="")
    ap.add_argument("--title")
    ap.add_argument("--meta")
    ap.add_argument("--min", type=int)
    ap.add_argument("--max", type=int)
    args = ap.parse_args()
    lines = open(args.draft, encoding="utf-8-sig").read().splitlines()
    meta, start = {}, 0
    if lines and lines[0].strip() == "---" and "---" in [l.strip() for l in lines[1:]]:
        start = [l.strip() for l in lines[1:]].index("---") + 2
        for l in lines[1:start - 1]:
            k, _, v = l.partition(":")
            meta[k.strip().lower()] = v.strip().strip("\"'")
    title = args.title or meta.get("title", "")
    desc = args.meta or meta.get("description", "")

    # Blocks. Each is (line number, kind, text) with kind h, p or skip.
    blocks, buf, at, fenced = [], [], 0, False
    for n, line in enumerate(lines[start:] + [""], start + 1):
        s = line.strip()
        if s.startswith("```"):
            fenced = not fenced
            continue
        if fenced:
            continue
        if not s or s.startswith("#"):
            if buf:
                blocks.append((at, "p", " ".join(buf)))
                buf = []
            if s.startswith("#"):
                blocks.append((n, "h", s))
        else:
            if not buf:
                at = n
            buf.append(s)

    flags = []
    heads = [(n, len(t) - len(t.lstrip("#")), t.lstrip("# ")) for n, k, t in blocks if k == "h"]
    paras = [(n, t) for n, k, t in blocks if k == "p"]
    total = sum(len(words(t)) for _, t in paras) + sum(len(words(t)) for _, _, t in heads)
    first = next((t for _, t in paras if not t.startswith(("!", "|", "-"))), "")
    n_first = len(words(first))

    if not title:
        flags.append(("Title", "-", "no title given"))
    elif not 50 <= len(title) <= 60:
        flags.append(("Title", "-", "%d characters. Ideally 50 to 60" % len(title)))
    if not desc:
        flags.append(("Meta description", "-", "none given"))
    elif not 140 <= len(desc) <= 160:
        flags.append(("Meta description", "-", "%d characters. Ideally 140 to 160" % len(desc)))
    if not 40 <= n_first <= 60:
        flags.append(("Opening", str(paras[0][0]) if paras else "-", "first paragraph is %d words. The direct answer is ideally 40 to 60" % n_first))
    if args.min and total < args.min or args.max and total > args.max:
        flags.append(("Length", "-", "%d words, range %s to %s" % (total, args.min or "any", args.max or "any")))
    h1 = [h for h in heads if h[1] == 1]
    if len(h1) != 1:
        flags.append(("Headings", "-", "%d H1 headings" % len(h1)))
    prev = 0
    for n, level, text in heads:
        if prev and level > prev + 1:
            flags.append(("Headings", str(n), "jumps from H%d to H%d at %r" % (prev, level, text)))
        prev = level
    if args.query:
        q = args.query.lower()
        for where, text in (("title", title), ("H1", h1[0][2] if h1 else ""), ("opening", first)):
            missing = [w for w in q.split() if len(w) > 3 and w not in text.lower()]
            if missing:
                flags.append(("Main search", "-", "%s lacks %s" % (where, ", ".join(missing))))

    for n, text in paras:
        low = plain(text).lower().replace("\u2019", "'")
        for term in STOCK:
            if has(term, low):
                flags.append(("Stock phrase", str(n), term))
        for term in VAGUE:
            if has(term, low):
                flags.append(("Vague word", str(n), term))
        for m in OWN.finditer(low):
            flags.append(("Own evidence claim", str(n), "%r. Is the raw data on file" % m.group(0)))
        if re.search(r"\u2014|\s\u2013\s|\s-\s", text) and not text.startswith(("-", "|")):
            flags.append(("Dash as a pause", str(n), "rewrite as two sentences"))
        for sent in re.split(r"(?<=[.!?])\s+", plain(text)):
            if len(words(sent)) > 35:
                flags.append(("Long sentence", str(n), "%d words, starts %r" % (len(words(sent)), " ".join(sent.split()[:6]))))
            figures = [f for f in re.findall(r"\d[\d,.]*\s?(?:%|percent|times|x\b)", sent)]
            if figures and not re.search(r"\]\(http|\[NEEDS PROOF|\b(19|20)\d\d\b", text):
                flags.append(("Figure with no source", str(n), "%s in %r" % (figures[0].strip(), " ".join(sent.split()[:8]))))
        for alt, _ in re.findall(r"!\[([^\]]*)\]\(([^)]*)\)", text):
            if not alt.strip():
                flags.append(("Image", str(n), "empty alt text"))
        for anchor, _ in re.findall(r"(?<!!)\[([^\]]*)\]\(([^)]*)\)", text):
            if anchor.strip().lower() in GENERIC:
                flags.append(("Anchor", str(n), "generic anchor %r" % anchor))

    links = re.findall(r"(?<!!)\[[^\]]*\]\(([^)]*)\)", "\n".join(t for _, t in paras))
    proof = sum(t.count("[NEEDS PROOF") for _, t in paras)
    print("# Draft check for %s" % args.draft.replace("\\", "/").split("/")[-1])
    print()
    print("| Measure | Value |")
    print("|---|---|")
    for row in (("Words", total), ("Title", "%d characters" % len(title)), ("Meta description", "%d characters" % len(desc)),
                ("First paragraph", "%d words" % n_first), ("Headings", len(heads)), ("Links", len(links)),
                ("Marked NEEDS PROOF", proof), ("Lines to read", len(flags))):
        print("| %s | %s |" % row)
    print()
    if flags:
        print("| Check | Line | Found |")
        print("|---|---|---|")
        for f in flags:
            print("| %s | %s | %s |" % f)
        print()
    print("Limits. These are pointers. A vague word can be right and a sourced figure can be wrong. Read the line before you score it.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
