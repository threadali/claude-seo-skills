---
name: programmatic-seo
description: Plan pages built at scale from a dataset and a template so each one deserves to be indexed, with the search pattern, the data each page must have, the template, the quality bar, the link structure and a batch release plan that stops when indexing drops. Use when asked about programmatic SEO, pSEO, building hundreds or thousands of landing pages, template or data driven pages, location or integration or comparison pages at scale, whether a page set is thin or doorway content, why generated pages are not indexed, or index bloat from generated pages.
metadata:
  version: 2.0.0
---

# Programmatic SEO

Many pages from one template work when each page holds facts the others do not and answers a search real people make. They fail when the only thing that changes is one word. This skill plans the first kind and says no to the second.

**Source.** Built from the working method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)) on client sites.

Google's [spam policies](https://developers.google.com/search/docs/essentials/spam-policies) call it scaled content abuse when many pages are made mainly to rank and give little or no value, however they are produced (checked 26 December 2026). A site that breaks the policies can rank lower or drop out of results. If the plan cannot pass the quality bar below, say so plainly once. The person decides.

## Ground rules
- **Never invent data** to pass the bar. A missing field stays missing, or the page is not built.
- **Never fake a local office, a review, a customer count or a price** for a place or industry.
- **Lawful data only.** Check the licence and terms of every source, and leave out personal data. Name the source on the page.
- **Nothing is generated or published** without the person's yes to the page list, then to each batch.
- **There is a stop button.** Before launch, agree who can take the set out of the index within a day, and how.
- **Text written only to differ is not content.** Different words with the same facts is still the same page.

## Where the facts come from
The business's own database first, then licensed or open official data, then data you count yourself with a method. Live results for whether anyone searches. If two sources disagree on a field, show one, name it and date it. Do not average.

## Start with the case
| Pattern | Works when | Usually fails because |
|---|---|---|
| Product for an industry | Features, rules or customers differ by industry | Only the noun changes |
| Service in a place | There are staff, jobs, prices or rules there | No presence, no local facts |
| Tool A with tool B (integrations) | The connection exists and has its own steps | The page only says "connect them" |
| A vs B | You hold tested facts on both | Copied feature lists |
| Data page (price, rate, distance, salary) | Fresh numbers with a source | Everyone has the same table |
| Template or example library | Each item can be used | Empty previews |
| Directory or listing | Many true listings per page | Pages with one or no result |
| Glossary | You explain better than what ranks | Dictionaries hold the results |
| Unit or format converter | It works fast | One tool page would do for all |

If a set already exists, go to step 9 and work backwards.

## Before you start (restate in four lines)
1. The search pattern, written as a head term plus a variable.
2. The data the business holds or can lawfully get for each value.
3. How many pages the pattern would create.
4. What a visitor should do on the page.

## Questions worth asking
1. What do you know about each value that a stranger could not look up in a minute? Default. Nothing yet, so the verdict is "do not build" until there is something.
2. Who keeps the data fresh? Default. Nobody, so only slow changing data is used.
3. How many weak pages does the site have already? Default. Read from the index report.

## Checks along the way
`references/checks.md` holds 76 lines in twelve groups, each with the fault and the fix, and a table of which groups fit which job. Most come before the first page is built. It also shows how to clean the value list, run the swap test, turn plain data into something useful, read a batch that is not indexed, and shrink a set that failed.

## The method

### Step 1. Prove the pattern
Take ten values. Three large, four middle, three small. For each, open the live results.

| Check | Go | Stop |
|---|---|---|
| People search for it | Suggestions or impressions for at least six of ten | Two or fewer |
| Results show this kind of page | Pages about that value rank | Only general pages rank, so one page serves all |
| Results differ between values | Under three shared URLs in the top five | Same pages for every value. Build one page |
| Winners are beatable | Some are thin or small sites | Same giant for all ten |
| It leads to the business | A next step fits | Visitors who can never buy |

### Step 2. Audit the data
Put it in one table, one row for each value, then run the script.

```
python scripts/check_dataset.py data.csv --key industry --need pay_rules,customers --min-unique 5
```

It shows how full each field is, whether it makes pages differ, how many rows pass the bar, and rows that are identical once the name is taken out. Then judge each field yourself.

| Field kind | Example | Worth |
|---|---|---|
| Own data on the value | Prices paid, jobs done, tickets | High |
| Calculated for the value | Cost for a team of 20 there | High if the sum is useful |
| Official data | Rules, population, climate | Middle. Only if it changes the reader's decision |
| Picked by an expert | "What goes wrong here" | High |
| Same for all | Product text, screenshots | Needed, never counts towards the bar |
| Filler | Population of a town on a plumber's page | None. Leave it out |

### Step 3. Set the bar before the template
Write what a page must have to exist. Enough facts of its own that a visitor would choose it over its neighbour, a paragraph of real analysis, and one thing they can use, such as a table, a price, a map or a result. Search volume alone never earns a page. For the script turn this into a number of fields, and set it after reading ten rows. Values under the bar get no page. They can be a line on the hub.

Then do the swap test. Take two finished pages, exchange the names, and ask someone who knows the subject whether they notice. If not, the bar is too low.

### Step 4. Design the template around the data
| Part | Rule |
|---|---|
| Title and H1 | Variable plus a real field, such as a count or price |
| Opening | Answers the search with that row's facts |
| Main block | The usable thing, high on the page |
| Sections | Appear only when their data exists. No empty tables, no "coming soon" |
| Sentences | Few. Data in tables, analysis written or checked by a person |
| Source line | Where the data is from, and its date |
| Shared text | Kept short, and never above the own data |
| Next step | One, fitting that value |

Handle odd values. Singular and plural, "an" and "a", long names, a name with two meanings, zero results, missing pictures.

### Step 5. Plan URLs and links
One clean pattern, lower case, one word per idea, such as `/payroll-software/construction/`. No parameters. A hub for the set, with groups when there are more than about 100 pages. Children link to the hub, to the siblings that make sense (nearby, similar, next size), and to one deeper guide. Every page within three clicks. Breadcrumbs. Never a block of 500 links at the foot.

### Step 6. Check against what exists
For each value look for a page on the site that already serves the search. If there is one, improve it with the data and leave the value out of the set. Two pages for one search hurts both.

### Step 7. Sample by hand
Build ten pages across strong, middle and weak values. Read them side by side, on a phone. Ask five things of each and write the answer in a line.
1. Could a stranger act on it, with no other page?
2. Does it hold facts of its own that matter to the decision?
3. Are they true and dated, checked at the source?
4. Does it pass the swap test?
5. Does it work and load, with no odd grammar or empty parts?

A no to any of them sends that page back. If a weak value fails, raise the bar and drop its kind.

### Step 8. Release in batches
Start with fifty to one hundred of the strongest values, or fewer on a small or new site, in their own sitemap. As a rule of thumb, the first batch should not be more than about a fifth of the pages the site already has. Wait two to four weeks. Release the next only if the gate passes.

| Check after each batch | Go | Stop and fix |
|---|---|---|
| Share of the batch indexed | About 70 percent or more | Under half, or "crawled, currently not indexed" rising |
| Pages with impressions | Growing week on week | Flat after four weeks |
| The rest of the site | Stable | Other pages losing positions since the release |

The numbers are starting values. Tune them to the site and say so.

### Step 9. Prune on a schedule
| At 90 days the page has | Do |
|---|---|
| Clicks | Keep, refresh data |
| Impressions, no clicks | Improve title and main block |
| Indexed, no impressions | Add data or links, else fold into the hub |
| Not indexed | Compare with indexed siblings. Add what they have, or remove |
| Wrong or old data | Fix today, or take it down |

Removing means a redirect to the hub if there are links or visits, otherwise 410. Take it out of the sitemap and the hub on the same day. Ask before removing more than a handful.

## Verdict rules
| Finding | Verdict |
|---|---|
| Pattern proven, over about half of the values pass the bar | Build, in batches |
| Pattern proven, few pass | Build a smaller set |
| Pattern proven, none pass, data can be collected | Not yet. Name the data |
| No demand, or results do not differ by value | Do not build. One strong page |
| Only the name changes | Do not build. Say the risk once and offer another pattern |

## Judgement calls
| Situation | Do this |
|---|---|
| Rivals rank with thin sets | Note how long they have been there and what else holds them up. Do not take it as proof that it is safe |
| The bar lets only 20 values through | Build 20. It is a good set |
| The data is good and the owner cannot keep it fresh | Use only the fields that change slowly, and date them |
| The set works and sales wants more values | Same bar, next batch. No value enters by request |
| Text differs, facts do not | One page |
| Half of a live set earns nothing | Compare the halves first. Improve if the data exists, else shrink |
| Demand is seen for a value with no data | A line on the hub, and a note for whoever collects data |

## Places a quick pass misses
- Values that mean the same thing, such as "cafe" and "coffee shop". Merge them.
- Values with no real buyers, kept because the list had them.
- The same row under two spellings.
- Internal search or filter pages that already target the set.
- Titles that turn out identical after being cut.
- Data that was right on launch day and never again.
- Structured data with one fixed price or rating on every page.
- Translated copies of a set nobody searched for in the first place.
- Server load when bots find thousands of pages in a day.

## Output
Save as `seo/pseo-<pattern>-<date>.md`, with the values in `seo/pseo-values.csv`. The verdict and notes are short bullets. The rest is tables.
1. Verdict, with the reason and the count that passes.
2. The risk, in one plain warning.
3. Ten checked examples. Value, demand, what ranks, beatable, verdict.
4. Data table. Field, own or shared, coverage, source, licence, refreshed how often.
5. The bar, and why rows fail.
6. Template outline with the field that feeds each part.
7. URL, hub and link plan.
8. Batches, gate, dates, who can stop it.
9. Effort for data, template and upkeep, with the effect expected in words.
10. If the verdict is no, better patterns from data the business has, if there are any.
11. Not checked, then limits.

## Done means
- Ten values were checked in live results, or the plan says they were not.
- Every value on the list passes the bar, and nobody lowered it to reach a number.
- Ten sample pages were read and passed.
- No value competes with an existing page.
- Data sources, licences and an owner for updates are named.
- The first batch, the gate and the stop button were approved.
- Groups in `references/checks.md` that fit the job and were not checked are named.

## Rules that matter
- The dataset is the product. Public data everyone has needs something added before it earns a page.
- One sitemap per batch, so indexing can be read per batch.
- Fifty good pages beat five thousand that drag the site down.

## Script
`scripts/check_dataset.py` needs Python 3 and nothing else. Try it on `examples/industries.csv`, where three of six rows deserve a page.

## Example
A payroll software company wants a page for every "payroll software for [industry]" search and has a list of 400 industries. Illustrative data.

Verdict. Build a smaller set. 46 of the 400 pass the quality bar today.

| Field | Unique or shared | Coverage | Source |
|---|---|---|---|
| Industry name | Unique | 400 of 400 | The list |
| Pay rules that apply (tips, piece rate, shift premiums, union scales) | Unique | 71 of 400 | Product team's rule library |
| Customers in that industry, with a count | Unique | 58 of 400 | Customer database, only industries with 10 or more |
| A named customer story | Unique | 12 of 400 | Published case studies |
| Product screenshots | Shared | 400 of 400 | Same for every page |
| Pricing | Shared | 400 of 400 | Same for every page |

Quality bar. A page exists only when it has the pay rules and a customer count of 10 or more. 46 industries have both. For the other 354 the page would be the industry name dropped into shared copy, which is the thin pattern search engines remove.

| Batch | Pages | Gate before the next batch |
|---|---|---|
| 1 | 10, the industries with a customer story | 7 of 10 indexed after four weeks and impressions on each |
| 2 | 36, the rest that pass the bar | 70 percent indexed after four weeks |
| Later | Any industry that reaches the bar | Same gate. Pages with no impressions after 90 days are improved or removed |

## Illustration
Take a made up service, Hookline, that joins apps to each other. The pattern is one page for each pair of apps. Such a page is worth having when the connection really exists and the visitor can see what it does and switch it on. Take that away and "connect A with B" would be two logos and a sentence. So ask of your own pattern. What can a visitor do on this page that they cannot do on its neighbour?

## Practical notes
- "Crawled, currently not indexed" across a new set is the clearest early warning. Do not answer it with more pages.
- Indexing of a set can rise, then fall some weeks later. Judge the batch at week four and again at week eight.
- Text generated for each row tends to share one skeleton. Sort all openings in a sheet and read down the column.
- Good sets earn links to the hub, so make the hub worth citing.
- Keep the generator able to rebuild every page. Fixes by hand get lost at the next run.

## Hand over to
`keyword-research` to size the pattern. `technical-seo` for index checks by batch, with the sitemap. `internal-linking` for hub and siblings. `schema-markup` for data that varies. `local-seo` when the variable is a place with staff. `topical-map` to place the hub. `content-brief` for the hub page.

## Limits
Say whether demand was checked on live results or assumed, how much of the dataset you saw, and that the gate numbers are starting values.
