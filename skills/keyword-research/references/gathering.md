# Gathering recipes

Work through these with the seed in place of SEED. Record every phrase with its source. Stop a source when ten in a row are repeats or off the subject.

## 1. Search Console
1. Performance, Search results, last 16 months, the right country, web search.
2. Export queries. Then add a filter for each folder and export again, because the screen shows 1,000 rows at most.
3. Sort into four lists.

| List | Filter | Use |
|---|---|---|
| Nearly there | Position 4 to 20, impressions above the site's middle value | Improve the page that ranks |
| Seen, not clicked | Position under 4, click rate well under its neighbours | Title, or an answer shown in the results |
| Wrong page | The landing page is about something else | New page, or a section |
| Questions | Query contains how, what, why, can, does, which, best, vs | Articles and FAQ |

4. For the question list use a custom regex filter on the query.

```
^(who|what|when|where|why|how|which|can|does|is|are|should)\b
```

## 2. Autocomplete
Type each form and record what appears.

| Group | Forms |
|---|---|
| Plain | SEED, SEED a to SEED z, a SEED to z SEED for short seeds |
| Questions | how to SEED, what is SEED, why does SEED, can SEED, is SEED worth it, which SEED |
| Buying | best SEED, SEED price, SEED cost, cheap SEED, SEED near me, SEED for sale, SEED deals |
| Choosing | SEED vs, SEED or, SEED alternative, SEED review, SEED for (small, beginners, business) |
| Problems | SEED not working, SEED problems, SEED leaking, SEED error, SEED noise |
| After purchase | clean SEED, SEED parts, SEED manual, SEED warranty, return SEED, replace SEED |
| Attributes | SEED size, SEED weight, SEED colour, SEED material, SEED year |

## 3. People also ask
Open the first four questions. Each opened question loads more. Go on until they repeat. Group the questions by the answer they need, not by their first word. Note which site answers each one, since that page is worth reading later.

## 4. Related searches
Take the related searches at the foot of the page. Search each one and take its related searches too. Two levels is normally enough. The third level drifts.

## 5. Competitor pages
1. Pick three to five sites that rank for the seed and sell something similar. Leave out marketplaces and encyclopaedias.
2. Open `/robots.txt` for the sitemap address, then the sitemap.
3. List the page names that contain the subject. Turn each into the search it seems to serve.
4. Mark subjects three or more of them cover. You probably need those.
5. Mark subjects only one covers. Check whether it earns anything before you follow.

## 6. People talking
| Place | How | What to take |
|---|---|---|
| Reddit | Search inside the subject's own community, sort by top and by new | Exact phrases, fears, the reasons people regret a choice |
| Specialist forums | The sticky posts and most replied threads | Lasting questions |
| Video comments | Top comments on the most watched videos | What the video failed to explain |
| Marketplace reviews | Three star reviews | Attributes that decide a purchase |
| Sales and support | Ask for the last 30 questions | Signals with a count |

Read public pages only and follow each site's rules. Quotes shape wording. They are not proof of a fact.

## 7. Keyword tool
Paste the list you already have to get volume and difficulty. Then ask for matching and related terms, filtered to the country, and add only those that trace back to the seed. Note the tool, country and date in the file's first row or summary.
