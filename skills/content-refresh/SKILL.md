---
name: content-refresh
description: Find which published pages to update from Search Console and GA4 data and turn each problem into a refresh brief with evidence and a before and after measurement. Use when asked why traffic dropped on a page, to find content decay, striking distance or quick win keywords (positions 4 to 20), pages with low click through rate, keyword cannibalisation between your own pages, queries a page does not answer, outdated content to update, or to plan a content refresh or content pruning. A drop across the whole site has its own skill, traffic-drop-diagnosis.
metadata:
  version: 2.0.0
---

# Content refresh

Published pages lose traffic over time. This skill finds the pages worth fixing, says exactly what to change and how to measure it. Nothing is rewritten or republished without the person's approval.

**Source.** Built from the field method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)), refined on real client work.

## Ground rules
- **Protect winners.** A page that holds its clicks is not refreshed because it is old.
- **Change the part that failed.** Keep the URL, the angle, the links and the sections that earn clicks.
- **Never fake freshness.** The date changes only when the content did. No swapping the year in a title over old text.
- **Never delete** a page from here. Merging, redirecting and removing are proposals that need a clear yes, with the page's clicks and links listed beside them.
- **One open change per page.** Do not start a second while the first is being measured, unless it fixes a wrong fact.
- **Never invent** the new figure. An old statistic with no newer source is cut or dated, not updated by guess.

## Where the facts come from
Search Console for clicks and queries. Analytics for what visits lead to. The live results for why a page lost. The page's own history (CMS revisions, or the Internet Archive) for what changed. The owner for prices and products. When Search Console and analytics move in different directions, solve that first. It is often tracking.

## Start with the case
| Case | Do |
|---|---|
| The whole site fell | Stop. Use `traffic-drop-diagnosis` |
| A handful of pages fell | The full method |
| "Find quick wins" | Steps 1, 2 and 5, striking distance first |
| "Our blog is old, clean it up" | Step 1, then the keep, fix, merge, retire table for every page |
| One named page | Steps 3 to 6 for that page |
| Under about 1,000 clicks a month | Percentages jump around. Use 90 day windows and read more than you count |

## Questions worth asking
1. Which pages bring leads or sales? Default. Order by clicks and say so.
2. Did anything change on the site in this period? Default. State that no change log was seen.
3. How many refreshes can you do a month? Default. Four.

## Data to pull
| Data | Window | If missing, write |
|---|---|---|
| Search Console by page and by query and page | The last 28 days ending three days ago, the 28 before, and the same weeks last year | Ask for an export. Never guess positions |
| Analytics, organic landing pages | Same windows. Sessions, engaged sessions, key events | skipped: no access, order is by clicks only |
| Last real update and author | From the CMS | skipped: dates read from the pages |
| Backlinks by page | Now | skipped: check before any merge or removal |

Use the year on year window for anything seasonal, and 16 months of weekly clicks to see whether a fall is a slide or a step.

## Checks along the way
`references/checks.md` holds 71 lines in eleven groups, each with the fault and the fix, and a table of which groups fit which job. It also shows how to save the old version, how to map queries to sections (the quickest way to fill "do not touch"), how to find stale facts across a site, and how to clean up an old blog.

## The method

### Step 1. Find the problems
Run the script on the query and page export, then apply these triggers. They are starting points. Loosen them on a small site, tighten them on a large one.

| Problem | Trigger |
|---|---|
| Decay | Page clicks down about 20 percent or more against the previous window (last year if seasonal) with at least 50 clicks before, or the main query down five positions or more |
| Striking distance | A query at average position 4 to 20 with at least 50 impressions |
| Low click through | Below about 60 percent of what is normal for that position on this site, with at least 200 impressions |
| Pages competing | Two or more of your URLs each take 20 percent or more of the impressions for one query |
| Unanswered query | 30 or more impressions, and its main words appear in no heading or paragraph |
| Outdated | A year in the text two or more years old, a changed price, law or product name, or no update for about 180 days on a fast moving subject |

Build "normal for that position" from the site's own non brand queries over 90 days, grouped by position. A click rate curve from another site is not evidence here.

### Step 2. Check it is not something else
| Looks like decay | Is really | Test |
|---|---|---|
| Clicks fall, position holds, impressions fall | Less demand | Same weeks last year, and other pages on the subject |
| Clicks fall, position and impressions hold | A feature above the results | Look at the live results for the query |
| Falls to zero | Technical | URL Inspection, redirects, noindex |
| Falls on one day with many others | Update or release | `traffic-drop-diagnosis` |
| Clicks move to another of your pages | Clash | Query and page table |

Only a page that lost rank, or never had it, is a content problem.

### Step 3. Read the page against today's winners
Open the page and the top three for its main query. Answer with quotes.
1. What does the page say that is no longer true?
2. What do the winners cover that it does not?
3. Has the type of page that ranks changed (guides then, tools or videos now)?
4. Does the first screen still answer the query?
5. Which section holds the queries that still earn clicks? Mark it "do not touch".
6. What could we add now that we could not when it was written?

### Step 4. Decide the fate
| Fate | When | What happens |
|---|---|---|
| Leave | It holds its clicks | Nothing. Check facts yearly |
| Light fix | Facts, title or opening are the problem | Hours. Same structure |
| Section work | One or two missing or weak sections | A day. Add, move or rewrite those only |
| Rebuild | Type or intent changed, or most of it is wrong | New brief, same URL if the subject is the same |
| Merge | Another page answers the same query better | Move the useful parts, then 301 |
| Retire | No clicks for 12 months, no links, no use to customers | Ask first. 410, or redirect if something close exists |

Lack of traffic alone is not a reason to retire. Policy, support and sales pages have other jobs.

### Step 5. Choose the change
| Problem | Position | Usual change |
|---|---|---|
| Striking distance | 4 to 10 | Title and opening tune, links in from related pages |
| Striking distance, page answers well | 11 to 20 | Links first, from your own pages and from other sites. Leave the text |
| Striking distance, page answers badly | 11 to 20 | A new or better section, then links |
| Low click through | Any | New title and description. If a feature takes the clicks, aim for it or move on |
| Decay, facts old | Any | Correct every fact, not only the date |
| Decay, rivals better | Any | Close the gap, then add one thing they lack |
| Pages competing | Any | Merge, separate the intents, or repoint links. Never rewrite both at once |
| Unanswered query, same reader | Any | Add a section with its own heading |
| Unanswered query, other reader | Any | New page. Send it to `topical-map` |

### Step 6. Write the refresh brief
Problem, evidence rows, sections affected, the exact change, do not touch, new facts needed with sources, links to add, effort and the measurement plan. "Improve the intro" is not a change. "Replace the first two paragraphs with a short answer giving the price range" is.

### Step 7. Put them in order
Wrong facts, prices or legal text go first. Order the rest by judgement, with one reason each.

| Ask | Moves it up |
|---|---|
| What does the page bring? | It drives leads or sales now |
| How much is lost or within reach? | More clicks than most other briefs |
| How sure is the cause? | Proven in steps 2 and 3 |
| How long does it take? | Hours, not days |

A page that brings leads beats one with more clicks and no buyers. When the cause is a guess, test it before you spend a day on the fix. Leave what nobody would miss.

### Step 8. Measure
The before window is the 28 days that triggered the brief. The after window is the same length and starts seven days after republishing, so recrawl noise is left out. Confirm the new version was crawled before the clock starts. Compare with a group of similar pages you did not touch.

| Result | Rule of thumb | Do next |
|---|---|---|
| Won | Better than the untouched group by a clear margin | Repeat the same kind of change elsewhere |
| Neutral | Within normal weekly swings | Wait another 28 days, then look at links |
| Lost | Worse than the group | Compare with the saved old version and restore what was cut |

## Judgement calls
| Situation | Do this |
|---|---|
| The page fell and everything in it is right | Leave the text. Look at links, demand and what now sits above it |
| The owner wants a new date on all posts | Say no with the reason, and offer ten real updates |
| The page earns clicks for something you do not sell | Keep it cheap. Facts and one useful link |
| Two causes fit | Fix the one that is a plain fault first (a wrong price, a lost link), measure, then the other |
| The writer wants to rewrite it all | Show the query map. Rewrite what earns nothing |
| A strong page needs a new fact and it is measured now | Correct the fact. Note the day, and carry on measuring |
| No new source can be found | Date the old figure in the sentence or cut it |
| The refresh lost | Put the old part back before you try a third idea |

## Places a quick pass misses
- Screenshots of old software, and prices inside images.
- The year in a slug, a file name, the meta description or structured data.
- Dead source links, and links to products no longer sold.
- Comments that correct the article.
- Pages in the "outdated" list that were updated last month with only a new date.
- Search Console rows with `#section` addresses, which belong to the same page.
- A competing page on your own subdomain.

## Output
Save as `seo/refresh-<date>.csv` (the list) with one short brief per page in `seo/refresh-<slug>.md`. The list is a table, best first. The summary above it is bullets. Total clicks lost and within reach, the first four jobs, pages to leave alone, questions for the owner.

| Page | Problem | Evidence | Fate | Change | Do not touch | Effort | Expected effect | Before window | After window starts |
|---|---|---|---|---|---|---|---|---|---|

Expected effect is written in words or as a range from the site's own click rates, never as a promise. End with pages checked with no problem found, then limits.

## Done means
- Every page on the list has evidence from data and from reading it.
- Demand, features, technical causes and clashes were ruled out for each.
- Every brief has a "do not touch" line and both windows.
- Old versions were saved before editing.
- Changed text went through `content-qa`.
- Groups in `references/checks.md` that fit the job and were not checked are named.
- Results were written back to the list as won, neutral or lost.

## Rules that matter
- Check the results page before blaming the page. An AI answer or a video row lowers clicks with no page problem.
- Analytics is supporting evidence. Low engagement hints at a mismatch with intent. Key events decide which brief goes first.
- Do not measure two changes at once.

## Script
`scripts/gsc_quick_wins.py` reads a Search Console export and prints the three lists this skill starts from. Searches in positions 4 to 20, searches in the top five that earn few clicks, and searches split across two or more of your pages. It needs Python 3 and nothing else. Export queries and pages together if you can, because the third list needs both.

```
python scripts/gsc_quick_wins.py export.csv --min-impr 100 --low-ctr 2.0
```

## Example
The sample export in `examples/gsc-export.csv` holds twelve rows for a solar installer. This is part of the script output, unedited.

| Query | Page | Impressions | Clicks | Position |
|---|---|---|---|---|
| solar battery cost | https://example.com/solar-batteries/ | 7300 | 41 | 14.5 |
| do solar panels work in winter | https://example.com/blog/solar-in-winter/ | 5200 | 96 | 4.6 |
| solar panel cleaning cost | https://example.com/blog/cleaning-solar-panels/ | 3100 | 22 | 11.2 |

| Query | Impressions | Pages sharing it |
|---|---|---|
| solar battery cost | 9800 | https://example.com/solar-batteries/ (7300 impressions, position 14.5)<br>https://example.com/blog/is-a-solar-battery-worth-it/ (2500 impressions, position 12.1) |

The refresh brief that follows from the first row.

| Field | Value |
|---|---|
| Page | https://example.com/solar-batteries/ |
| Problem | Two pages share "solar battery cost" and neither is on page one |
| Evidence | 9,800 impressions in the period, positions 14.5 and 12.1, 69 clicks between them |
| Change | Make the product page the one answer for cost. Add a price table by battery size and an installed cost range near the top. Cut the cost section from the blog post to two lines and link it to the product page with the anchor "solar battery cost" |
| Do not touch | The blog post's main subject, whether a battery is worth it. It ranks for other searches |
| Measure | Position and clicks for "solar battery cost" on the product page, 28 days before against 28 days after, starting seven days after republishing |

## Illustration
Three kinds of ageing, shown on articles a made up phone repair shop might own. No traffic data is claimed.

| Article | Ages how | Refresh |
|---|---|---|
| "Best refurbished phone to buy" | Within a year, when new models come out | Rebuild yearly at the same URL, with no year in the slug |
| "How to change the ringtone on your phone" | When the settings menu changes | Check each system update, replace the steps and pictures |
| "Why phone batteries wear out" | Slowly | Leave alone. Check sources once a year |

One refresh calendar for all three would waste work on the last and come too late for the first.

## Practical notes
- Average position gets worse when a page starts ranking for more queries. Look at the main query alone before calling it decay.
- Compare windows with the same weekdays and holidays.
- The newest data in Search Console is preliminary and can still change. End the window three days ago.
- A new title can cause a short wobble. Do not undo it in week one.
- A merge shows its value at the surviving URL plus the old one, so add them together.

## Hand over to
`content-brief` for rebuilds, with the refresh brief attached. `on-page-seo` for a full comparison of one page. `seo-article-writing` then `content-qa` for new text. `technical-seo` for redirects after a merge. `internal-linking` for links in. `seo-reporting` gets the results.

## Limits
Say which windows were compared, whether a year on year check was possible, whether results pages were read live, and which pages had too few clicks to judge.
