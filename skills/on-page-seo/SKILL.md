---
name: on-page-seo
description: Optimise one live page for the search it should win, with a change sheet for the title tag, meta description, H1, URL, opening answer, headings, missing subtopics, images, internal links and schema, each change backed by what the top ranking pages do. Use when asked for on-page SEO, an on-page audit or checklist, to optimise a page or blog post for a keyword, why a page does not rank or is stuck on page two, to write or fix title tags and meta descriptions, to compare a page with competitors, or for a content gap analysis of a single URL.
metadata:
  version: 2.0.0
---

# On-page SEO

Take one published page and one search, find why the page loses to the ones above it, and return the exact changes. The work is a comparison, not a checklist run in a vacuum. Nothing is edited on the site. The person approves each change.

**Source.** Built from the working method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)) on client sites.

## Ground rules
- **One page, one main search.** If the page tries to win two different intents, split it or pick one.
- **Suggest, never publish.** Nothing changes on the live page before a clear yes. One yes can cover the whole sheet.
- **Never change a URL that ranks** without a redirect, a strong reason and a clear yes.
- **Never remove** a section that earns clicks or links before checking which queries it holds.
- **Never invent** results, prices, reviews or expertise to fill a gap. A gap the business cannot fill honestly stays open and is listed.
- **Never copy** a rival's headings or wording. Learn what they cover, then write it your way.
- **Never promise a ranking.** Say what each change makes possible and how to measure it.

## Where the facts come from
The live page for what is there. Search Console for which searches it already meets. The live results for what wins. The owner for what is true. If the page and the owner disagree on a price or a promise, that goes to the top of the sheet as a question.

## Start with the case
| Case | Sign | Main work |
|---|---|---|
| Never ranked | No impressions for the main search | Index check, page type, then coverage |
| Page two | Position about 11 to 20 | Find the cause first. Links and page type, then missing subtopics. Rewrite only if it answers badly |
| Bottom of page one | Position about 4 to 10 | Title, opening, one better section, links in |
| Top three, few clicks | Good position, low click rate | Title and description, or a feature above you |
| Was better | Fell over months | Go to `content-refresh` |
| Wrong page ranks | Another of your URLs shows | Settle the clash first with `keyword-research` |
| Product or category page | Shop results | Buyer facts first, see `ecommerce-seo` |
| Service page in one town | Map results on top | Add `local-seo` |

**What changes by page type.** The page type decides which lines of `references/checks.md` carry the most weight, and what "answer first" means.

| Page type | The first screen must hold | Look hardest at |
|---|---|---|
| Article or guide | The one line answer | Coverage, something of its own, sources |
| How to | The result, time and tools | Step order, warnings, what goes wrong |
| Comparison or best list | The pick for each kind of reader | How it was tested, weaknesses, price dates |
| Category | The products | Text above the grid, names buyers use, filters |
| Product | Name, price, stock, main picture | Own description, facts in text, reviews that are true |
| Service or landing | What, for whom, where, how to start | Proof, price, would it fit a rival |
| Town or area page | The service and the place | Real local detail, copies between towns |
| Home | What the business is | Whether it steals searches from sub pages |
| Software feature | The job it does | Words people search, real screens |

## Questions worth asking
1. Which search should this page win? Default. Propose one from its queries and mark it "suggested, not confirmed".
2. What should the reader do here? Default. The main button on the page.
3. Which facts may I state (price, time, area, guarantee)? Default. Only what the page already says.

## Data and what it adds
| Source | What it adds | If missing, write |
|---|---|---|
| Search Console, this page, 3 months | Queries it meets, position, click rate | skipped: no access, main search is a proposal |
| Rendered HTML of this page | Every element as bots see it | skipped: visible text only |
| Live results, read or pasted | Page type, features, rivals | skipped: results not read, confidence low |
| Backlinks to the URL | How much is not about content | skipped |

## How to use the check list
`references/checks.md` holds 104 lines in twelve groups, each with the fault and the fix. Run groups A and B first. If either fails, stop and report that, because polishing the title of a page of the wrong type wastes everyone's day. Then run C to K, then only the lines of L that match the page type.

Read before you tick. The script lists elements and missing words, and it cannot tell whether a section answers its heading. Open every tab and accordion, read the text, and copy the exact words into the sheet. One change can clear several lines, so merge them into one row.

## The method

### Step 1. Check the page can rank at all
It returns 200, is indexable, names itself as canonical, is in the sitemap, and related pages link to it. If any of these fail, that is the first change and the rest waits. Details live in `technical-seo`.

### Step 2. Read its own searches
Export the queries for this URL. Sort them into four groups.
- **Main search and its variants.** Is the page's position rising or falling?
- **Positions 4 to 20 for other questions.** Strengthen the section that answers each one.
- **Impressions for something the page never answers.** Add a section if the reader is the same, else note a new page.
- **Wrong intent.** Ignore.

### Step 3. Read the results
Note the page types in the top ten, the format of the top three, and every feature above the first plain result (ads, answer box, AI summary, map, shopping, video, questions).

| You find | Then |
|---|---|
| Most of the ten are a type you do not have | Say the page is the wrong type. Better copy will not fix it. Recommend the right one |
| Results split between two types | Keep yours if it is one of them |
| Features push results below the first screen | Aim for the feature, or accept fewer clicks and say so |
| All ten are household names | Look for a narrower search the page can win first |

### Step 4. Read three to five ranking pages in full
Pick pages of your type and size, not only the giants. For each note the promise in the title, what the first screen gives, its sections, its proof, its date, and the one thing it does best. If you cannot reach them, ask the person to paste them and lower the confidence of the sheet.

### Step 5. Build the gap table
First list what already works and must survive, such as sections that earn queries, exact terms and good lines. Then one row per subtopic, question or fact, matched by meaning. A point the page makes in other words is not a gap.

| Row is covered by | Name it | Action |
|---|---|---|
| Most of them, not by us | Must add | Add, in our own words with our own proof |
| Most of them and us, theirs is better | Improve | Say what makes theirs better, then fix that |
| Us only, and useful | Keep | Move it higher |
| Nobody, and we can prove it | Ours only | The reason to prefer this page |
| One of them | Optional | Add only if this reader needs it |
| Us only, and off the subject | Cut | Move it to its own page or remove it |

If you have saved copies of the pages, the script finds words most rivals use and yours never does. Each is a pointer to a subject, not a word to insert.

```
python scripts/page_elements.py page.html --query "main search" --compare rival1.html rival2.html
```

### Step 6. Go through the page elements
Check each one, then write the current value, the proposed value and the reason. The full tests, with faults and formulas for titles and openings, are in `references/elements.md`.

| Element | What good looks like |
|---|---|
| Title tag | The main search near the front, one promise the page keeps, no colon, unlike any other title on the site. Usually shows in full near 60 characters |
| Meta description | Says what the reader gets, ends with a reason to click. Usually shows about 150 characters, and search engines may rewrite it |
| URL | Short, lower case, hyphens, the subject in words |
| H1 | One, says the same thing as the title in the reader's words |
| Opening | A direct answer that reads in one breath, often 40 to 60 words, before anything else |
| Headings | Each says what its section answers, in a logical order, no skipped levels |
| Body | Covers the must add rows, numbers and names instead of vague words, a date and a named author |
| Images | Each adds information, with a clear file name and alt text. No key text locked inside |
| Links in | From related pages, descriptive anchor, in the body |
| Links out | To the parent and the next step, near the section that raises it |
| Structured data | The type that matches the page and the visible text. See `schema-markup` |
| Next step | One main action, visible without hunting |

### Step 7. Judge the page against this search
Say in words how the page stands on each part, strong, weak or missing, with the evidence.

| Part | Strong | Weak | Missing |
|---|---|---|---|
| Intent and page type | Same type and format as the winners | Right type, wrong format | Wrong type |
| Answer | Direct, first screen | Further down | None |
| Coverage | Every must add point | A gap or two | Most are absent |
| Something of its own | Proven and prominent | Buried | None |
| Title and description | Specific, right search | Search present, dull | Search absent |
| Structure and headings | Reads as an outline | Some vague | Styling only |
| Links in | Related pages with clear anchors | Few | Menu only, or none |

Then choose one conclusion and give the reason.
- **Leave the text.** It answers as well as the winners, so links, brand or age hold it back. Say so and send it to `link-building` or `internal-linking`.
- **Improve it.** Right type, with gaps you can name.
- **Rebuild it.** Wrong type, or most of it does not serve this search.

### Step 8. Order the changes
Blockers, then intent and page type, then the must add list, then title and opening, then links in, then images and data. Give each an effort. Minutes, hours or days. When several changes are small, make them on one day and note the date, so there is one before and one after.

## Places a quick pass misses
- The title shown in results, which may not be the one you wrote. If it differs, find out why before rewriting.
- Text inside tabs and accordions, and text that only appears on desktop.
- A second H1 in a logo, banner or pop-up.
- A date in the URL or title that has passed.
- Old facts in the meta description, alt text or structured data.
- Internal links that use the main search as anchor and point to another page.
- The comments, related posts and boilerplate that make up most of the page's text.
- The page seen on a phone, where the answer may start three screens down.
- Reused blocks (delivery notes, banners, author boxes) that still carry last year's offer on every page.
- A table or price inside a picture, which nobody updated when the text was.
- Carousel slides after the first, and the text on them.
- The sharing title and picture, which often belong to an older version.
- Button and form words, error messages and the thank you page.
- The breadcrumb, which may name a category the page left long ago.
- Reader comments that ask the question the page fails to answer. That is a free list of missing sections.

## Decisions that come up on most pages
| Situation | Do this |
|---|---|
| The page ranks for a better search than the one asked for | Say so with the numbers, and offer to change the target |
| Rivals cover a point that is wrong | Do not add it. Correct it in one line with a source |
| A must add row needs a fact nobody can supply | Leave it open in the questions list. Do not write around it |
| Two of your pages each win half the queries | Keep both only if the questions differ. Otherwise merge into the one with more links |
| The owner loves a section that earns nothing | Move it down first. Remove it only after a second look at the queries |
| The gap is links, not content | Write three small fixes and say plainly that `link-building` is the real work |
| Position is good and clicks are low | Look at the features above the result before blaming the title |
| Only one change is allowed | Choose the first failing row in step 8's order |

## Output
Save as `seo/onpage-<slug>-<date>.md`. The verdict and notes are short bullets. The change sheet and the gap table are tables.
1. Verdict in three sentences. Can the page rank, is it the right type, what is the biggest gap. Then leave, improve or rebuild.
2. Questions for the owner.
3. Change sheet.

| # | Element | Current | Proposed | Reason | Priority | Effort |
|---|---|---|---|---|---|---|

4. Gap table. Subtopic, us, ranking pages, action.
5. Text ready to paste for the title, description, H1 and opening. For a title offer two or three choices and say which you would pick.
6. What to measure.
7. Lines not checked and why, then limits.

**How a row is written.** Current holds the exact text, copied. Proposed holds the finished text, not advice. Reason names a page, a query or a check id.

```
Weak    Title | Our Batteries | Make it more descriptive | Best practice | High
Good    Title | Our Batteries | Solar Battery Cost in 2026 with Installed Prices by Size
        | C2 and C3. Query "solar battery cost" has 7,300 impressions, and all five ranking titles say cost | High | 5 minutes
```

**A short version for the owner** goes on top when they will not read the sheet. Five bullets. What the page is trying to win, why it does not, the three changes that matter, what you need from them, when to look again.

## The sheet is done when
- Groups A to K and the lines of L for this page type were worked through, and lines not checked are named.
- The main search is confirmed or marked as a proposal.
- Every reason points to a ranking page, a query or a fault on the page, never to "best practice".
- Each proposed line is written out in full.
- What worked before is still there.
- Every must add row has an action and a source for its facts.
- Nothing proposed is untrue or unproven.
- Links in are named, with the page and the sentence.
- The before numbers are written down with their dates.

After the changes go live, load the page, check that each row is really there in the rendered page, and ask for a recrawl. Compare position, clicks and click rate for the main search, 28 days before against 28 days starting a week after the change.

## Rules that matter
- Use the main search in the title, H1, opening and one heading. After that, write normally with the words readers use.
- Word count is not a target. Add what is missing and cut what does not serve the search.
- A page that is already first for its search is not a place to experiment.

## Script
`scripts/page_elements.py` needs Python 3 and nothing else. It lists the title, description, H1, opening, outline, links, images and structured data types of a saved page, says which search words each lacks, and compares it with saved rivals. Try it on the files in `examples/`.

## Example
The page `/solar-batteries/` and the search "solar battery cost". Search Console shows position 14.5 and 7,300 impressions in 28 days. Illustrative data.

Verdict. The page can rank (200, indexable, self canonical). It is the right type, because four of the top five results are product or category pages with a price section. The biggest gap is that every ranking page states a price range in the first screen and this page states none.

| Element | Current | Proposed | Reason | Priority |
|---|---|---|---|---|
| Title tag | Solar Batteries, Example Solar | Solar Battery Cost in 2026 with Installed Prices by Size | The search is about cost and the title never says it | High |
| Opening | Two paragraphs on the company's history | A short answer giving the installed price range for the three sizes sold, with the date | All five ranking pages answer in the first screen | High |
| Body | No price table | A table with size in kWh, battery price, installation, total. Then what moves the price | Four of five ranking pages have one. It is on the must add list | High |
| H1 | Our Batteries | Solar battery cost and sizes | Says the same as the title in the reader's words | Medium |
| Meta description | Empty | What a solar battery costs installed, by size, with what changes the price and how long payback takes. Real prices from our own 2026 installs. | Empty today, so the result shows a random line | Medium |
| Internal links | One link in, from the menu | Links from the two battery articles with the anchor "solar battery cost" | The blog post on the same search competes with this page | Medium |
| Schema | None | Product with Offer for each size, matching the table | Makes price in results possible. No promise | Low |

| Subtopic | Us | Ranking pages | Action |
|---|---|---|---|
| Installed price range | No | 5 of 5 | Must add |
| Price by battery size | No | 4 of 5 | Must add |
| What changes the price | No | 4 of 5 | Must add |
| Payback time | No | 3 of 5 | Must add |
| Real invoices from our own installs | No | 0 of 5 | Ours only, the reason to prefer this page |

Measure position, clicks and click rate for "solar battery cost", 28 days before against 28 days starting a week after the change.

## Illustration
Two searches about pizza show why page type comes first. For a search such as "history of pizza" people want an article, and an encyclopaedia page fits. For "pizza dough recipe" they want ingredients, steps and times, so a recipe page fits and the best essay on dough would not. If your page is an essay and the results are recipes, the first row of the sheet is "wrong type", and no title change comes before it. Check live results before saying this about a real page.

## Practical notes
- Google may show a title other than yours, built from the main heading, other large text or anchors. Making the title and H1 agree is the usual cure.
- Google builds most snippets from the page text and uses the description when it fits better, so spend your time on titles first.
- A low click rate on a search for another company's name is normal. Leave it out of the sums.
- Changing the title, body and URL on one day makes it impossible to learn which one mattered. Never include the URL.
- Do not add an FAQ block for a rich result. Google stopped showing that one in May 2026. Keep the block only if it answers real questions.

## Hand over to
`content-brief` when the page needs a rebuild (give it the gap table). `seo-article-writing` for new sections. `content-qa` before the new text goes live. `internal-linking` with the links in list. `schema-markup`, `image-seo` and `eeat-audit` for those rows. `content-refresh` to choose which page comes next.

## Limits
Say whether you read the rendered HTML or only the visible text, whether the results were live or pasted, and whether Search Console data was available.
