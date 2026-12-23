---
name: seo-reporting
description: Build a monthly or quarterly SEO report that leads with business outcomes, explains every rise and drop, and ends with next steps, from Search Console, GA4, rank tracking and backlink data. Use when asked for an SEO report, a client report, monthly SEO results, KPIs for SEO, how to explain a traffic change to a client, how to report AI referral traffic from ChatGPT or Perplexity, impressions up but clicks down, or an executive summary of SEO performance. To find the cause of a drop use traffic-drop-diagnosis.
metadata:
  version: 1.0.0
---

# SEO reporting

Report outcomes, not activity. Traffic, leads and revenue lead the report. "We published four posts" is context, never the headline. A report with no conversion line is an activity log.

**Source.** Built from the field method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)), refined on real client work.

## Set once, keep every month
1. **One main goal metric** agreed with the client, such as organic revenue, qualified leads, bookings or profile calls.
2. **A fixed set of KPIs.** Visibility (impressions, average position, tracked rankings, share of voice), traffic (organic clicks, AI referral sessions), results (engaged sessions, key events, revenue), authority (referring domains, AI answer mentions).
3. **A fixed keyword set** split into brand and non brand and by topic group.
4. **Fixed sources.** Traffic from GA4, search visibility from Search Console, rankings from the rank tracker. Never mix Search Console clicks and GA4 sessions in one line without labels.
5. **One definition of AI referral traffic**, kept the same each month. Footnote any other count.
Changing definitions mid engagement destroys trust.

## The method each period
1. Pull Search Console for a window ending three days ago (data lag). Filter by query type and by page or folder.
2. Pull GA4 for organic and AI referral sessions, engaged sessions, key events and revenue.
3. Pull rankings, share of voice and whether the domain appears in AI answers for target queries.
4. Pull new referring domains and notable links if links are in scope.
5. Compare month on month, year on year for seasonal businesses, and a three month rolling average to smooth noise. Show both percent and absolute change.
6. Split before you conclude. Brand against non brand, informational against commercial, by topic group and page type.
7. Explain each change by the work or event behind it. Diagnose any drop of 15 to 20 percent or more on a group before sending (algorithm update, deindexing, cannibalisation, tracking break).
8. Mark every event on the trend lines. Updates, migrations, publishing bursts, tracking changes.
9. Write the summary and the next steps.

## Rules that matter
- Impressions up with clicks flat or down is common now that AI answers close more searches. Say it before the client notices it, and point to visibility and lead quality.
- Rankings are a leading signal, not the win. If clicks and conversions are flat, say so.
- Take brand traffic out of non brand claims. Brand growth is not SEO work you can claim.
- Own the setbacks. What happened, why, what we are doing.
- Cut metrics nobody can act on.
- State the exact date range, the attribution model and the lookback window.

## Output format
1. Summary in three to five sentences. Main goal change, why, what is next.
2. KPI table. Metric, this period, last period, change, year on year where seasonal.
3. Wins and drops by topic group, each with its cause.
4. Work done, as context.
5. Three to five priorities for next period, each tied to the data shown.
6. Notes. Date range, sources, definitions, events.

## Example
The first page of a monthly report for a solar installer. Illustrative data.

Summary. Organic quote requests rose from 96 to 118, up 23 percent, and this is the number the business set as its goal. The rise came from the rebuilt battery page, which moved from position 14 to 6 for cost searches. Total clicks fell 4 percent because winter articles are out of season, the same dip as last year. Next month the panel category pages get the same rebuild.

| Metric | This period | Last period | Change | Year on year |
|---|---|---|---|---|
| Organic quote requests | 118 | 96 | +23% | +31% |
| Non brand clicks | 12,400 | 12,900 | -4% | +9% |
| Brand clicks | 2,150 | 2,090 | +3% | +12% |
| Searches on page one | 341 | 322 | +19 | not tracked last year |
| Visits from AI assistants | 96 | 71 | +25 | not tracked last year |
| Pages indexed, of pages submitted | 398 of 412 | 396 of 412 | +2 | not tracked last year |

| Topic group | Clicks | Change | Cause |
|---|---|---|---|
| Battery cost | 1,240 | +810 | Page rebuilt on the 3rd with a price table. Position 14 to 6 |
| Winter performance | 620 | -1,150 | Season. Position unchanged at 4.5, impressions down 60 percent, same as last year |
| Panel cleaning | 980 | -40 | No change |
| Tax credit | 60 | -420 | The 2025 URL was replaced with no redirect. Fixed on the 19th, recovering |

Notes. 28 days ending on the last Sunday of the month against the 28 days before. Clicks from Search Console, quote requests from analytics, organic only. Brand means searches with the company name.
