---
name: topic-research
description: Find, screen, score and shortlist topics worth writing about (articles, posts, videos) for a brand, with a plain reason on every keep and every drop. Use when asked to find hot or trending topics, build a topic list or content ideas, pick the next article, decide what to post about now, score or rank topic ideas, or expand a main topic into the real problems people have. Rules and numbers first, no AI in the pull, every pick traceable. Pairs with topic-sources (where to look).
metadata:
  version: 2.0.0
---

# Topic research

Turn a pile of raw candidates (keywords, threads, news items, competitor posts) into a short ranked list where every item has a reason to exist now and a reason it was kept. Nothing is posted or written here. The output is suggestions the owner confirms.

**Source.** Built from the field method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)), refined on real client work.

## Ground rules
- **Never present an invented topic as found.** With no sources read, offer main topics as "suggested, not approved" and name the sources to read first.
- **Never fake a signal.** An unknown number is "not counted", and never scored as zero.
- **One plain reason** on every keep and every drop. Keep the dropped list too.
- **Never bring back** a topic the owner dismissed, finalised or published. With no record of past posts, say the list is unchecked.
- **Suggestions only.** Nothing is accepted until the person confirms it.
- **No people's data.** Store title, link, date and counts. No usernames or profiles.
- **Bad news needs care.** An outage, death, layoff or disaster is not a hook for selling. Offer help or leave it out.

## Where the facts come from
The item itself, opened and read, not only its title. Its date and counts from the platform. The competitor's own channel for their usual views. Search Console for what the site already covers. A tool or a named source for volume. If a story appears in ten places that all copy one report, that is one source.

## Start with the case
| Output | Use | Weighs most |
|---|---|---|
| Social post | Fast formula | Fresh, discussed |
| Short video | Fast formula | Proven or hot, easy to show |
| Article or guide | Nine signals in `references/scoring.md` | Lead value, trending angle, gaps |
| Newsletter | Fast formula, then pick by theme | One reader, one theme |
| "Next article to write" | Nine signals, one winner and two spares | Fit and proof in hand |
| No sources yet | `topic-sources` first | none |

| Business | Good reasons look like |
|---|---|
| Local service | Seasonal faults, prices, local rules |
| Shop | New models, comparisons, care and repair |
| Software | Errors, integrations, changes at big platforms |
| Professional service | A rule changed, a deadline, a common mistake |
| Publisher | Real news and strong opinion with facts |

## Before you start (restate in five lines)
1. Brand and what it sells, in one line.
2. Main topics (approved keywords). If none are approved, propose 5 to 10 as editable rows and mark them "suggested, not approved".
3. The reader per topic, if known.
4. Goal of the content (leads, trust, awareness). A topic with no path to the goal is rejected.
5. Output type, which is an article, a social post or a video.

## Questions worth asking
1. Which main topics are approved? Default. The proposed list, marked as suggested.
2. Who must this reach? Default. The buyer described on the site.
3. What have you already published or ruled out? Default. The sitemap, and the list is marked unchecked for social posts.

## Data and what it adds
| Source | What it adds | If missing, write |
|---|---|---|
| Items from `topic-sources` | The candidates | Go there first |
| Views of a rival's last 10 to 30 items | "Proven" | skipped: no view counts, proven not used |
| Search Console and sitemap | What is covered | skipped: coverage unchecked |
| Keyword tool | Volume | volume not counted |
| Log of past posts and rejections | No repeats | skipped: list unchecked against past posts |

## Checks along the way
`references/checks.md` holds the lines to tick in twelve groups, each with the fault and the fix, and a table of which groups fit which job. It also shows how to open up a main topic, how to turn a complaint into a topic, how to trace a story to its first source, how to find an angle when all have been used, when to join or split topics, how to handle bad news, and how to keep a log that teaches you something.

## The method

### Step 1. Gather
Take candidates from at least three kinds of source. Keep title, link, date, counts, source. Expand each main topic into the core problems people have with it, the complaints they report, and what is moving now. Ideally 50 to 200 raw items for a list of ten to forty.

### Step 2. Drop noise
A maintenance notice ("scheduled maintenance", "maintenance window") is dropped before anything else and reported under that reason. Then adverts, job posts, coupons, giveaways and exact copies.

### Step 3. Tie to a main topic
A candidate is kept only if at least half of a main topic's distinctive words match its text. Distinctive means stemmed words minus general ones such as "tool", "best" or "guide". A word from the same family counts as a weaker match (0.6). No match means a drop with the reason "no main topic".

Then read it. Word matching keeps "server at a restaurant" for a hosting brand and loses "site down again" for a monitoring brand. Correct both by meaning and note that you did.

### Step 4. Screen
First reason that applies wins. Left out by the owner, wrong audience, navigational or brand query, junk, already covered, outside the niche, no path to the goal, too broad. Tests for each are in `references/screening.md`.

| Doubt | Test | Result |
|---|---|---|
| Buyer or home user | Would the person searching have a budget for this? | Drop for a business seller if not |
| Covered already | Does one of our pages answer this exact question? | Drop, or mark "update that page" |
| Too broad | Could it be a book? | Split into narrower ones |
| Path to the goal | Name the page it would lead to | Drop if you cannot |

### Step 5. Give it a reason to exist now
First true wins.
- **Proven.** A competitor item whose views are above 1.5 times that competitor's median. Needs at least 3 items with views.
- **Hot.** Not a competitor item, at most 48 hours old, and in 2 or more sources for the same main topic, or heavily discussed (pull 0.3 or more).
- **Problem.** A real question people ask, or a forum item whose title has a problem word (why, how, error, slow, fix, vs, alternative).

None of the three means "no reason to post now". An old outage notice can only ever be hot, never a problem.

### Step 6. Score
Posts and videos use the fast formula.

`score = 0.35 x freshness + 0.30 x strength + 0.35 x min(1, topic share)`

| Part | How it is made |
|---|---|
| Freshness | `max(0, 1 - age_hours / 168)`. Undated items use 72 hours and can never be hot |
| Strength, proven | `min(1, views / (3 x usual))` |
| Strength, hot | `max(pull, min(1, sources / 4))` |
| Strength, problem | `max(0.3, pull)` |
| Pull | `min(1, (points + 2 x comments) / 200)` |
| Topic share | How much of the main topic the text covers |

Let the script do the sums.

```
python scripts/score_topics.py candidates.csv
```

Articles use the nine signals in `references/scoring.md`. A signal with no data is dropped and the other weights are re-scaled.

| Score | Read as |
|---|---|
| 80 and over | Strong. First to show |
| 60 to 79 | Good |
| 40 to 59 | Only if the list is short or the fit is special |
| Under 40 | Leave out, unless it is a problem buyers often raise |

### Step 7. Read the top of the list yourself
Open each of the first ten. Is the title true to the content? Is the date real or a repost? Is the fact confirmed by a first source? Can the brand say something the thread does not? Drop what fails and write why.

### Step 8. Find the angle
For each keep write one line. "For <reader>, we would show <what> that <others> do not, because we have <proof>." If the line cannot be finished, mark the topic "no angle yet". Offer two angles where both are good, and let the person choose.

### Step 9. Spread them out
At most 3 per main topic, then cap the list (about 40 for posts, 15 for articles). For articles add the best topic of each reader group so no group is empty. Merge near copies. Topics under one parent that share at least half their key words become one, and the best scorer wins.

### Step 10. Explain and hand over
Each kept topic has title, link, main topic, theme, reader, reason, proof line, score, angle and how long it stays useful. Proof text reads as if a person wrote it, such as "Acme, 12,000 views, 3.2x their usual 3,700".

| Shelf life | Kind | Do it |
|---|---|---|
| Hours | Hot | Today or not at all |
| Weeks | Proven | This week or next |
| Years | Problem | When it fits the plan |

## Judgement calls
| Situation | Do this |
|---|---|
| The score is high and you would not read it | Trust the reading. Move it down and write why |
| The owner loves a topic that fails a test | Say which test and what would fix it. Then it is their call, marked "owner's choice" |
| Nothing is hot today | Say so, and offer the best problem. Do not stretch a weak story |
| A rival published the same yesterday | Go on only with proof they do not have |
| Strong topic, no proof in hand | Park it, and name the proof and who could get it |
| Two readers would want different pieces | Two rows, or choose the reader closer to a purchase |
| Only titles could be read | Rank them apart as "unread". None of them goes first |
| The list comes out under five | Give the five or fewer. Widen the sources, not the rules |

## Places a quick pass misses
- Replies hold a better topic than the post.
- A small thread where the same complaint is made by five people.
- Old questions with a new answer because a product or law changed.
- Questions your own support answers every week.
- A rival's flop. A subject that failed for them tells you something.
- Different words for one topic, scored as two.
- A high view count that comes from a giveaway or an advert.
- Time zones. "Two days old" may be three.

## Output
The list is a table, saved as `seo/topics-<date>.csv`. The notes around it are short bullets.

| Rank | Topic | Angle | Main topic | Reader or theme | Reason | Proof | Score | Shelf life | Effort | Source | Confirm |
|---|---|---|---|---|---|---|---|---|---|---|---|

Under it. Counts (read, kept, dropped by reason), the dropped list with one reason each, sources that could not be read, and the Limits line. Grouping by theme or reader is a view, not a different list.

## Done means
- Every kept item was opened, dated and tied to a main topic.
- Every kept item has a reason, a proof line and an angle or "no angle yet".
- Every dropped item has one reason.
- Unknown numbers say "not counted".
- The list was compared with published pages, or marked unchecked.
- Every group in `references/checks.md` that fits the job is ticked, or named as not checked with a reason.
- The person confirmed, parked or refused each row.

## Rules that matter
- Too broad (breadth 0.7 or more) is rejected as "too broad for one piece".
- Weights are first values that wait for the owner's judgement. Say so once, and offer to tune them after real results.
- A list of five strong topics beats forty that fill a table.

## Script
`scripts/score_topics.py` needs Python 3 and nothing else. It applies steps 2, 5, 6 and the limit per topic, and prints a reason for every drop. An empty cell stays unknown. Try it on `examples/candidates.csv`.

## Example
Three candidates for a brand that sells website monitoring, scored with the fast formula. Illustrative data.

| Rank | Topic | Main topic | Reason | Proof | Score | Working |
|---|---|---|---|---|---|---|
| 1 | Why a large CDN outage took down sites that had a backup | uptime monitoring | Hot | 12 h old, in 3 sources, discussion 0.40 | 83 | 0.35 x 0.93 + 0.30 x 0.75 + 0.35 x 0.80 |
| 2 | How one team cut false alerts by half | alerting | Proven | Competitor video, 12,000 views, 3.2x their usual 3,700 | 71 | 0.35 x 0.57 + 0.30 x 1.00 + 0.35 x 0.60 |
| 3 | Why does my uptime check pass while users see errors | synthetic monitoring | Problem | Forum question, 9 answers, 24 points, 5 days old | 45 | 0.35 x 0.29 + 0.30 x 0.30 + 0.35 x 0.75 |

How the first score is built. Freshness is 1 minus 12 divided by 168, which is 0.93. Strength for a hot item is the larger of its pull (0.40) and sources divided by 4 (0.75). Topic share is 0.80. The weighted sum is 0.83, shown as 83.

Counts. Read 64, kept 3, dropped 61. No main topic 38, no reason to post now 14, already covered 6, maintenance notice 3.
Could not read. One forum that needs a login.

Limits. Matching is word based. View counts were available for video only. No log of past posts was supplied, so the list is unchecked against what was already published.

## Illustration
One event, three brands. Imagine a big chat app has a long outage today. It is an illustration and not news.

| Brand | Verdict | Reason |
|---|---|---|
| A monitoring tool | Hot | Its readers look after services. Angle, how a team notices before its users do |
| A shop that takes orders by chat | Hot, for its own customers | Angle, other ways to order today. A service message, not an article |
| A bakery | Drop | No main topic. Joining in would be noise |

The heat is the same for all three. Fit decides.

## Practical notes
- Points and comments mean different things on each platform. Compare inside one platform before you compare across.
- Medians beat averages for "usual views", since one hit bends an average.
- Titles written to provoke score high on discussion and low on use.
- Keep a log of what was posted and how it did. After about twenty results you can tune the weights with facts.

## Hand over to
`topic-sources` before, when sources are thin or failing. `content-brief` with one confirmed row. `keyword-research` when a topic has search demand to map. `topical-map` for its place on the site. `content-refresh` when the page exists already.

## Limits
End every answer with a "Limits" line, even when none bit. Matching is word based and then corrected by reading. "Proven" needs view counts, which only some platforms give. Past posted or rejected topics are not tracked unless the brand has a log. Say which of these applied.
