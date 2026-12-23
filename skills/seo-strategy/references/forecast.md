# Forecast method

A forecast is a range with its working shown. It is never one number and never a promise. Use the site's own data wherever it exists.

## Inputs

| Input | Where from | If missing |
|---|---|---|
| Target searches with monthly impressions | Search Console, 28 days, for searches the plan will work on | A keyword tool's volume, marked as an estimate. With neither, do not forecast |
| Current average position and clicks | Search Console | None, for a new page |
| The site's own click rate by position | Search Console, all non brand searches, grouped into positions 1, 2, 3, 4 to 5, 6 to 10, 11 to 20 | Say there is too little data and give only a low range |
| Visits to leads or sales rate | Analytics, organic visits only | Ask. Never borrow an industry average without saying so |

## Build the site's own click rate table

Export non brand searches for the last three months. Put each search in a bucket by its average position. For each bucket, add up clicks and impressions and divide. Use buckets with at least a few thousand impressions. A bucket with less is "too little data".

| Position bucket | Clicks | Impressions | Click rate |
|---|---|---|---|
| 1 | | | |
| 2 | | | |
| 3 | | | |
| 4 to 5 | | | |
| 6 to 10 | | | |
| 11 to 20 | | | |

Click rates differ a lot between sites and kinds of search. A search with an AI answer, ads and a map above the results pays far less at position 1 than a plain one. That is why the site's own table beats any published curve.

## The sum

For each group of target searches.

```
gain = impressions x (click rate at target bucket - click rate now)
```

Then three cases.

| Case | Assumes |
|---|---|
| Low | A third of the target searches reach the target bucket |
| Likely | Two thirds reach it |
| High | Nearly all reach it |

Turn clicks into leads or sales with the site's own rate. Give all three.

## Timing

Give timing as a range too, and tie it to the kind of work.

| Work | First movement usually seen |
|---|---|
| Fixing a block on indexing | Days to a few weeks after recrawl |
| Improving a page already near page one | A few weeks to two months |
| A new page on an established site | One to three months |
| A new page on a new site | Several months |
| Links and authority | Months, and the slowest of all |

These are starting ranges from practice, not rules. Say so.

## What to write next to every forecast
- The date and the period of the data.
- Which inputs were measured and which were estimated.
- What would make it wrong. A search update, a new search feature above the results, a competitor's move, the season, work that slips.
- That impressions already count the season, so a forecast from summer data on a winter product will be off.

## Never
- One number with no range.
- A published click rate curve presented as this site's.
- A promise of a position or a date.
- Brand searches in the forecast. SEO work does not create them.
