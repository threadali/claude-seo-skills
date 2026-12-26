---
name: content-brief
description: Write an SEO content brief that a writer can follow without guessing, built from a reading of the pages that rank, with the angle, structure, depth, an evidence plan for every claim, links from the live site, title, meta, FAQ and a length range. Use when asked for a content brief, an article brief, a writer brief, an outline for a blog post or landing page, heading structure for a keyword, or what to include so a page beats the ones that rank.
metadata:
  version: 3.0.0
---

# Content brief

A brief is the set of decisions made before anyone writes. Which angle, which sections, how deep, what proves each claim, which pages to link. The writer makes none of these decisions. Each one is offered as options with a recommended default, and the person picks.

**Source.** Built from the working method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)) on client sites.

## Ground rules
- **Never invent results.** If the ranking pages were not read, the brief says so on line 6 and its confidence drops to low.
- **Never ask a writer for a number the business cannot back.** Mark it `[NEEDS PROOF: ...]` and name who can supply it.
- **The person picks** the angle, the depth, the voice and the call to action. Show the options, recommend one, wait. If nobody can answer now, fill the brief with the recommended choice and mark each such line "suggested, not confirmed".
- **Learn from ranking pages, never copy** their headings, order or phrasing.
- **Health, money, legal and safety subjects** need a named, qualified reviewer in the brief before writing starts.

## Where the facts come from
1. The business. What it sells, approved facts, its own data, product documents.
2. The live results page and the pages on it.
3. Original studies, standards, official bodies, each with a year.
4. What people say in public. Used for wording and questions, never as proof.

If the business and a source disagree on a fact, stop and ask which is right. Do not average them.

## Start with the case
| Page type | What the brief must decide first | Sections readers expect |
|---|---|---|
| Guide or answer | The one line answer | Answer, why, how, exceptions, next step |
| How to | The end state, tools and time | What you need, steps, what goes wrong, check it worked |
| Comparison (A vs B) | Who should pick which | Verdict, table, one section per deciding factor, who each suits |
| Best list | The test and who ran it | Picks up front, how chosen, one block per pick with a weakness |
| Service or landing page | The offer and its proof | Offer, who for, what is included, price or how it is set, proof, process, questions |
| Category page | What helps a buyer choose | Products first, short help text, choosing guide, questions |
| Case study | The result that can be shown | Situation, what was done, result with dates, limits |
| Refresh of a live page | What stays | Keep list, change list, cut list |

Skeletons for each, with the job of every section, are in `references/page-types.md`.

## Questions worth asking
Ask at most three, with your recommended answer first.
1. Which angle? (after step 5, with the options shown)
2. Do you hold this proof, and who can send it? Default. Mark "need it" and plan a version that works without it.
3. What should the reader do next? Default. The action that fits the stage.

## Inputs
| Input | What it adds | If missing, write |
|---|---|---|
| Row from `seo/topical-map-<date>.csv` | Query group, reader, stage, parent, what we can add | no map row, restated in four lines |
| Live results, read or pasted | The floor to clear | results not read, confidence low |
| Search Console for the page or folder | Real wording, existing rankings | skipped: no access |
| Live sitemap | Links that exist | skipped: links are placeholders |
| Approved facts and product documents | Proof | skipped: every claim needs proof |

## The method

### Step 1. Check the site first
Look for a page that already ranks or was written for this query, through Search Console, the sitemap and a `site:` search with the main words.

| Found | Do this |
|---|---|
| A page at positions 1 to 20 for the query | Write an improvement brief for that page |
| A page on the query with no impressions | Improve it if the type is right, else replace and redirect |
| Two pages | Settle the clash with `topical-map` before briefing |
| Nothing | New page |

### Step 2. Read the pages that rank
Open the results for the main query in the right country. Skip ads, marketplaces and pages of a type you cannot build. Read three to five real competitors from top to bottom and fill one row each.

| Page | Type and format | Angle in one line | First screen says | Proof used | Date | Only this page has | Fails the reader at |
|---|---|---|---|---|---|---|---|

Then list subtopics down the side and pages across. A subtopic on most pages is "must cover". A subtopic on one page is optional. A question no page answers is your opening.

### Step 3. Read what people say
Forums, question sites, reviews and video comments. Collect ten to twenty lines in the words people used. Sort them into fears, confusions, regrets and questions left unanswered. Note where each came from.

### Step 4. Name the obvious angle
The one most ranking pages share, in one line. The page answers it briefly in the first screen because the reader expects it, then spends its length elsewhere.

### Step 5. Offer two to four unique angles
Places to look for one.
- Data only you hold.
- A reader the others ignore.
- A step they skip.
- A cost, limit or failure they do not admit.
- A belief most of them repeat that your evidence does not support.
- A simpler way to decide.

Give each a working title, one sentence, what it adds, the proof it needs and its risk. It must pass five tests.

| Test | Fails when |
|---|---|
| Differs from what ranks | You can swap in a competitor's title |
| We can prove it | The proof is "our experience" with nothing to show |
| Fits what we sell | The reader it attracts can never buy |
| Still serves the search | The answer to the query moves below the first screen |
| Lasts | It is out of date in a month, unless it is a news page |

Recommend one with a reason. The person picks.

### Step 6. Build the structure from your own questions
Write the questions the reader has, in the order they arise. Turn each into a heading that says what the section answers. For each heading give the job, the must include facts, the format (text, steps, table, picture) and a word range. Mark it "must cover" or "ours only". At least two sections are ours only.

Cut a section when removing it leaves the reader no worse off.

### Step 7. Set depth and voice
- **High level.** Decision makers. No code, one table, the verdict early.
- **Balanced.** Practitioners. Key settings, short examples.
- **Deep.** Specialists. Commands, edge cases, failure modes.

Offer two or three ways of telling it, such as a walk through, problem then fix, verdict first or myth check. Show two sentences of each in the brand's voice so the person picks by ear.

### Step 8. Plan the evidence
List every claim the page will lean on and give each a proof type, in this order of preference.
1. Our own small study, with method and raw data.
2. A cited study with our comment, credited to its authors and with a year.
3. An estimate, labelled, with its method shown.
4. A fact the business has approved in writing.
5. A named expert who agreed to be quoted.

Follow every borrowed figure back to the page that first published it. If the trail ends at another blog, the figure is not proven. A claim with no proof type is cut now, not at the end.

### Step 9. Choose the call to action
| Stage | Fits | Does not fit |
|---|---|---|
| Learning | Related guide, checklist, calculator | "Buy now" |
| Comparing | Comparison sheet, sample, short call | A hard discount |
| Buying | Quote, booking, basket | "Read more" |
| After purchase | Support, parts, review request | A first time offer |

Give wording and placement. One main action per page.

### Step 10. Plan the links
From the live sitemap only. Target URL, exact anchor, the section it sits in. One anchor per target. At least one link up to the parent. Then the other direction. Name two or three live pages that should link to this one, with the sentence to change. New pages often fail because that last part is forgotten.

### Step 11. Write the page details
- **Title.** Ideally 50 to 60 characters, main query near the front, one promise the page keeps.
- **Meta description.** Ideally 150 to 155 characters, what the reader gets.
- **Direct answer.** 40 to 60 words, inside the first 150 words, written out in full in the brief.
- **FAQ.** Three to eight real questions with their source, none already answered in the body.
- **Images.** Only where one adds information. Purpose, placement, alt text.
- **Length.** A range, never one number, built by adding up the sections.
- **Author.** A named person with a real bio, and a reviewer where the subject needs one.
- **Structured data.** The type for `schema-markup`.

### Step 12. Score the brief before you issue it
| Part | Points | Full marks |
|---|---|---|
| Intent and page type | 20 | Matches live results read this month |
| Angle | 20 | Passes all five tests and was picked by a person |
| Evidence plan | 20 | Every key claim has a proof type, and most are in hand |
| Structure | 15 | Each heading has a job, two are ours only |
| Answer and page details | 15 | Written out, not described |
| Links | 10 | In and out, live URLs, exact anchors |

Issue at 80 or more. Between 60 and 79 fix the weakest part first. Under 60 it is an outline, so call it that. A brief written without reading results cannot score over 10 for intent, so say what would raise it.

## Places a quick pass misses
- The query looks like a guide but half the results are tools or shops.
- The same page ranks because of its brand, not its content. Copying its shape will not help.
- The date in the results. Three pages from this month mean freshness matters here.
- Questions answered in the brief that the business is not allowed to answer (medical, legal, financial).
- Units, currency, seasons and law for the reader's country.
- What the sales team tells people that the page would contradict.

## Output
One file, `seo/brief-<slug>.md`, in the fixed numbered fields of `references/brief-template.md`. It is a form, so keep the field order. Put the angle options, the ranking page rows and the evidence list in it as tables. Above the form write five bullets. The answer in one line, the chosen angle, the two ours only sections, what proof is still missing and from whom, and the brief's score.

## The brief is done when
- Results were read live or pasted, with the date, or the brief says they were not.
- The site was checked for a page that already ranks.
- A person picked the angle, or it is marked "suggested, not confirmed".
- Every key claim has a proof type and a state.
- At least two sections are ones no ranking page has.
- Every link target is in the sitemap.
- The direct answer, title and meta description are written out.
- Length is a range.
- A person approved it before any draft.

## Example
A filled brief for "how long do solar batteries last" is in `references/example-brief.md`. Three things in it are worth copying. The answer is written before the article is (field 19). Each claim names its proof and whether you already hold it (field 14). The two sections no ranking page has are marked "ours only" in the structure (field 11).

## Illustration
Angles for a camping shop briefing "how to clean a cast iron skillet", with Lodge as the pan everyone knows. No results were read for this, so the obvious angle is marked as assumed.

| Angle | Adds | Proof it needs | Verdict |
|---|---|---|---|
| Obvious (assumed). Wash, dry, oil | Nothing new | none | Answer it in the first screen |
| Can you use soap or not | Settles an argument many owners have | The maker's own care page, quoted with a date | Good, and easy to prove |
| Cleaning it at a campsite with no sink | A reader the kitchen sites ignore | Photos from a real trip | Recommended. Fits what the shop sells |
| The science of seasoning | Depth | A cited source on how oil hardens | Later. Far from a sale |

## Practical notes
- Writers follow examples more than rules. One written sample paragraph saves a round of edits.
- Length barely affects whether a page is quoted by AI answers. Do not pad.
- Give the writer the raw links behind the evidence, not your summary of them.
- A brief over about four pages does not get read. Move the research to the end.

## Hand over to
`seo-article-writing` with `seo/brief-<slug>.md`. Then `content-qa` with the draft and the same brief. `schema-markup` with the field for structured data. `internal-linking` with the links in and out.

## Limits
Say whether results were read live, pasted or not at all, which proof is still missing, and which choices nobody has confirmed.
