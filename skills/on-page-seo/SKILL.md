---
name: on-page-seo
description: Optimise one live page for the search it should win, with a change sheet for the title tag, meta description, H1, URL, opening answer, headings, missing subtopics, images, internal links and schema, each change backed by what the top ranking pages do. Use when asked for on-page SEO, an on-page audit or checklist, to optimise a page or blog post for a keyword, why a page does not rank or is stuck on page two, to write or fix title tags and meta descriptions, to compare a page with competitors, or for a content gap analysis of a single URL.
metadata:
  version: 1.0.0
---

# On-page SEO

Take one published page and one search, find why the page loses to the ones above it, and return the exact changes. The work is a comparison, not a checklist run in a vacuum. Nothing is edited on the site. The person approves each change.

**Source.** Built from the working method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)) on client sites.

## Before you start (restate in four lines)
1. The page URL and the main search it should win. With no search given, propose one from the page and its Search Console queries and mark it "suggested, not confirmed".
2. What the page is for (sale, lead, sign up, answer).
3. Data you have. Search Console queries for the page, the rendered HTML, or only the visible text.
4. Whether another page on the same site targets the same search. If one does, stop and settle that first with `keyword-research`.

## The method
1. **Check the page can rank at all.** It returns 200, is indexable, has a self canonical and is in the sitemap. If any of these fail, that is the first change and the rest waits. Details live in `technical-seo`.
2. **Read the results for the search.** Note the page type that ranks (guide, category, product, tool, comparison, video) and the format (list, steps, table). A page of the wrong type will not be fixed by better copy. Say so and recommend the right type.
3. **Read three to five ranking pages in full.** Never invent results. If you cannot reach them, ask the person to paste them and lower the confidence of the sheet.
4. **Build the gap table.** One row per subtopic, question or fact. Mark each as covered by us, covered by most of them, or covered by nobody. Rows most of them cover and we do not are the must add list. Rows nobody covers that the business can prove are the reason to prefer this page.
5. **Go through the page elements** in the order below and write the current value, the proposed value and the reason.
6. **Order the changes.** Blockers first, then intent and page type, then the must add list, then title and opening, then links and images.

## Page elements
| Element | What good looks like |
|---|---|
| Title tag | 50 to 60 characters, the main search near the front, one clear promise the page keeps, no repeat of another title on the site |
| Meta description | About 150 characters, says what the reader gets, ends with a reason to click. Search engines may rewrite it |
| URL | Short, lower case, hyphens, the topic in words. Never change a URL that already ranks without a redirect and a strong reason |
| H1 | One per page, says the same thing as the title in the reader's words |
| Opening | A direct answer of 40 to 60 words inside the first 150 words |
| Headings | Each one says what its section answers, in a logical order, with no skipped levels |
| Body | Covers the must add rows, gives numbers and names instead of vague words, shows a date and a named author |
| Images | Each adds information, has a descriptive file name and alt text, is sized and compressed, and is not the only place key text lives |
| Internal links | Links in from related pages with a descriptive anchor, and links out to the parent and the next step |
| Schema | The type that matches the page, matching the visible text. See `schema-markup` |

## Rules that matter
- One page, one main search. If the page tries to win two different intents, split it or pick one.
- Use Search Console before guessing. Queries where the page sits at positions 4 to 20 show what to strengthen. Queries the page does not answer show what to add.
- Do not stuff the keyword. Use the main search in the title, H1, opening and one heading, then write normally with the words readers use.
- Never copy a competitor's headings or wording. Learn what they cover, then write it your way.
- Word count is not a target. Add what is missing and cut what does not serve the search.
- Never promise a ranking. Say what each change makes possible and how to measure it.

## Output format
1. Verdict in three sentences. Can the page rank, is it the right type, and the biggest gap.
2. The change sheet. Element, current, proposed, reason, priority.
3. The gap table against the ranking pages.
4. What to measure. Position, clicks and click through rate for the main search, 28 days before against 28 days starting a week after the change.

## Example
The page `/solar-batteries/` and the search "solar battery cost". Search Console shows position 14.5 and 7,300 impressions in 28 days. Illustrative data.

Verdict. The page can rank (200, indexable, self canonical). It is the right type, because four of the top five results are product or category pages with a price section. The biggest gap is that every ranking page states a price range in the first screen and this page states none.

| Element | Current | Proposed | Reason | Priority |
|---|---|---|---|---|
| Title tag | Solar Batteries, Example Solar (30 characters) | Solar Battery Cost in 2026 with Installed Prices by Size (56 characters) | The search is about cost and the title never says it | High |
| Opening | Two paragraphs on the company's history | A 50 word answer giving the installed price range for the three sizes sold, with the date | All five ranking pages answer in the first screen | High |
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

## Related skills
`content-refresh` (which pages to fix first), `content-qa` (grade a draft before publishing), `internal-linking`, `schema-markup`, `image-seo`, `eeat-audit`.

## Limits
Say whether you read the rendered HTML or only the visible text, whether the results were live or pasted, and whether Search Console data was available.
