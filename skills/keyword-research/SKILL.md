---
name: keyword-research
description: Build a keyword map for a site or topic that groups searches by intent and assigns each group to one page, with no two pages competing. Use when asked for keyword research, a keyword list, search intent mapping, keyword grouping or clustering, which keywords a page should target, finding long tail or question keywords, checking keyword cannibalisation, or planning pages from Search Console queries. Starts from the brand's main subject, not from a tool export.
metadata:
  version: 1.2.0
---

# Keyword research

The output is a map of searches, not a flat list. Every keyword lands in exactly one group and every group becomes exactly one page.

**Source.** Built from the working method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)) on client sites.

## The one rule
Different intent means a different page. Same intent in different words means the same page.

## Before you start
1. The seed. One word or short phrase naming what the site is about. Every keyword must trace back to it. Keywords that do not go on a "later" list.
2. What the business sells and to whom.
3. Data you have. Search Console queries, a keyword tool, or none. With no tool, volume is "not counted", never guessed.

## The method
1. **Gather from six sources** and tag each row with its source.
   - Autocomplete. Type the seed, then seed plus each letter, then question words and modifiers (best, cheap, how to, what is, vs).
   - People also ask. Open every question until no new ones appear.
   - Related searches. Record them, then search each one, two or three levels deep.
   - Competitor sitemaps. List the slugs about the seed. Learn the territory, never copy the map.
   - Your own data. Search Console queries with impressions and few clicks are the best seeds you have. Add sales calls, support tickets and forum threads. A question with no volume but a real signal stays in, with the signal written next to it.
   - A keyword tool, only to add volume and difficulty to what you already found.
2. **Merge and remove duplicates.**
3. **Lay out the search journey.** Awareness, learning, evaluation, comparison, checking, buying, after purchase. Note where different kinds of buyer branch off (price driven, technical, safety minded) and cover each branch.
4. **Label intent** for each keyword from the results page itself, not a guess. Informational becomes an article or guide. Commercial becomes a comparison, review or buying guide. Transactional becomes a product, category or landing page. Navigational (someone else's brand) is not a content target.
5. **Group** with three tests. Two keywords share a page only if all three pass.
   - Same main intent.
   - Same question being answered (price and cost pass, price and size fail).
   - Three or more of the same URLs in the top five results for both.
6. **Read the results for each group.** Note the page type that ranks (article, tool, forum, vendor page) and the points every ranking page covers. Those points are the floor, not the plan.
7. **Check cannibalisation.** Two groups that answer the same question for the same intent, one query spread over three or more of your URLs in Search Console, or several of your pages for one `site:` search. Fix by merging and redirecting the weaker page, or refocusing one page on a different question.
8. **Prioritise.** Fit with what the business sells first, then difficulty, then volume. High volume that does not fit the business is low priority.

## Output format
One row per keyword. Keyword, volume (or `signal: ...` or "not counted"), difficulty, intent, question answered, journey stage, source, group id, page type, priority, notes. Sort by group, then by volume, so the top row of each group is the main keyword. The number of groups should roughly equal the number of pages you plan.

## Gate before handing on (all must be true)
- Every keyword has an intent, the question it answers, and a journey stage.
- Every keyword is in exactly one group.
- No two groups answer the same question with the same intent.
- Every stage of the journey is covered, including branches.
- Navigational keywords are set aside.

## Rules that matter
- Do not split pages by location by default. If the same pages rank for two cities, one page can serve both.
- Do not group by look alike wording. "heater guide" and "heater review" are different pages.
- Present the map as suggestions the person confirms. Missing volume stays "not counted".

## Script
`scripts/group_by_serp.py` runs the third grouping test for you. Give it the top results for each keyword (keyword, position, url, and volume if you have it) and it puts two keywords on one page when three or more of their top five results are the same. It needs Python 3 and nothing else. It does not fetch results. Paste them from a rank tool or collect them by hand.

```
python scripts/group_by_serp.py serps.csv --top 5 --overlap 3
```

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

## Related skills
`topical-map` (turn groups into a site plan), `competitor-analysis` (who ranks and where the gaps are), `content-brief`, `topic-research`.

## Limits
Say which sources you could read, whether volume came from a tool, and whether intent was checked on live results.
