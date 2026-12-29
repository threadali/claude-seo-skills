---
name: seo-reporting
description: Build a monthly or quarterly SEO report that leads with business outcomes, explains every rise and drop, and ends with next steps, from Search Console, GA4, rank tracking and backlink data. Use when asked for an SEO report, a client report, monthly SEO results, KPIs for SEO, how to explain a traffic change to a client, how to report AI referral traffic from ChatGPT or Perplexity, impressions up but clicks down, or an executive summary of SEO performance. To find the cause of a drop use traffic-drop-diagnosis.
metadata:
  version: 2.0.0
---

# SEO reporting

Report outcomes, not activity. Traffic, leads and revenue lead the report. "We published four posts" is context, never the headline. A report with no conversion line is an activity log.

**Source.** Built from the field method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)), refined on real client work.

## Ground rules
- **Never invent or smooth a number.** Missing data is "not available this month" with the reason.
- **Never hide a fall.** Put it in the first five sentences with its cause, or with "cause not found yet" and a date.
- **Never claim brand growth,** seasonal growth or paid traffic as SEO work.
- **No cause without evidence.** Write "caused by" only when the date, the pages and a check agree. Otherwise write "likely" or "at the same time as".
- **Client data stays private.** No names, revenue or screenshots in any public place or tool the client has not approved.
- **Drafts only.** The person sends the report.

## Where the facts come from
| Number | Source | Never |
|---|---|---|
| Clicks, impressions, position | Search Console | Mixed with sessions in one line without labels |
| Sessions, key events, revenue | Analytics, organic only | Taken from a rank tool's estimate |
| Leads that became sales | The CRM or the owner | Assumed |
| Tracked rankings | One rank tracker, fixed list | Changed without a note |
| Referring domains | One link tool | Compared between tools |

Clicks and sessions never match exactly. Say so once in the notes. If they move in different directions, find out why before the report goes out.

## Start with the case
| Reader | Lead with | Length |
|---|---|---|
| Owner or director | Leads, sales, cost, what is next | One page |
| Marketing manager | The same, then topic groups and causes | Two to four pages |
| Technical or content team | What to fix, by URL | A list |
| First report of a contract | Baseline and definitions, no claims of growth | Two pages |
| Quarterly review | Progress against the plan, what to stop | Three to five pages |
| After a bad month | The fall first, cause, plan, then the rest | One page plus evidence |

By business. A shop reports organic revenue and margin categories. A local business reports calls, directions and bookings. Software reports sign ups or demo requests, then paying customers. A publisher reports readers who return and revenue for each visit.

## Questions worth asking
1. Which one number would you defend to your boss? Default. Leads from organic search.
2. What happened in the business this period (prices, stock, ads, press, staff)? Default. "No events reported".
3. Has any tracking changed? Default. Checked by comparing tag dates and sudden jumps.

## Set once, keep every month
1. **One main goal metric** agreed with the client.
2. **A fixed set of KPIs.** Few enough to read at a glance, often six to ten. Visibility, traffic, results, authority.
3. **A fixed list of searches,** split into brand and non brand and by topic group.
4. **The brand filter,** with every misspelling, written down.
5. **One definition of AI referral traffic.** Name the referrers counted.
6. **The comparison windows.**

Changing a definition in the middle destroys trust. If you must, show both versions for one period.

## Checks along the way
`references/checks.md` holds the lines to tick in twelve groups, each with the fault and the fix, and a table of which groups fit which job. It also shows how to split a change in clicks into its parts, how to tell whether the work did it, how to explain an average position, how to report a small site, how to write the hard month, how to correct a wrong report, and how to take over from another agency.

## The method

### Step 1. Check the data before reading it
- Same number of days, same weekdays, ending at least three days ago.
- Right property, no leftover filter.
- Tag working on every day. A day at zero is a fault.
- Key events not counted twice. Compare with real leads for one week.
- Bot spikes, seen as one country or one page with no engagement.

If a check fails, fix it or mark the number. Do not build a story on it.

### Step 2. Pull and compare
Month on month for speed, year on year for season, and a three month average for direction. Show percent and absolute change, because 100 percent of 4 is 4.

| Change | Read it as |
|---|---|
| Under about 10 percent on small numbers | Normal movement. Say "steady" |
| 10 to 20 percent | Worth a sentence with the likely cause |
| Over about 20 percent on a group | Must have a cause, or a date by which there will be one |

### Step 3. Split before you conclude
Brand against non brand. Topic groups. Page types. Buying against learning searches. Country and device if they matter. A flat total often hides one group rising and one falling.

### Step 4. Name the kind of change
| Position | Impressions | Clicks | Kind |
|---|---|---|---|
| Better | Up | Up | Rank gain |
| Same | Up | Up | More demand |
| Same | Up | Flat or down | A feature takes the clicks, or impressions from new low positions |
| Worse | Same | Down | Rank loss. Go to `traffic-drop-diagnosis` if it is large |
| Same | Down | Down | Less demand or season |

Impressions up with clicks flat or down can mean that an AI answer or another feature closes the search. Say it before the client notices it, show the queries where it happens, and point to leads. Say "likely" unless you looked at the live results.

### Step 5. Tie each change to an event
Keep a log with dates. Work released, search updates from the engine's own status page, site releases, price changes, campaigns, tracking changes. Mark them on the charts. An event in the same week is a suspect, not proof.

### Step 6. Check the work paid off
For each piece of work done two to three months ago, compare before and after with pages that were not touched. Won, neutral or lost. Report the losses too. This is what makes the next plan believable.

### Step 7. Write the summary
Three to five sentences in this order. The main goal and its change. Why. The most important fall or risk. What happens next. What you need from them. No acronyms.

| Weak | Strong |
|---|---|
| "We saw great growth in visibility" | "Quote requests rose from 96 to 118" |
| "Traffic was impacted by seasonality" | "Winter articles lost 1,150 clicks, the same fall as last January" |
| "We will continue to optimise" | "Next month we rebuild the three panel pages. Draft on the 10th for your approval" |

### Step 8. Choose next steps
The few that matter, usually three to five, each tied to a number in the report, with an owner, effort, date and expected effect in words. Drop last month's items that nobody will do, and say so.

## Reporting visits from AI assistants
- Count sessions whose referrer is a named assistant. List the names in the notes.
- Some visits arrive with no referrer, so treat the count as a minimum.
- Do not claim a number for clicks from AI summaries on the results page unless the report you use shows them apart.
- Naming in answers changes from run to run. If you track it, use fixed questions, several runs and the date.
- A page quoted as the answer and a brand named as a choice are two results. Report them apart, each with its own next step.
- Compare the lead rate, not only the number of visits, and note when numbers are too small to compare.

## Judgement calls
| Situation | Do this |
|---|---|
| The goal metric is flat and clicks are up | Lead with the flat goal. Then ask whether the clicks are from people who could buy |
| Two tools disagree | Use the one named in "Where the facts come from", and give the gap in the notes |
| The client asks to leave out a bad number | Keep it. Offer a kinder sentence, not a missing one |
| Tracking broke for a week | Show the gap as a gap. Do not fill it with an estimate unless it is marked |
| A rise has no cause you can find | Say "cause not found", and name the pages. Luck is not a result to plan on |
| Leads fell and search held | Say so and look at the page, the form, the price and the season with the client |
| The reader wants every keyword | Send the export as a file. Keep the report as it is |
| Nothing happened this month | A half page. What held, what is under way, when the next change can show |

## Read the report before sending
Read page one as the client would, then ask.
1. Does the first sentence give the goal metric?
2. Is every large change explained, with evidence and how sure you are?
3. Are the falls in the summary?
4. Do numbers carry sources, dates and definitions?
5. Is each next step tied to a number, with an owner and a date?
6. Would a stranger to SEO understand it?

Hand it over when all six are a yes. A no that cannot be fixed today is told to the client in the report.

## Places a quick pass misses
- Brand clicks rising while non brand falls, which looks fine in the total.
- One viral article hiding a fall in money pages.
- A fall in average position caused by ranking for more searches.
- Leads that rose because a form was counted twice.
- A month with one weekend more.
- A competitor's name inside "non brand".
- Old promises. Read last month's next steps before writing.

## Output
Save as `seo/report-<client>-<period>.md`. The text is short bullets. The numbers are tables.
1. Summary.
2. KPI table. Metric, this period, last period, change, year on year.
3. Rises and falls by topic group, each with cause and certainty.
4. Results of earlier work.
5. Work done, as context, in a few lines.
6. The priorities from step 8.
7. Decisions needed from the client.
8. Notes. Exact dates, sources, definitions, attribution model, events, what was not available.

Use a line chart for a trend and bars for groups. One message in each chart title. No pie of twelve slices, no gauge, no two axes.

## Done means
- The first sentence is about the goal metric.
- Each number has a source and a window, and was read back against that source.
- Every group that moved more than about 20 percent has a cause or a date for one.
- Brand and non brand are apart.
- Falls are in the summary.
- Every next step has an owner and a date.
- Groups in `references/checks.md` that fit the job and were not checked are named.
- A person read it before it left.

## Rules that matter
- Rankings are an early sign, not the win.
- Cut metrics nobody can act on.
- Own the setbacks. What happened, why, what we are doing.
- Keep the same order each month, so readers find things.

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

## Illustration
Two ways to report the same month for a made up ice cream maker, Three Cows. All numbers are illustrative.

- **Misleading.** "Organic traffic grew 40 percent from May to June." True, and mostly the weather.
- **Useful.** "Organic traffic grew 40 percent from May to June, as it does each year. Against last June it grew 6 percent. Recipe pages brought all of that. Shop finder visits, which is the goal, were flat."

The second version is shorter on glory, and it tells the reader where to work next.

## Practical notes
- Freeze the export files with the report. Numbers in Search Console and analytics can shift slightly later.
- Build the report around a template, and write the summary last.
- Send the summary in the message itself. The file may never be opened.
- If the news is bad, call before you send.
- Analytics modelling and consent settings change totals. Note the setting beside the number.

## Hand over to
`traffic-drop-diagnosis` for a fall with no cause. `content-refresh` with pages that slid. `seo-strategy` when three reports in a row miss the plan. `link-building` and `local-seo` for their trackers.

## Limits
Say which sources were missing, which causes are only likely, and which definitions changed.
