---
name: content-qa
description: Grade an SEO article or page draft before publishing, part by part with pass marks, check every claim against its proof, and judge honestly whether it beats the pages that rank, with the exact fix for each failure. Use when asked to review, proofread for SEO, quality check, grade or approve an article, blog post or landing page, check a draft before publishing, find why a draft is not ready, or run a pre publish checklist on headings, title, meta, links, images, schema and author details. For a page that is already live use on-page-seo. For trust and expertise across a site use eeat-audit.
metadata:
  version: 3.0.0
---

# Content QA

QA is a set of graders, not a proofread. Each part of the page is graded on its own against written checks, every claim is matched to its proof, and the page is compared with the pages that rank. Whoever wrote a part never grades it.

**Source.** Built from the working method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)) on client sites.

## Ground rules
- **Grade, do not rewrite.** Give the score, the quoted line and the exact fix. Rewrite only if asked, and then someone else regrades.
- **Quote or drop it.** A point with no quoted line is an opinion.
- **Never fill a gap.** If proof is missing, the claim fails. Do not go and invent a source or soften the grade.
- **If you wrote the draft in this conversation, say so.** Then grade in a fresh session or a separate agent that sees only the draft, the brief and this skill.
- **You recommend, a person approves.** Passing never publishes anything.
- **Never write "this will rank".**

## Where the facts come from
The brief's evidence plan first, then the raw data or document behind each claim, then the original source on the web. A second article that repeats a number is not proof of it. When the draft and its source disagree, quote both and return the draft. Do not choose.

## Start with the case
| Draft | Grade against | Extra care |
|---|---|---|
| With a brief | The brief first, then the defaults here | A good page that ignores the brief still goes back |
| No brief | Defaults, and say "no brief, graded against defaults" | Ask for the main search, or propose one |
| Service or landing page | Defaults, with the offer in place of the direct answer | Prices, guarantees and reviews need written approval |
| Health, money, legal, safety | Defaults plus a named, qualified reviewer | A missing reviewer is a hard fail |
| Refresh of a live page | What changed, and what must not change | Compare with the old version. Lost sections that earned clicks are a fail |
| Translated page | Native reading, local units and law | Claims true in one country may be false in another |
| Already live | `on-page-seo` instead | This skill is for drafts |

## Questions worth asking
1. Who is the named author, and is there a reviewer? Default. Marked as a hard fail until given.
2. Is there raw data behind "we" claims? Default. Those claims fail.

## The method

### Step 1. Run the counter
```
python scripts/check_draft.py draft.md --query "main search" --min 1200 --max 1600
```
It gives word count, title and meta length, heading order, stock phrases, vague words, figures with no source nearby, generic anchors and empty alt text, each with a line number. These are pointers. Read each line before scoring it, because "many" is sometimes the honest word.

### Step 2. Read it once as the reader
Before any scoring, read from top to bottom without stopping and write four lines. What the page told me. Where I got bored. What I still do not know. What I did not believe. These four lines often hold the real verdict.

### Step 3. Run the line checks, then grade each part
Work through `references/line-checks.md` first. It holds 92 lines in thirteen groups, from the brief to the leftovers, each with the fault and the fix, and marks which ones are hard fails. Group M has the lines for each type of content. Read in this order, because one kind of reading hides another.

1. **Against the brief,** with the brief open. Group A.
2. **For meaning,** headings and first sentences only. Groups B and C.
3. **For proof,** one claim at a time. Groups D and F, together with step 4.
4. **For numbers,** digits only. Group E.
5. **For language,** aloud. Group G.
6. **For parts and the page.** Groups H to K, then L last, on the version that will be published.

Then score.

Every part has hard fails (any one fails it) and checks scored 0, 1 or 2. A part passes with no hard fail, no check at 0, and a total at or above its pass mark. What earns 2, 1 and 0 on each check is written out in `references/graders.md`.

| Part | Checks | Hard fails | Pass |
|---|---|---|---|
| Intro | direct answer of 40 to 60 words, angle signalled, reader and scope clear, no wasted words, voice | invented fact, generic opener, no answer in the first 150 words | 8 of 10 |
| Each section | answers first, stands alone, concrete example, adds something, clean prose, right depth | unsourced number, off topic section, copied wording | 10 of 12 |
| FAQ | real questions with a source, direct first sentence, no repeats of the body, right length, useful order | invented question, contradicts the body, fewer than 3 or more than 12, a sales pitch as an answer | 8 of 10 |
| Table | earned by the content, units and dates in headers, specific cells, fair rows, readable on a phone | unsourced cell, unlabelled estimate, rows rigged for the product | 8 of 10 |
| Call to action | fits the stage, specific wording, proof nearby, honest limits, right place | offer the business did not approve, hard sell in the intro, two competing actions, fake urgency | 8 of 10 |
| Title and meta | title ideally 50 to 60 characters, meta ideally 140 to 160, specific, matches H1 and intent, clean URL | a promise the page does not keep, a duplicate of another page | 8 of 10 |
| Schema | right type, real author and publisher, true dates, matches visible text, no errors | marks up content that is not visible, fake author or rating | 8 of 10 |

A part the page does not have is "not needed", unless the brief asked for it.

Google sets no length limit and cuts a title to fit the width of the screen. About 60 characters is this skill's working value, and you can change it. A title over it scores 0 or 1 on length, never 2. A meta description under about 70 characters scores 0.

### Step 4. Check the evidence
List every checkable claim. Numbers, dates, names, comparisons, "first", "best", quotes, anything about law or health, and every "we".

| Claim says | Proof needed | Fails when |
|---|---|---|
| A figure | The original source with a year | The link goes to a page that only repeats it, or the figure is not there |
| A percentage from own data | Raw data, sample and date | Fewer than 30 items. Write "7 of 22" |
| "We tested", "our study" | Method and results on file | Nothing to show |
| An estimate | The word estimate and how it was made | It reads as a fact |
| Someone else's finding | Credit in the sentence | It is worded as ours |
| A quote | The person's yes, or a public record | Nobody can say where it was said |
| A comparison with a rival | A dated check of their public page | It is older than about three months |
| A date or "current" fact | Checked this month | It was true last year |

Open every source link. All must pass. One failed claim returns the draft.

### Step 5. On-page basics
- One H1. Headings in order, none skipped.
- Every link in the brief is present, in its section, with its anchor, and returns 200 with no redirect.
- No generic anchors such as "click here".
- A named author with a bio page, never "Admin".
- Every image that informs has alt text saying what it shows. Decorative ones have an empty alt.
- Self canonical, indexable, and set to join the sitemap.
- The URL is short and final. Changing it later costs a redirect.

### Step 6. Does it beat the pages that rank?
Compare with the three to five pages read for the brief, one row each.

| Row | Better | Worse |
|---|---|---|
| Intent and format fit | Fits the search more closely | Wrong page type |
| Must cover points | All, more clearly | Any missing |
| Questions answered | Answers one they leave open | Leaves one open that they answer |
| What we add | Something none has, with proof | Nothing |
| Evidence | Original or closer to the source | Weaker or older |
| Accuracy and freshness | Corrects something out of date | Behind on a fact |
| Useful extras | A tool, photo, table that does work | Decoration |
| Author | Named, qualified, checkable | Unnamed |
| Readability | Finds the answer faster | Slower |

Quote the evidence for each verdict. It passes with no "worse" on intent, must cover points or accuracy, and "better" on what we add plus at least two other rows. If the ranking pages were not available, write "not compared" and cap the verdict at "publish ready, not compared". Then one honest line on what content cannot beat, such as their links, brand and age.

### Step 7. Read it as a sceptic
- Would this page still make sense with the company name removed? Then it says nothing of its own.
- Could the intro open any article on the subject? Rewrite it.
- Does any paragraph repeat another in new words? Cut one.
- Does the page admit one real limit?
- Is there a sentence nobody would say aloud?

### Step 8. Give the verdict
| Verdict | When |
|---|---|
| **Publish ready** | Every part passes, every claim is proven, it beats the ranking pages |
| **Return with fixes** | Parts failed, but the angle and structure hold. List the fixes, regrade only failed parts |
| **Return now** | An invented fact, no author, wrong page type, or the angle has no proof. Back to the brief |

After two returns for the same fault, the brief is wrong, not the writer. Reopen `content-brief`.

## Places a quick pass misses
- Captions, table notes, alt text and the text inside images.
- The meta description, which often promises what an earlier draft had.
- Two numbers for one thing, one in the intro and one in a table.
- The FAQ contradicting the body.
- "This year" and "recently", which go stale without a date.
- A source link that opens but no longer holds the figure.
- Brief notes left in the draft, and `[NEEDS PROOF]` marks that survived.
- Units, spelling and prices for another country.

- A list numbered one to seven under a heading that says nine.
- The sentence after a cut claim, which still leans on it.
- A comparison where one side is priced per month and the other per year.
- Text in the CMS that is not in the document, such as the excerpt, the category and the sharing text.
- The last third of the draft. Writers and graders are both tired by then, so grade it first on the second pass.

## Judgement calls
| Situation | Do this |
|---|---|
| The draft is well written and one key claim has no proof | Return. Style never pays for proof |
| The draft breaks the brief and is better for it | Return with "change the brief", and let the person decide |
| The source is behind a paywall | Ask for a copy of the page. Not seen means not checked |
| Two good sources disagree | Give both with dates in the text, or leave the point out |
| The writer says "everyone knows this" | Then a source is easy to find. Ask for it |
| Every part is at its pass mark and only style points at 1 are left | Publish ready, with the list attached. Do not hold a sound page for taste |
| The owner wants it live today with a failed claim | Offer the version with that claim removed. It is often a two minute edit |
| You cannot tell whether a line is copied | Quote it, show the closest match, and ask the writer where it came from |

## How to write a fix
Say where, what is wrong and the new text. "Line 7. Generic opener. Replace with the answer from field 19 of the brief." Never "improve the intro". Order fixes by hard fails, failed claims, checks at 0, then checks at 1. Mark each with its effort, minutes or hours, and who can do it.

```
Weak   The evidence section needs work.
Good   D4, line 41. "Heat pumps cut bills by a third." The source covers homes that
       replaced electric heating only. Replace with "In homes that heated with
       electricity before, the study found bills about a third lower [link, year]."
       5 minutes, writer.
```

The figure above is illustrative. When a fault appears more than three times, write it once, give two examples and the line numbers of the rest. A writer who gets forty notes fixes the easy ones, so put the three that decide the verdict on top.

**Regrade.** Read the changed parts and the sentences next to them, run the script again, and repeat groups E and L on the whole draft, because edits create new clashes. Keep the old scores beside the new ones.

## Output
Save as `seo/qa-<slug>-<date>.md`. The score sheets are tables. The verdict and notes are short bullets.
1. Verdict in one line, then the three fixes that matter most.
2. One table per part. Check, score, quoted line, fix.
3. Evidence list. Claim, proof, result.
4. Comparison with ranking pages, or "not compared" and why.
5. Fix list in order, with effort.
6. Lines not checked, then limits.

The writer gets items 1, 2 and 5. The person who approves gets item 1, open proof with names and dates, and any claim that carries legal or safety risk.

## QA is done when
- Every line check that fits this type of content is marked, and no line marked HF has failed.
- Every part on the page has a score, and every score under 2 has a quoted line and a fix.
- Every claim is matched or failed, and every source link was opened.
- The comparison was made or marked as not made.
- A regrade covered every failed part.
- A named person gave the yes.

## Script
`scripts/check_draft.py` needs Python 3 and nothing else. Try it on `examples/draft.md`.

## Example
Two parts of a graded draft, then the verdict. The article is "How long do solar panels last". Illustrative data.

Intro, pass mark 8 of 10.

| Check | Score | Quoted line | Fix |
|---|---|---|---|
| Direct answer of 40 to 60 words | 0 | "In today's world, more homeowners than ever are turning to solar." | Open with the answer from the brief |
| Angle signalled | 1 | "We looked at our own installs." | Say what was looked at and how many |
| Reader and scope clear | 2 | "If you are pricing a system for your home" | none |
| No wasted words | 1 | "It is worth taking a moment to consider" | Cut |
| Voice | 2 | none | none |

Result. 6 of 10, a check at 0, and two hard fails (generic opener, no answer in the first 150 words). Fail.

Evidence list.

| Claim | Proof | Result |
|---|---|---|
| "Panels lose a little output each year" with a linked study | Link opened, figure and year match | Pass |
| "91 percent of our customers see no drop after ten years" | Own data, 11 systems | Fail. Under 30 items. Write "10 of 11 systems" |
| "We tested 40 panels" | No raw data on file | Fail. Remove or supply the data |

Verdict. Return with fixes. Rewrite the opening (30 minutes, writer), restate the percentage as a count (5 minutes), prove or remove the test claim (service manager), then regrade the intro and the evidence only.

## Illustration
Why "true" is not enough, using a sentence about a made up lighthouse.

| Draft line | Grade | Why |
|---|---|---|
| "Gull Point Lighthouse is one of the most loved sights on the coast." | 0 for adds something | True, and nobody needed it |
| "Gull Point Lighthouse is about 40 metres tall." | Fail on evidence | Height with or without the lamp room differs, and there is no source |
| "Gull Point Lighthouse is [height] metres tall to the top of the lamp room, according to its operator's site, checked in [month]." | 2 once filled in | States what is measured, by whom and when |

## Practical notes
- Tools that claim to spot AI writing are not evidence. Grade the sentence, not the author.
- Readability scores punish correct technical terms. Use them to find long sentences, not as a pass mark.
- Read numbers in a separate pass from words. Doing both at once misses both.
- At about 90 days compare the verdict with real positions and note where the grading was wrong, so the checks get better.

## Hand over to
`seo-article-writing` with the fix list when the draft goes back. `content-brief` when the angle or proof is the problem. `schema-markup` for the page data. `internal-linking` to add links into the new page on the day it goes live. `content-refresh` picks the page up later.

## Limits
Say whether there was a brief, whether the ranking pages were read, which sources could not be opened, and whether you also wrote the draft.
