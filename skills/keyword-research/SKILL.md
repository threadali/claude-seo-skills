---
name: keyword-research
description: Build a keyword map for a site or topic that groups searches by intent and assigns each group to one page, with no two pages competing. Use when asked for keyword research, a keyword list, search intent mapping, keyword grouping or clustering, which keywords a page should target, finding long tail or question keywords, checking keyword cannibalisation, or planning pages from Search Console queries. Starts from the brand's main subject, not from a tool export.
metadata:
  version: 2.0.0
---

# Keyword research

The output is a map of searches, not a flat list. Every keyword lands in exactly one group and every group becomes exactly one page, or a section of one.

**Source.** Built from the working method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)) on client sites.

## The one rule
Different intent means a different page. Same intent in different words means the same page.

## Ground rules
- **Never invent a number.** Volume, difficulty and cost per click come from a named tool with a date and a country, or the cell says "not counted".
- **Never invent a result.** If you could not see the results page, intent is marked "assumed" and the group "not confirmed".
- **Suggestions stay suggestions.** Decide the seed, groups and order yourself, say what you assumed, and let the person change them. Ask first only when a different answer would change the whole map.
- **Free and paid.** Use free sources without asking. Ask before any call that costs money.
- **Stay polite.** Read results by hand, from an export or through an API with permission. Do not hammer a search engine with a script.

## Where the facts come from
| Question | Best source | Next best |
|---|---|---|
| What do people ask | Search Console queries, sales calls, support tickets | Autocomplete, People also ask, forums |
| How many ask | A keyword tool, or the Ads planner ranges | "signal" with its origin, or "not counted" |
| What do they want | The live results page | The wording of the search, marked "assumed" |
| Can we win | Who ranks now and what they have | A tool's difficulty score |

Tools disagree on volume because each models it in its own way. Pick one tool for the whole map and never mix two in one column. When Search Console impressions for a search you already rank for are far from the tool's number, trust Search Console and note the gap.

## Start with the case
| Case | Start from | What changes |
|---|---|---|
| New site | Seed, competitors, what the business sells | No own data. Aim at narrow searches first |
| Site with history | Search Console, then the seed | Positions 4 to 20 come before new ideas |
| Online shop | Category tree and product attributes | Most groups are categories and filters, not articles |
| Local business | Services times the places it truly serves | Read results from that place |
| Software | Jobs to be done, alternatives, integrations | Low volume searches can be worth the most |
| New country or language | Native searches in that language | Never translate a list. See `international-seo` |
| One page only | The page and its queries | Stop after step 6 and go to `on-page-seo` |

**What the site type changes in the list itself.** Step by step recipes are in `references/checks.md`.

| Site type | Where the best rows come from | Groups people forget | Typical page mix |
|---|---|---|---|
| Shop | Catalogue, filters, site search | Sizes, parts, care, returns | Mostly categories, some guides |
| Local | Job records, calls | Problems before the service, urgent words | Services, a few areas, problem guides |
| Software | Sales calls, tickets, rivals' names | Templates, integrations, "alternative" | Jobs, comparisons, docs |
| Publisher | Own archive | Old posts on the same question | Hubs and lasting guides |
| Business services | Tenders, first calls | What the buyer must show the boss | Services, cost, checklists |

## Questions worth asking
1. What do you sell, to whom, and what do you not want to be found for? Default. Take it from the site and list what you assumed.
2. Which country and language? Default. The site's main market.
3. Do you have Search Console or a keyword tool export? Default. Free sources only, volume "not counted".

## Checks along the way
`references/checks.md` holds 54 lines in nine groups, A to I, each with the fault and the fix. Run A before gathering, B and C before anyone looks at intent, D and E before any page is named, and F to I before the map is shown. It also holds the three minute way to read a results page, the Search Console filters, the spreadsheet formulas and the hard grouping cases.

Read the rows yourself. A script can count shared results. It cannot see that "how to fix" and "repair" are two different people.

## The method

### Step 1. Fix the seed
One word or short phrase naming what the site is about, "commercial espresso machine" and not "coffee". Every keyword must trace back to it. Test it with one sentence. "A person who searches this could become our customer because ..." Keywords that fail go on a "later" list, not in the bin.

Write down the sub subjects from what the business sells, such as types, uses, problems, parts, brands and prices.

### Step 2. Gather from six sources
Tag each row with its source. The detailed recipes with modifier lists are in `references/gathering.md`.

1. **Your own data.** Search Console, last 12 to 16 months. Take queries with impressions and few clicks, and queries at positions 4 to 20. Add sales calls, support tickets and site search.
2. **Autocomplete.** The seed alone, the seed plus each letter, then question words and modifiers.
3. **People also ask.** Open questions until they repeat or drift off the subject.
4. **Related searches.** Record them, then search each one, two levels deep.
5. **Competitor pages.** List the page names about the seed from three to five sitemaps. Learn the territory, never copy the map.
6. **A keyword tool,** last, to add volume and difficulty and to find misses.

A question with no volume but a real signal stays in, with the signal next to it (`signal: 6 support tickets in March`). Stop when a new source adds almost nothing that is not already in the list.

### Step 3. Clean
- Lower case, trim, merge exact copies, plural and word order variants. Keep the variant with the most volume as the row and list the rest in notes.
- Set aside other companies' brand names. "X alternative" and "X vs Y" stay, because they are comparisons.
- Set aside jobs, free downloads and second hand searches unless the business serves them.
- Mark words with two meanings. If most of the results are about the other meaning, drop the word.

### Step 4. Label intent from the results page
Open the results for the main keyword of each likely group and count the page types in the top ten.

| Top ten shows mostly | Intent | Page to plan |
|---|---|---|
| Guides, definitions, videos, a question box | Informational | Article or guide |
| Lists of "best", reviews, comparisons | Commercial | Comparison or buying guide |
| Category and product pages, shopping units | Transactional | Category, product or landing page |
| A map with three businesses | Local | Service or location page plus a map profile |
| One brand's own pages | Navigational | Not a target, unless the brand is yours |
| Calculators or tools | Tool | A tool, with text around it |
| Forum threads | Experience | First hand answers. Often a gap |
| A split, no type above about six in ten | Mixed | Pick the type nearest to a sale that you can serve, and note the risk |

An answer box or AI summary above the results may take clicks. Note it, and keep the page if the reader needs more than the summary gives.

### Step 5. Group with three tests
Two keywords share a page only if all three pass.
1. Same main intent.
2. Same question being answered. Price and cost pass, price and size fail.
3. The results agree. Usually three or more of the same URLs in the top five for both.

Meaning decides and shared URLs are the evidence. Shared words are neither.

When tests 1 and 2 pass and you cannot run test 3, group them and mark "not confirmed". When test 3 passes and test 2 fails, one page is answering both questions today, so plan one page with two sections.

| Shared URLs in the top five | Do this |
|---|---|
| 3 to 5 | One page |
| 2 | Read both results pages. Same page type and same question means one page |
| 0 or 1 | Two pages, or drop the weaker one |

Name each group after the search with the most demand that also fits the business.

### Step 6. Read what ranks for each group
For the top five note the page type, the points every page covers, the oldest and newest date, and one thing none of them gives. The shared points are the floor, not the plan.

Judge difficulty yourself beside the tool's number.

| Sign | Easier | Harder |
|---|---|---|
| Who ranks | Small sites, forums, old pages | Household names, governments |
| Fit | Results answer a slightly different question | Results answer exactly this |
| Links | Ranking pages have few | Ranking pages have hundreds |
| Your site | Already ranks for neighbours of this search | Nothing on the subject yet |

### Step 7. Check for pages that compete
- In Search Console, filter one query and look at pages. Two or more of your URLs trading places over 90 days is a clash.
- One query with impressions spread over three or more of your URLs is a clash.
- Two groups in the new map that answer the same question for the same reader are a clash before anything is built.

| Clash | Do this |
|---|---|
| Same intent, one page clearly stronger | Merge into it and 301 the other |
| Same words, two intents | Keep both. Change titles, H1s and anchors so each names its own question |
| Article outranks the product page | Link from the article to the product and move the buying words to the product |
| Home page outranks the right page | Strengthen and link to the right page. Leave the home page alone |

### Step 8. Lay out the journey and find holes
Give each group a stage. Aware, learning, evaluating, comparing, checking, buying, after purchase. Note where kinds of buyer branch off, such as price driven, technical or safety minded, and cover each branch. An empty stage is either a gap to fill or a choice to write down.

### Step 9. Decide the order
Judge each group, not each keyword, and write one sentence that says why it sits in its wave.

| Ask | Speaks for the first wave | Speaks against |
|---|---|---|
| Does it fit what is sold? | The search is for the product or its direct problem | Only the same subject |
| Can this site win it? | Already at 4 to 20, or weak results | Only giants with better pages |
| Do enough people want it? | High for this map, or a strong own signal | No demand and no signal |
| Have we something to add? | Own data, test, tool or expertise | Nothing new |

Fit comes first. A group that only shares the subject never enters the first wave, however large its volume. A small group of ready buyers often does.

### Step 10. Check the map and hand it over
Save it as CSV and run the gate script, then fix what it prints.

```
python scripts/check_keyword_map.py keyword-map.csv
```

## Places a quick pass misses
- Words customers use that the company never does. Compare call notes with the site's own menu.
- Problem searches that never name the product ("coffee tastes sour").
- Alternatives and "vs" searches about you, and about the market leader.
- Part numbers, sizes, error codes and model names.
- Searches after purchase such as cleaning, warranty, spare parts and returns. They keep customers and feed reviews.
- Seasonal searches that look dead in the month you check. Look at 12 months.
- Queries with impressions landing on a page about something else.
- Spelling and word differences between countries that share a language.

## Output
The map is a table, saved as `seo/keyword-map-<date>.csv`. One row per keyword, sorted by group and then by volume, so the top row of each group is the main keyword.

| Column | Holds |
|---|---|
| keyword, group_id, group_name | The search and its page |
| volume | A number, `signal: ...`, or `not counted` |
| difficulty | Tool number, or easier, medium, harder |
| intent, question, stage | From steps 4, 5 and 8 |
| page_type, existing_url | What to plan, and the page that already serves it |
| source, checked | Where it came from. "live", "pasted" or "assumed" |
| priority, notes | Wave, and the reason for it |

A finished group, as it looks in the file (illustrative, columns shortened).

| keyword | group | volume | intent | question | stage | page_type | existing_url | checked | notes |
|---|---|---|---|---|---|---|---|---|---|
| espresso machine descaling | G14 | not counted | informational | How do I descale it | after purchase | guide | none | live, 12 March | 6 guides, 2 videos, 2 shops. Nobody shows a plumbed in machine. Second wave, owners already have the machine |
| how to descale espresso machine | G14 | not counted | informational | How do I descale it | after purchase | guide | none | live, 12 March | 4 of 5 results shared with the row above |
| espresso machine descaler | G15 | not counted | transactional | Which descaler do I buy | after purchase | category | /care/descalers/ | live, 12 March | 8 shops. 0 shared with G14. Link both ways |

Above the map write a short summary in bullets. The seed, country, date and tool. Number of keywords, groups and pages. The five groups to start with and why. Clashes found. Groups left out with the reason. Then one line per missing source, such as `skipped: no keyword tool, volume not counted`.

**How the person confirms it.** Do not send 600 rows and ask "is this fine". Show the seed and what was left out, then the first wave groups with the question each answers, then the clashes that need a decision. Ask them to strike what they would never sell and to name what is missing. Their two missing items are often the best ones in the map.

## Judgement calls
| Situation | Do this |
|---|---|
| The owner wants a famous head term | Show who ranks and what they have. Plan the narrower group first and keep the head term as the hub's goal |
| Zero volume, but sales hears it weekly | Keep it. Judge demand on the signal and write it beside the row |
| High volume, results are all definitions, the firm sells to experts | Later list. The readers are students |
| A rival ranks for something off your subject | Leave it. Their map is not yours |
| Tool and Search Console disagree | Trust your own impressions where you already rank on page one |
| The results change from day to day | The search engine is unsure. Plan the type you serve best and check again in a month |
| An AI summary answers it all | Keep the page only if the reader needs a next step, a tool or a choice |
| The best page for the group is the home page of a rival | Look for the narrower search behind it |
| Two teams own two halves of one group | One page, one owner. Settle that before the brief |

## Keeping the map alive
- Add the date to every wave. After a page goes live, write its URL in `existing_url` on the same day.
- After about 90 days export the queries of each new page. Queries it earns that are not in the map become rows. Queries that belong to another group are an early sign of a clash.
- Read the first wave's results pages again every six months, or when a page drops. Page types change.
- Never paste a new tool export over the file. Add rows with a new date and run the checking script again.

## The map is done when
- Groups A to I of the check list were worked through, and lines not checked are named.
- Every keyword has an intent, a question and a stage.
- Every keyword is in exactly one group and no two groups answer the same question with the same intent.
- Every group has one page type and one target, new or existing.
- Every stage is covered or marked as left out on purpose.
- Other brands' names are set aside.
- No volume lacks a source, and every "assumed" intent is marked.
- The person has seen the first wave and the clashes.

## Rules that matter
- Do not split pages by location by default. If the same pages rank for two cities, one page can serve both. Search volume alone is no reason for a city page. It needs something that is really different there.
- Do not group by look alike wording. "heater guide" and "heater review" are different pages.
- Do not chase a big number that brings readers who can never buy.

## Script
`scripts/group_by_serp.py` runs the third grouping test for you. Give it the top results for each keyword (keyword, position, url, and volume if you have it) and it puts two keywords on one page when three or more of their top five results are the same. It needs Python 3 and nothing else. It does not fetch results. Paste them from a rank tool or collect them by hand.

```
python scripts/group_by_serp.py serps.csv --top 5 --overlap 3
```

`scripts/check_keyword_map.py` checks the finished map against the list above. Try it on `examples/keyword-map.csv`, which has four faults on purpose.

## Example
Eight solar keywords with their top five results, in `examples/serps.csv`. The domains are placeholders. This is the script output, unedited.

| Group | Main keyword | Volume | Also on this page | Top result |
|---|---|---|---|---|
| G1 | solar panel cost | 9900 | how much do solar panels cost (4 shared), solar panel price (4 shared) | a.example/solar-cost |
| G2 | how many solar panels do i need | 5400 | none | p.example/calculator |
| G3 | solar calculator | 4400 | none | p.example/calculator |
| G4 | solar panel installation cost | 1900 | none | h.example/install-cost |
| G5 | solar panel dimensions | 1600 | solar panel size (4 shared) | k.example/panel-dimensions |

How to read it. Cost, price and "how much" are one page. Installation cost looks like the same subject but shares only two results with cost, so it gets its own page. "How many panels do I need" and "solar calculator" share the top result but only two of five, so they stay apart until the intent check says otherwise. Eight keywords became five pages.

## Illustration
A made up shoe brand, Stridewell, shows why wording does not decide the page. Four searches a sports shop would meet, with the page type a searcher plainly wants.

| Search | What the person wants | Page |
|---|---|---|
| stridewell | The brand itself | Navigational. Not a target for another shop |
| stridewell running shoes | To browse and buy | Brand and category page |
| stridewell comet vs stridewell drift | Help choosing between two models | Comparison |
| how to clean white trainers | A method | Guide, with a link to care products |

All four could sit in one tool export for the brand. They are four intents and at most three pages. Confirm on live results before building.

## Practical notes
- Search Console hides rare queries, and its screen exports 1,000 rows. Filter by folder or by a word to see more.
- Google's Keyword Planner counts a keyword together with its close variants, so singular and plural can show the same number. That is one number, not two.
- Planner numbers may come as wide ranges, most of all without ad spend. Use them to rank ideas, not to forecast.
- Autocomplete changes with place and past searches. Use a private window and set the country.
- Position in Search Console is an average over places and devices. Position 8 may be 3 on mobile and 13 on desktop.

## Hand over to
`topical-map` with the CSV, to turn groups into a site plan. `competitor-analysis` when several groups are marked harder. `content-brief` with one group's rows when only one page is needed. `on-page-seo` with the URL when the group already has a page. `topic-research` for timely ideas outside the map.

## Limits
Say which sources you could read, whether volume came from a tool, and whether intent was checked on live results, pasted results or assumed.
