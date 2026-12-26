# When traffic falls after a move

Work down the list. The first three explain most cases, and all three are quick to test.

| Order | Look for | Test | Fix |
|---|---|---|---|
| 1 | noindex, robots.txt block or password left on | Headers, source and robots.txt of one page per template | Remove, clear the cache, ask for recrawl |
| 2 | Old addresses with no redirect | Request the top 200 old URLs by clicks and links | Add rows to the map |
| 3 | Redirects to the home page or a wrong subject | Open 20 by hand | Repoint |
| 4 | Canonicals to staging or old domain | Crawl, canonical column | Template fix |
| 5 | Chains and loops | Map check, crawl | One hop |
| 6 | Text or headings cut | Compare with the saved crawl | Restore |
| 7 | Main text only after scripts | Raw HTML against rendered | Server render |
| 8 | Internal links lost, or through redirects | Links in for each A page, before and after | Rebuild the blocks |
| 9 | Titles rewritten | Saved crawl | Restore on pages that ranked |
| 10 | Structured data lost | Type count per template | Add back |
| 11 | Slow or failing server | Crawl stats | Hosting |
| 12 | Tracking lost, search fine | Search Console against analytics | Fix the tag |
| 13 | Two properties, one counted | Add old and new together | Report both |

## How to read the first weeks
| Pattern | Meaning |
|---|---|
| Old falling, new rising by about the same | Normal |
| Old falling, new flat | Redirects, noindex or canonicals |
| Old flat, new flat | Old site still served, or redirects blocked by robots.txt |
| One template down | That template |
| All down evenly after everything checks out | Give it up to about four weeks, then compare content |

## If the old site is already gone
1. Get addresses from Search Console (16 months), analytics, the backlink tool, the Internet Archive and old sitemaps.
2. Rebuild the map from clicks and links, most valuable first.
3. If the old domain lapsed, try to get it back before anything else.
4. Restore lost pages from the archive, where you own the text.

Even redirects added months late are worth adding, because links and old visitors still arrive.
