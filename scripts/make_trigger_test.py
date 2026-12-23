# Build a routing test from every skills/*/evals/triggers.json, and score the answer.
#
#   python scripts/make_trigger_test.py prompt  > tmp/trigger-prompt.txt
#   claude -p --model sonnet < tmp/trigger-prompt.txt > tmp/trigger-answer.txt
#   python scripts/make_trigger_test.py score tmp/trigger-answer.txt
#
# The prompt lists every skill description and every phrase, and asks which skill
# should load for each phrase. A phrase that should trigger a skill must be routed
# to it. A phrase that should not trigger a skill must be routed somewhere else.
import glob, json, re, sys


def load():
    skills, cases = {}, []
    for f in sorted(glob.glob("skills/*/SKILL.md")):
        text = open(f, encoding="utf-8").read()
        name = re.search(r"^name: (.+)$", text, re.M).group(1).strip()
        skills[name] = re.search(r"^description: (.+)$", text, re.M).group(1).strip()
    for f in sorted(glob.glob("skills/*/evals/triggers.json")):
        d = json.load(open(f, encoding="utf-8"))
        for p in d["should_trigger"]:
            cases.append((p, d["skill_name"], True, d["skill_name"]))
        for row in d["should_not_trigger"]:
            cases.append((row["phrase"], d["skill_name"], False, row["goes_to"]))
    return skills, cases


def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else "prompt"
    skills, cases = load()
    if mode == "prompt":
        print("You route user requests to skills. Below are skill names with descriptions, then numbered user phrases.")
        print("For each phrase pick the ONE skill whose description fits best, or none if no skill fits.")
        print("Answer with one line per phrase in the form  number<TAB>skill-name  and nothing else.\n")
        print("SKILLS")
        for name, desc in skills.items():
            print("- %s: %s" % (name, desc))
        print("\nPHRASES")
        for i, c in enumerate(cases, 1):
            print("%d\t%s" % (i, c[0]))
        return
    answer = {}
    for line in open(sys.argv[2], encoding="utf-8", errors="replace"):
        m = re.match(r"\s*(\d+)\s*[\t:|. ]\s*`?([a-z0-9-]+)`?", line)
        if m:
            answer[int(m.group(1))] = m.group(2)
    ok, bad, soft = 0, [], 0
    for i, (phrase, skill, should, goes_to) in enumerate(cases, 1):
        got = answer.get(i, "missing")
        if should:
            good = got == skill
        else:
            good = got != skill
            if good and not goes_to.startswith("sibling") and goes_to != "none" and got != goes_to:
                soft += 1
        if good:
            ok += 1
        else:
            bad.append((skill, "should" if should else "should not", phrase, got))
    print("Cases %d. Correct %d. Wrong %d." % (len(cases), ok, len(bad)))
    print("Should not cases that avoided the skill but went somewhere other than expected %d." % soft)
    for row in bad:
        print("WRONG | %s | %s trigger | %s | routed to %s" % row)
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
