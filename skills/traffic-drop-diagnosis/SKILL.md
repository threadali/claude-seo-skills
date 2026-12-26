---
name: traffic-drop-diagnosis
description: Find out why organic traffic or rankings dropped across a site and what to do first, by sizing the drop, ruling out tracking and seasonal causes, splitting the loss by page, query, country and device, naming the kind of loss (rank, demand, click rate or pages gone) and matching it to a cause such as a Google update, a technical change, lost links, a competitor or a manual action. Use when asked why organic traffic dropped, why rankings fell or disappeared, whether a Google core update or a penalty hit the site, to diagnose a sudden or slow decline in clicks or impressions, or to plan a recovery.
metadata:
  version: 2.0.0
---

# Traffic drop diagnosis

A drop has one of a small number of causes, and each one leaves a different mark in the data. The job is to read the mark before anyone changes the site. Most failed recoveries come from fixing the wrong cause fast.

**Source.** Built from the working method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)) on client sites.

## Ground rules
- **No changes during the diagnosis.** The exception is a proven block, such as a sitewide noindex. Report that at once and ask for a yes to fix it.
- **Never say "penalty"** unless the manual actions report shows one. An update is not a penalty and has no review to file.
- **Every cause carries its evidence.** A suspect with no evidence is listed as "not confirmed".
- **Name an update only from the engine's own status page,** with its start and end dates. Do not work from memory or rumour.
- **Do not promise recovery** or a date for it.
- **Calm first.** Say within the first lines whether this is urgent.

## How urgent is it
| Sign | Urgency |
|---|---|
| Home page or whole templates return errors, noindex or a robots.txt block | Now. Fix within hours |
| Security warning, hacked pages, manual action | Now |
| One template or folder fell on one day | This week |
| Money pages lost several positions | This week, diagnosis before edits |
| Slow slide over months | Plan it |
| Same dip as last year | Not urgent |

## Where the facts come from
Search Console first, because it measures search itself. Then the site's release log, the live site, analytics, a crawl, the engine's status dashboard, and a rank tracker. A rank tracker checks a few words from one place, so it never overrules Search Console. When two sources disagree, that disagreement is the first clue.

## Before you start (restate in five lines)
1. The site and what counts as the drop (clicks, rankings, leads or sales).
2. When it started, to the day if known, and whether it was a cliff or a slide.
3. What changed in the four weeks before. Releases, redesigns, URL changes, plugins, content removed, hosting, consent banners, tracking tags.
4. Data you have, and what is missing.
5. The two periods to compare. Same length, same days of the week. With no data, say the diagnosis is a list of suspects and not a finding.

## Questions worth asking
1. What changed on the site or the business that month? Default. "Not known", and look for traces in the CMS and the Internet Archive.
2. Did paid ads, email or press change too? Default. Not checked.
3. Can I see Search Console, including manual actions and page indexing? Default. Suspects only.

## Checks along the way
`references/checks.md` opens with what to do in the first hour, then holds 66 lines in eleven groups that follow the steps, each with the fault and the fix. Tick G before you write a verdict. It also shows how to rebuild a change log when "nothing changed", how to read ten lost queries, what can be said with little data, and plain wording for the client.

## The method

### Step 1. Check the drop is real
| Search Console clicks | Analytics organic sessions | Reading |
|---|---|---|
| Down | Down by a like amount | Real |
| Flat | Down | Tracking. Tag removed, consent banner, channel rule, script error. Stop and fix measurement |
| Down | Flat | Check property (www, http, subfolder), filters and dates. Then look at whether another channel is mislabelled |
| Impressions down sharply, clicks flat | Flat | A change in how impressions are counted, or in what rank tools and bots load. Look for a note from the engine or the tool on that date |

### Step 2. Find the day
Plot daily clicks for 16 months. Mark the first day under the normal range for that weekday. Then name the shape.

| Shape | Suspects first |
|---|---|
| Cliff in a day, whole site | Block, noindex, host failure, manual action, hack |
| Cliff in a day, one template | Release, redirect fault, canonical fault |
| Step over one to three weeks | Search update |
| Slide over months | Decay, rivals, lost links, changing results |
| Saw teeth | Your own pages competing, or server trouble |
| Short dip then back | Outage, holiday, reporting gap |

### Step 3. Check the season
Compare with the same weeks last year, matched by weekday. A drop that repeats each year is demand. With under a year of data, compare with a public trends tool and say it is weaker evidence.

### Step 4. Split the loss
By page, query, country, device and search type (web, image, video, news, Discover). Split brand from non brand. Run the script on two page exports, then on two query exports.

```
python scripts/gsc_compare.py before.csv after.csv
```

| Loss sits in | Look at |
|---|---|
| One device | Mobile rendering, pop-ups, a results layout change |
| One country | hreflang, a geo redirect, a new local rival |
| One folder or template | Release log for that template |
| One search type | News or Discover rules, a video or image change |
| Brand searches | Advertising, press, name change, a rival bidding on the name |
| Everything evenly | Host, sitewide setting, broad update |

### Step 5. Name the kind of loss for each big loser
This decides everything after it.

| What the data shows | Kind | Usually means |
|---|---|---|
| Position fell, impressions held | Rank loss | An update, a competitor, a page change, lost links, two of your pages competing |
| Position held, impressions fell | Demand loss | Season, a trend ending, fewer people searching |
| Position and impressions held, clicks fell | Click loss | A new search feature above you (AI answer, ads, map, videos), a worse title, a lost rich result |
| Impressions went to zero | Gone | Page removed, redirected, noindex, blocked, canonicalised away or dropped from the index |

### Step 6. Match to a cause
Line the start date up with your own release log first, then with confirmed search updates, then with the manual actions report. The marks to look for are here. Tests for each cause, step by step, are in `references/cause-tests.md`.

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

### Step 7. Try to prove yourself wrong
For the leading cause ask what else would have to be true. If a template change is to blame, pages that did not use it should have held. If an update is to blame, rivals of one kind should have gained. If neither holds, the cause is wrong or not alone. Then get one more piece of evidence of a different kind. A crawl, the live results, or the links report.

### Step 8. Share out the blame
One cause is rare on a big drop. Give each cause its share of the lost clicks and a level of certainty.

| Certainty | Means |
|---|---|
| Confirmed | Date, pages and a direct test all agree |
| Likely | Two of the three agree |
| Not confirmed | Only one, or only a hunch |

The shares should add up to roughly the whole loss. Write "unexplained" for the rest.

### Step 9. Write the recovery plan
The cause, the evidence, the first three actions with owners and effort, what not to touch, the date to measure again, and the sign that would show the plan is wrong.

| Cause type | Recovery normally needs |
|---|---|
| Block or fault | A fix and a recrawl. Days to weeks |
| Redirect fault after a move | Correct redirects. Weeks |
| Update, quality of pages | Better pages across the affected type. Often months, and sometimes the next broad update |
| Decay | Refresh page by page. Weeks each |
| Manual action | Fix, then a review by the engine |
| Demand | Nothing in SEO. Move effort to searches with demand |

These are rough ranges from common experience, not promises.

## Judgement calls
| Situation | Do this |
|---|---|
| A release and an update in the same week | Compare templates the release did not touch. Share the loss between both and say how sure you are |
| The team wants to roll everything back | Roll back only what the evidence points at. A second big change hides the first |
| Rank fell by one or two places everywhere | Look at demand and layout first. Then compare with last year. It may be normal movement |
| The best page fell and nothing explains it | Say "not confirmed". Restore lost links and old facts, which can do no harm, and look again in four weeks |
| The owner has already changed twenty things | Stop further edits, list them with dates, and restart the clock |
| The loss is real and clicks were worthless | Say that too. Compare leads from those pages before spending on them |
| The drop hides a longer slide | Repair the cliff first, then treat the slide as its own job with `content-refresh` |

## Places a quick pass misses
- `X-Robots-Tag` headers and firewall rules added by another team.
- A property that no longer covers the site after a move to https or www.
- Pages that dropped because their links from the menu or home page were removed, though the pages did not change.
- A robots.txt from staging that went live with the release.
- A consent banner that cut analytics on the same day as a real, smaller loss.
- A content team that deleted or merged articles that month.
- Expired products and events that earned most of the clicks.
- Hacked pages, seen as thousands of odd URLs or foreign words in the query list.

## Rules that matter
- Do not rewrite or delete pages in the first week after an update. Wait for the rollout to end and one full week more, as Google advises for core updates, then compare that week with a week before the rollout began.
- Brand clicks falling is a business signal, not an SEO fault.
- Never compare a month with a holiday to one without.

## Output
Save as `seo/drop-<domain>-<date>.md`. The findings are short bullets. The numbers are tables.
1. Verdict in three sentences. How big, since when, the most likely cause and how sure you are. Then the urgency.
2. Before and after table. Clicks, impressions, brand and non brand.
3. Lost clicks by kind of loss, with share.
4. Biggest losers. Page or query, before, after, kind, cause, evidence.
5. Causes ruled out, and how.
6. Recovery plan. Action, owner, effort, expected effect, check on.
7. What to leave alone.
8. Limits, always the last line.

For a manager, give parts 1 and 6 on one page, without jargon.

## Done means
- Search and analytics were compared, or the gap is stated.
- The start day was found in data, not taken from memory.
- Pages covering at least about 80 percent of the lost clicks have a kind and a cause.
- The main cause survived step 7.
- Every ruled out cause names its test.
- The plan has a date to measure again.
- Every group in `references/checks.md` is ticked, or named as not checked with a reason.

## Script
`scripts/gsc_compare.py` needs Python 3 and nothing else. It takes two Search Console exports of the same kind (pages or queries), gives totals, the share of the loss by kind, and the biggest losers.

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

## Illustration
Two made up shops show why the season check comes before anything else. No data was read.

- A shop that sells **Christmas** decorations can expect to lose most of its search clicks every January. Position holds, impressions fall. Compared with December it is a disaster, compared with last January it is normal.
- A retailer of souvenirs for a sports event held every four years can expect demand to rise and vanish on a cycle of years, so even last year is the wrong comparison. Use the trend of demand itself, and judge the site by position.

## Practical notes
- Search Console counts days in Pacific Time (only the 24 hour view uses your own), so a release can appear on another day. Allow a day either side.
- The page table and the query table do not add up to the same total, because rare queries are hidden.
- A long update can overlap with your release. Compare a template that did not change to separate them.
- After a removal or block, impressions fall in days for pages crawled often and in weeks for deep ones. A slow fall can still have a sudden cause.
- Annotate the chart with releases from today on. The next diagnosis will take an hour instead of a day.

## Hand over to
`site-migration` for a drop after a move. `technical-seo` for pages gone or not indexed, with the URL list. `content-refresh` for single pages that decayed. `on-page-seo` for a page outranked. `eeat-audit` when an update hit advice pages. `link-building` for lost links. `seo-reporting` to explain it to a client.

## Limits
Say which data you had, whether both periods matched in length and weekdays, whether a year on year check was possible, and which causes stay "not confirmed".
