# Check the whole repo before a commit. Standard library only. Run from the repo root.
#
#   python scripts/check_repo.py
#
# It checks every skill (frontmatter, name matches folder, description, files it
# points to, eval files, trigger phrases, scripts that compile and run on their
# sample data), every agent, the
# two manifests, the README skill table, and the plain punctuation rule for prose.
import glob, json, os, re, subprocess, sys

errors, warnings = [], []
err, warn = errors.append, warnings.append


def frontmatter(path):
    text = open(path, encoding="utf-8").read()
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m:
        err("%s has no frontmatter" % path)
        return {}, text
    meta = {}
    for line in m.group(1).splitlines():
        k = re.match(r"^([a-z_-]+):\s*(.*)$", line)
        if k:
            meta[k.group(1)] = k.group(2).strip()
    return meta, text[m.end():]


def prose_lines(body):
    """Yield (line number, text) for prose only. Skips code blocks, tables and code spans."""
    fenced = False
    for n, line in enumerate(body.splitlines(), 1):
        if line.strip().startswith("```"):
            fenced = not fenced
            continue
        if fenced or line.lstrip().startswith("|"):
            continue
        line = re.sub(r"`[^`]*`", "", line)            # code spans
        line = re.sub(r"\]\([^)]*\)", "]", line)       # link targets
        line = re.sub(r"https?://\S+", "", line)
        yield n, line


def lint_prose(path, body):
    for n, line in prose_lines(body):
        text = re.sub(r"^\s*([-*]|\d+\.)\s+", "", line)   # list markers are not punctuation
        if re.search(r"[\u2014\u2013]| - |;", text):
            err("%s line %d has a dash or semicolon used as punctuation" % (path, n))
        if re.search(r"[A-Za-z\)\"]: ", text) or re.search(r"[A-Za-z]:\*?\*?$", text.rstrip()):
            err("%s line %d has a colon in prose" % (path, n))


skills = sorted(os.path.basename(os.path.dirname(p)) for p in glob.glob("skills/*/SKILL.md"))
for name in skills:
    base = "skills/%s" % name
    meta, body = frontmatter(base + "/SKILL.md")
    if meta.get("name") != name:
        err("%s name is %r, folder is %r" % (base, meta.get("name"), name))
    desc = meta.get("description", "")
    if not 80 <= len(desc) <= 1024:
        err("%s description is %d characters, allowed 80 to 1024" % (base, len(desc)))
    if "Use when" not in desc:
        err("%s description does not say when to use it" % base)
    for ref in set(re.findall(r"`((?:references|scripts|examples)/[A-Za-z0-9_./-]+)`", body)):
        if not os.path.exists(os.path.join(base, ref.rstrip("/"))):
            err("%s points to %s which does not exist" % (base, ref))
    for other in set(re.findall(r"`([a-z]+(?:-[a-z]+)+)`", body)):
        if other.endswith(("-seo", "-audit", "-research", "-map", "-brief", "-qa", "-refresh", "-linking",
                           "-markup", "-migration", "-building", "-reporting", "-writing", "-sources",
                           "-analysis", "-diagnosis", "-strategy")) and other not in skills:
            err("%s names the skill %s which is not in this repo" % (base, other))
    lint_prose(base + "/SKILL.md", body)
    for ref in glob.glob(base + "/references/*.md"):
        lint_prose(ref, open(ref, encoding="utf-8").read())
    try:
        ev = json.load(open(base + "/evals/evals.json", encoding="utf-8"))
        if ev["skill_name"] != name or not ev["evals"]:
            err("%s evals.json has the wrong skill name or no cases" % base)
    except Exception as e:
        err("%s evals.json %s" % (base, e))
    try:
        tr = json.load(open(base + "/evals/triggers.json", encoding="utf-8"))
        if len(tr["should_trigger"]) < 5 or len(tr["should_not_trigger"]) < 3:
            err("%s triggers.json needs 5 phrases that trigger and 3 that do not" % base)
        for row in tr["should_not_trigger"]:
            g = row["goes_to"]
            if g != "none" and not g.startswith("sibling:") and g not in skills:
                err("%s triggers.json sends a phrase to %s which is not a skill here" % (base, g))
            if g == name:
                err("%s triggers.json sends a should not phrase to itself" % base)
    except Exception as e:
        err("%s triggers.json %s" % (base, e))
    for script in glob.glob(base + "/scripts/*.py"):
        try:
            compile(open(script, encoding="utf-8").read(), script, "exec")
        except SyntaxError as e:
            err("%s does not compile. %s" % (script, e))
    if "\n## Example" not in body:
        warn("%s has no worked example" % base)

# Run every script on the sample data that ships with it. Exit code 1 means the
# script found blockers in the sample, which is what the samples are for.
SMOKE = {
    "topic-research/scripts/score_topics.py": ["examples/candidates.csv"],
    "programmatic-seo/scripts/check_dataset.py": ["examples/industries.csv", "--key", "industry", "--need", "pay_rules,customers", "--min-unique", "4"],
    "link-building/scripts/anchor_mix.py": ["examples/backlinks.csv", "--brand", "Acme Books,Acme", "--domain", "acme.example", "--keywords", "best accounting software"],
    "local-seo/scripts/check_nap.py": ["examples/listings.csv", "--name", "Example Dental Care", "--address", "14 Market Street, Springfield, IL 62701", "--phone", "(217) 555-0142"],
    "competitor-analysis/scripts/serp_share.py": ["examples/results.csv", "--me", "myshop.example"],
    "on-page-seo/scripts/page_elements.py": ["examples/page.html", "--query", "correct standing desk height", "--compare", "examples/rival-1.html", "examples/rival-2.html"],
    "content-qa/scripts/check_draft.py": ["examples/draft.md", "--query", "how long do solar panels last"],
    "topical-map/scripts/check_map.py": ["examples/topical-map.csv"],
    "keyword-research/scripts/check_keyword_map.py": ["examples/keyword-map.csv"],
    "site-audit/scripts/crawl_triage.py": ["examples/crawl.csv", "--sitemap", "examples/sitemap-urls.txt", "--money", "examples/money.txt"],
    "technical-seo/scripts/check_page.py": ["https://shop.example/running-shoes/?color=blue", "--html", "examples/filter-page.html"],
    "site-migration/scripts/check_redirect_map.py": ["examples/redirect-map.csv", "--live", "examples/new-urls.txt"],
    "schema-markup/scripts/check_jsonld.py": ["examples/product-page.html"],
    "international-seo/scripts/check_hreflang.py": ["examples/hreflang.csv"],
    "internal-linking/scripts/link_graph.py": ["examples/links.csv", "--home", "https://example.com/", "--pages", "examples/pages.txt"],
    "image-seo/scripts/check_images.py": ["examples/product-page.html"],
    "keyword-research/scripts/group_by_serp.py": ["examples/serps.csv"],
    "content-refresh/scripts/gsc_quick_wins.py": ["examples/gsc-export.csv"],
    "traffic-drop-diagnosis/scripts/gsc_compare.py": ["examples/pages-before.csv", "examples/pages-after.csv"],
}
ran = 0
for script in sorted(glob.glob("skills/*/scripts/*.py")):
    key = script.replace(os.sep, "/")[len("skills/"):]
    if key not in SMOKE:
        err("%s has no sample run in scripts/check_repo.py" % script)
        continue
    skill_dir = os.path.join("skills", key.split("/")[0])
    r = subprocess.run([sys.executable, os.path.join("scripts", os.path.basename(script))] + SMOKE[key],
                       cwd=skill_dir, capture_output=True, text=True, encoding="utf-8")
    if r.returncode not in (0, 1) or "Traceback" in r.stderr or not r.stdout.startswith("# "):
        err("%s failed on its sample data. %s" % (script, r.stderr.strip()[-200:]))
    ran += 1

for path in sorted(glob.glob("agents/*.md")):
    meta, body = frontmatter(path)
    if meta.get("name") != os.path.basename(path)[:-3]:
        err("%s name does not match the file name" % path)
    if not meta.get("description"):
        err("%s has no description" % path)
    lint_prose(path, body)

readme = open("README.md", encoding="utf-8").read()
lint_prose("README.md", readme)
for name in skills:
    if "| `%s` |" % name not in readme:
        err("README skill table has no row for %s" % name)
listed = set(re.findall(r"^\| `([a-z-]+)` \|", readme, re.M))
for name in sorted(listed - set(skills) - {os.path.basename(p)[:-3] for p in glob.glob("agents/*.md")}):
    err("README lists %s which is not a skill" % name)
m = re.search(r"## The (\d+) SEO skills", readme)
if not m or int(m.group(1)) != len(skills):
    err("README heading count does not match %d skills" % len(skills))
for target in re.findall(r"\]\((?!https?://|#)([^)]+)\)", readme):
    if not os.path.exists(target):
        err("README links to %s which does not exist" % target)

try:
    plugin = json.load(open(".claude-plugin/plugin.json", encoding="utf-8"))
    market = json.load(open(".claude-plugin/marketplace.json", encoding="utf-8"))
    if plugin["version"] != market["plugins"][0]["version"]:
        err("plugin.json and marketplace.json versions differ")
    if plugin["name"] != market["plugins"][0]["name"]:
        err("plugin.json and marketplace.json names differ")
except Exception as e:
    err("manifest %s" % e)

for w in warnings:
    print("warning.", w)
for e in errors:
    print("ERROR.", e)
print("Skills %d. Agents %d. Scripts run on sample data %d. Errors %d. Warnings %d." % (len(skills), len(glob.glob("agents/*.md")), ran, len(errors), len(warnings)))
sys.exit(1 if errors else 0)
