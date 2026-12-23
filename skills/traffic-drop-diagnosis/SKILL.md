---
name: traffic-drop-diagnosis
description: Find out why organic traffic or rankings dropped across a site and what to do first, by sizing the drop, ruling out tracking and seasonal causes, splitting the loss by page, query, country and device, naming the kind of loss (rank, demand, click rate or pages gone) and matching it to a cause such as a Google update, a technical change, lost links, a competitor or a manual action. Use when asked why organic traffic dropped, why rankings fell or disappeared, whether a Google core update or a penalty hit the site, to diagnose a sudden or slow decline in clicks or impressions, or to plan a recovery.
metadata:
  version: 1.0.0
---

# Traffic drop diagnosis

A drop has one of a small number of causes, and each one leaves a different mark in the data. The job is to read the mark before anyone changes the site. Most failed recoveries come from fixing the wrong cause fast.

**Source.** Built from the working method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)) on client sites.

## Before you start (restate in five lines)
1. The site and what counts as the drop (clicks, rankings, leads or sales).
2. When it started, to the day if known, and whether it was a cliff or a slide.
3. What changed on the site in the four weeks before. Releases, redesigns, URL changes, plugins, content removed, hosting, consent banners, tracking tags.
4. Data you have. Search Console (best), analytics, a rank tracker, a crawl, server logs.
5. The two periods to compare. Same length, same days of the week. With no data, say the diagnosis is a list of suspects and not a finding.

## The method
1. **Check the drop is real.** Compare clicks in Search Console with organic sessions in analytics. If analytics fell and Search Console did not, the cause is tracking (a tag removed, a consent banner, a channel rule), not search. Stop and fix measurement.
2. **Check the season.** Compare with the same weeks last year. A drop that repeats every year is demand, not a fault.
3. **Size and shape.** Percent lost, the start date, cliff or slide. A cliff in one day points to a technical change, a manual action or an update. A slide over months points to decay, competitors or lost links.
4. **Split the loss.** By page, by query, by country, by device and by search type (web, image, video, news). Split brand from non brand. Run `scripts/gsc_compare.py` on two page exports and two query exports to get the losers and their share of the loss.
5. **Name the kind of loss for each big loser.** The table below. This is the step that decides everything after it.
6. **Match to a cause** with the cause table. Line the start date up with your own release log first, then with confirmed search updates and the manual actions report.
7. **Confirm with one more piece of evidence** before calling it. A crawl for technical causes, the live results for rank loss, the links report for lost links.
8. **Write the recovery plan.** The cause, the evidence, the first three actions, what not to touch, and the date to measure again.

## Kinds of loss
| What the data shows | Kind | Usually means |
|---|---|---|
| Position fell, impressions held | Rank loss | An update, a competitor, a page change, lost links, two of your pages competing |
| Position held, impressions fell | Demand loss | Season, a trend ending, fewer people searching |
| Position and impressions held, clicks fell | Click loss | A new search feature above you (AI answer, ads, map, videos), a worse title, a lost rich result |
| Impressions went to zero | Gone | Page removed, redirected, noindex, blocked, canonicalised away or dropped from the index |

## Causes and their marks
| Cause | Mark in the data | Confirm with | First action |
|---|---|---|---|
| Tracking broke | Analytics down, Search Console flat | Tag check on live pages | Fix the tag. No SEO change |
| Season | Same dip last year | Year on year chart | None. Report it as expected |
| Technical change | Cliff on a release date, pages "gone", one template or folder hit | Crawl, URL inspection, robots.txt and noindex history | Roll back or fix, then ask for recrawl |
| Site move or redesign | Drop starts on launch day, old URLs lose and new ones do not gain | Redirect test of the top old URLs | `site-migration` |
| Search update | Starts within days of a confirmed update, rank loss across many pages of one type | The engine's update log, the same page types falling | Compare losers with what now ranks. No panic edits |
| Manual action | Sharp loss, a message in the manual actions report | That report | Fix what it names and file a review |
| Competitor | A few queries, one or two new pages above you | Live results for those queries | `on-page-seo` on the losing pages |
| Content decay | Slow slide on older pages, dates and facts out of date | Page age and last update | `content-refresh` |
| Own pages competing | Position swings, two of your URLs swap for one query | Query and page export | Merge or refocus one page |
| Lost links | Slow rank loss on pages that held strong links | Lost links report, 404s with backlinks | Restore the page or redirect it |
| Search feature above you | Click loss on question searches, position unchanged | Look at the live results | Earn the feature or target searches without it |
| Server trouble | Crawl stats show errors or slow responses, pages dropping out | Crawl stats and host status, server logs | Fix hosting before anything else |

## Rules that matter
- One cause is rare on a big drop. Rank the causes by the share of lost clicks each explains.
- Never say "penalty" unless the manual actions report shows one. An update is not a penalty and has no review to file.
- Do not rewrite or delete pages in the first week after an update. Wait for the rollout to end, then compare.
- Brand clicks falling is a business signal (less advertising, bad press, a name change), not an SEO fault.
- If the start date is unknown, find it from daily clicks before doing anything else.
- Every cause in the answer carries its evidence. A suspect with no evidence is listed as "not confirmed".

## Output format
1. The verdict in three sentences. How big, since when, the most likely cause and how sure you are.
2. Before and after table. Clicks, impressions, brand and non brand.
3. Lost clicks by kind of loss, with share.
4. Biggest losers table. Page or query, before, after, kind, suspected cause, evidence.
5. Causes ruled out and how.
6. Recovery plan. First three actions with an owner, what to leave alone, the date to measure again.
7. The "Limits" line.

## Example
Two page exports for a solar installer, 28 days before and after a redesign went live. The files are in `examples/`. This is the script output, unedited.

```
python scripts/gsc_compare.py examples/pages-before.csv examples/pages-after.csv
```

| Measure | Before | After | Change |
|---|---|---|---|
| Clicks | 8260 | 5635 | -32% |
| Impressions | 208100 | 178550 | -14% |

The five biggest losers carry 99 percent of the lost clicks. The loss is concentrated. Look at these rows first.

| Cause | Rows | Clicks lost | Share |
|---|---|---|---|
| rank loss | 2 | 1860 | 69% |
| gone | 1 | 480 | 18% |
| demand loss | 1 | 330 | 12% |
| click loss | 3 | 35 | 1% |

| Top pages | Clicks | Impressions | Position | Cause |
|---|---|---|---|---|
| https://example.com/solar-panels/ | 2400 to 1150 | 61000 to 58000 | 4.2 to 8.9 | rank loss |
| https://example.com/solar-batteries/ | 1100 to 490 | 38000 to 35000 | 5.8 to 10.3 | rank loss |
| https://example.com/blog/solar-tax-credit-2025/ | 480 to 0 | 12000 to 0 | 3.0 to none | gone |
| https://example.com/blog/solar-in-winter/ | 520 to 190 | 26000 to 9800 | 4.4 to 4.6 | demand loss |

How to read it. The blog held, so this is not a site wide update. Two money pages lost rank on the day their template changed, which makes the redesign the first suspect, so compare the old and new versions of those two pages for removed copy, headings and internal links. The tax credit page is gone because its URL changed to a 2026 version with no redirect, which is a one line fix. The winter article lost demand, not rank, so it needs no work.

## Related skills
`site-migration` (a drop after a move), `technical-seo` (pages gone or not indexed), `content-refresh` (single pages that decayed), `on-page-seo` (a page outranked), `seo-reporting` (explaining the change to a client).

## Limits
Say which data you had, whether both periods matched in length and weekdays, whether a year on year check was possible, and which causes stay "not confirmed".
