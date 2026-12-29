---
name: competitor-analysis
description: Find who really competes with a site in search and turn the difference into a plan, with the competitor set taken from live results, a keyword gap, a content gap, a link gap, a comparison of page types and search features, and the three moves most likely to pay off. Use when asked for an SEO competitor analysis, competitor research, a competitive audit, keyword gap or content gap analysis, backlink gap, who ranks for my keywords, why a competitor outranks me, what competitors are doing in SEO, or how to beat a competitor in Google.
metadata:
  version: 2.0.0
---

# Competitor analysis

The sites that beat you in search are often not the companies you think of as rivals. This skill takes the competitor set from the results themselves, measures the gaps that matter and ends with a short plan. The aim is to learn the territory, never to copy a rival's site.

**Source.** Built from the working method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)) on client sites.

## Ground rules
- **Never invent** rankings, traffic or link counts. With no tool, volume and links are "not counted" and the analysis rests on live results and public pages.
- **Tool estimates are estimates.** Use them to compare sites with each other, never as real numbers.
- **Public pages only.** No logins, no fake enquiries, no trial accounts opened to spy, no scraping behind walls.
- **Never copy** structure, headings or wording. A rival's site is evidence of demand, not a template.
- **Fair words.** Say what you saw on their page and when. No guesses about their business, staff or motives.
- **The results choose the set.** Show the competitor set early and go on with it. Stop only if the person's answer would change it.

## Where the facts come from
Live results for who competes. Their public pages and sitemaps for what they have. One keyword tool and one backlink tool, named, for estimates. Search Console for your own side. When a tool and the live results disagree on who ranks, the live results win for that day and place.

## Start with the case
| Case | What changes |
|---|---|
| "Who are my competitors" | Steps 1 and 2 are the job |
| "Why does X outrank me" | One rival, step 5 first, for the searches where it happens |
| "Find keyword gaps" | Steps 1 to 3, then hand to `keyword-research` |
| New site with no rankings | Everything is a gap, so sort by what is winnable |
| Local business | Results change by place. Use the town and the map pack |
| Software | Add comparison, alternative and integration pages to every check |
| Shop | Compare category pages, range, reviews, price display and delivery |

## Before you start (restate in four lines)
1. The site, what it sells and to whom.
2. The searches that matter most, as keyword groups if `keyword-research` has run, or a seed list if not.
3. The rivals the person names. Keep them, but do not stop at them.
4. Data you have. Live results, Search Console, a keyword tool, a backlink tool, or only public pages.

## Questions worth asking
1. Which rivals do you lose customers to? Default. Taken from the results.
2. Country and city? Default. Main market.
3. Is there a rival you must not be compared with in public? Default. None. The report is internal.

## Checks along the way
`references/checks.md` holds the lines to tick in eleven groups, each with the fault and the fix, and a table of which groups fit which job. It also shows how to read a rival site in twenty minutes, how to build a keyword gap with no tool, how to find the one reason a page wins, how to tell a real gap from a false one, and how to go around a rival you cannot beat.

## The method

### Step 1. Take the competitor set from the results
1. Pick ten to thirty searches that matter, spread over buying, comparing and learning.
2. Record the top ten plain results for each, with position, URL and date. Leave out ads.
3. Count.

```
python scripts/serp_share.py results.csv --me example.com
```

The script gives each domain the number of searches it appears in, its share of the results and a weighted share that counts a first place more than a tenth. The weighting is only a way to sort the list. Look at who ranks before you choose.

### Step 2. Sort and choose
| Type | Sells what you sell | How to treat it |
|---|---|---|
| Direct rival | Yes | Study closely |
| Retailer or marketplace | Yes, among everything else | Learn from page layout. Do not aim at its broadest searches |
| Publisher or review site | No | Model for guides and comparisons. Also a place to be listed |
| Directory | No | Get listed, then compete on narrower searches |
| Forum or video site | No | A sign that people want experience. Answer with real evidence |
| Giant (encyclopaedia, government) | No | Do not fight head on |
| Named by the client, absent from results | Yes | Say so plainly. A business rival, not a search rival |

Study a few, usually three to five. The best teachers are close to your size and win more than you. Show the set and carry on.

### Step 3. Keyword gap
List searches where two or more of the studied sites rank in the top ten and you are not in the top twenty. With no tool, build it from step 1 and from the subjects in their sitemaps, and mark demand "not counted".

| Row | Keep when |
|---|---|
| Fits what you sell | Always the first test |
| Only one rival ranks | Keep if that page clearly earns something |
| Contains a rival's name | Only comparison and alternative searches |
| You rank 11 to 20 | Not a gap. Send to `content-refresh` or `on-page-seo` |

Also run the reverse. Searches where you win and they do not. Those must be protected.

### Step 4. Content gap
From sitemaps, menus and top pages, fill a grid. Page types down the side (category, product, service, comparison, alternative, tool or calculator, template, glossary, case study, location, data study, video). Sites across the top. Put the number of pages in each cell and an example URL. Then note subjects where they have a full page and you have a paragraph.

A page type that two or more winners have and you lack is a lead. Check that it earns rankings before you copy the idea.

### Step 5. Page by page
For the three searches that matter most, compare your page with the best one.

| Compare | Look for |
|---|---|
| Type and format | Same as what ranks |
| First screen | Who answers faster |
| Subtopics | What they cover and you do not |
| Proof | Tests, data, photos, named people |
| Freshness | Real update, not only a date |
| Trust | Reviews, guarantees, author |
| Links in | Internal and from other sites |
| Ease | Speed on a phone, ads, pop-ups |

Quote both pages in each row and give a verdict of ahead, level or behind. Use `on-page-seo` for the change sheet.

### Step 6. Link gap
Domains that link to two or more rivals and not to you. For each, open the linking page and note why it linked. A list, a data point, a tool, a sponsorship, a supplier page. The reason matters more than the domain, because it tells you what to make. Pass the list to `link-building` for vetting.

### Step 7. Results features and AI answers
For each main search note who holds the answer box, map, video and image rows, questions and shopping units. Ask two or three AI assistants the same buying question and note which brands and sources they name, with the date. Answers vary from one run to the next, so repeat at least three times and report how often each name came up.

### Step 8. Find what you can add
For each gap one thing the business can prove that none of them shows. Its own data, a test, a tool, a real case, a price nobody publishes. A gap with nothing to add is parked.

### Step 9. Weigh the gaps and choose the moves
Ask four things of each gap, in this order. Does it lead to a sale? Are the winners beatable, being small, old, thin or off target? Can we add something, with the proof in hand? Do enough people want it? A gap that fails the first is dropped, however large. One that fails the second or third is for later.

Choose the few moves worth doing now, usually no more than three. For each give the reason in a sentence, and say who cannot be beaten and how the plan goes around them.

## How beatable is a winner
| Sign | Easier | Harder |
|---|---|---|
| Page | Thin, dated, wrong type | Complete, tested, updated |
| Site | Similar size, general | Household name, specialist |
| Links to the page | Few | Many, from real sites |
| Brand searches | Rare | People search for it by name |
| Several sites swap places | Yes | One has held first for years |

## Judgement calls
| Situation | Do this |
|---|---|
| The client's rival hardly appears in search | Keep them in the table, say in how many searches they appeared, and spend the time on the sites that do |
| A giant holds the first place everywhere | Take it out of the deep work. Look at who ranks fifth to tenth |
| Two tools disagree about a rival | Use one for the whole comparison and call it an estimate |
| A rival does well with a tactic that breaks the rules | Report what is seen, with the risk said once. Do not plan to copy it |
| The best gap has nothing you can add | Park it, and name the proof that would bring it back |
| The client wants a page "like theirs" | Ask which need their page meets, then plan your own answer to it |
| You match the best page and still sit below it | Compare links to the two pages and the pages around them before you rewrite |
| Only two or three results pages could be read | Give the set as "first look" and name no moves yet |

## Places a quick pass misses
- Subdomains and second domains owned by one rival. Add them together.
- Pages that rank but are hidden from the menu, such as landing pages in the sitemap.
- What they stopped doing. Old sections removed, seen in the Internet Archive.
- Free tools that earn most of their links.
- Other languages and countries on the same domain, which inflate tool numbers.
- Paid placements that look like editorial links.
- Results on a phone, where features push plain results further down.

## Output
Save as `seo/competitors-<date>.md`, with the raw results in `seo/serp-results-<date>.csv`. The story is short bullets. Sets, gaps and moves are tables.
1. Summary in five sentences or fewer. Who the real competitors are and the biggest gap.
2. Competitor table. Domain, type, searches present in, share, strongest page types, why they win.
3. What we already win, to protect.
4. Keyword gap. Group, example searches, who ranks, intent, demand, fit, suggested page.
5. Content gap. Type or subject, who has it, example URL.
6. Link gap. Linking domain, links to, kind of page that earned it.
7. The moves. Pages to build or fix, what we add, effort, expected effect in words, how to measure.
8. What was not checked and why, then limits.

## Done means
- The set comes from counted results, and the person has seen it.
- Every row about a rival has a URL and a date.
- No number lacks its tool, or it says "not counted".
- Each move names what the business can add, with an owner.
- Groups in `references/checks.md` that fit the job and were not checked are named.
- What we already win is listed.

## Rules that matter
- A rival's weakness is only useful if the business can do that thing better.
- Do not chase every gap. A long list is a sign the choice was not made.
- Look again every quarter. Results change by country, device and day.

## Script
`scripts/serp_share.py` needs Python 3 and nothing else. Input is a CSV with keyword, position and url. It does not fetch results. Paste them from a rank tool, or collect them by hand. Try it on `examples/results.csv`.

## Example
A standing desk shop names two rival shops as its competitors. The top ten results for its 30 most important searches say otherwise. Illustrative data.

| Domain | Type | Share of the 300 results checked | Strongest page types | Why they win |
|---|---|---|---|---|
| reviewsite.example | Publisher | 41 results | "Best standing desk" round ups, single product reviews | Tests the desks itself, with photos and measurements |
| bigretailer.example | Retailer | 37 | Category pages | Range, reviews on every product, strong brand |
| rivalshop.example | Direct rival | 22 | Category pages, a desk height calculator | The calculator earns links and ranks for sizing searches |
| forum.example | Forum | 19 | Threads on wobble and motor noise | Real owners answering real questions |
| othershop.example | Direct rival | 4 | Product pages | Named by the client, barely present in search |

The real competition for most searches is a review site and a forum, not the two shops the client watches.

| Group | Example searches | Who ranks | Intent | Demand | Fit | Suggested page |
|---|---|---|---|---|---|---|
| Sizing | standing desk height calculator, what height should a standing desk be | rivalshop, two ergonomics sites | Informational with a tool | 9,300 a month | High | A height calculator with a size chart |
| Stability | standing desk wobble, most stable standing desk | forum, reviewsite | Commercial | signal, 14 forum threads this year | High | A wobble test of our own desks with video |
| Comparison | standing desk vs desk converter | reviewsite, bigretailer | Commercial | 2,400 a month | Medium | A comparison guide |

Three moves. Build the height calculator (the rival's is the only one and earns its links). Publish a wobble test with measurements nobody else has. Add reviews and a buying guide to the category pages to match the retailer.

## Illustration
Two made up drinks firms, Redbarn Cola and Kestrel Cola, fight for the same shelf. In search they are not each other's main problem. Someone who types "redbarn cola" wants Redbarn, and someone who types "how much sugar is in a can of cola" is likely to meet health bodies, publishers and nutrition tables. If Redbarn studies only Kestrel, it misses the sites that answer its customers' questions. Check the live results before naming them.

## Practical notes
- Turn off personal results and set the country. A signed in browser flatters sites you visit.
- Collect all results within a day or two, or you compare different weeks.
- Two backlink tools will disagree because each sees part of the web. Use one for the whole comparison.
- Traffic estimates miss searches nobody tracks, so small specialist sites look smaller than they are.

## Hand over to
`keyword-research` with the keyword gap. `topical-map` to place the gaps in a site plan. `on-page-seo` for page by page work. `link-building` with the link gap. `content-brief` for the first move. `seo-strategy` when the moves must compete with technical work.

## Limits
Say how many searches were checked on live results, which tools supplied numbers if any, the country and device, and the date of the results.
