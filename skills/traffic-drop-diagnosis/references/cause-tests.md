# Tests for each cause

Run the tests for your top two suspects. A cause is confirmed when the date, the pages and a direct test agree.

## 1. Tracking
1. Open three live pages and confirm the analytics tag fires once.
2. Compare with consent refused. Does all data vanish?
3. Look at the channel table. Did "direct" or "unassigned" rise as organic fell?
4. Compare server or order numbers for the same days.

Confirmed when Search Console is flat and one of these explains the gap.

## 2. Technical block
1. Fetch robots.txt now, and an old copy from the Internet Archive or the repository.
2. Check status, headers, robots tag and canonical on five losers and five pages that held.
3. Use URL Inspection on each. Note the last crawl date and what it saw.
4. Read page indexing for a reason that rose on the date.
5. Read crawl stats for host errors.

Confirmed when losers share a setting that holders do not.

## 3. Release or redesign
1. List the losers by template.
2. Compare old and new versions. Title, H1, words of main text, headings, links in, links out, structured data.
3. Compare raw with rendered HTML in the new version.
4. Check internal links to the losers. Did the menu or related links change?

Confirmed when only pages on the changed template fell, from the release day.

## 4. Move or URL change
1. Take the top 50 old URLs by clicks. Request each one.
2. Each should reach its match in one 301 and get 200 there.
3. Look for old URLs sent to the home page.
4. Check that new URLs are indexable and name themselves as canonical.

Go on with `site-migration`.

## 5. Search update
1. Read the engine's status page for updates that overlap the first day.
2. Wait until the rollout ends, then compare a full week before the start with a full week after the end.
3. Sort losers by type. Advice pages, reviews, thin pages, programmatic pages.
4. For ten lost queries look at who gained. Note what kind of site and page.
5. Read five losers and five gainers side by side.

Likely when one kind of page fell across the site and a different kind of result rose. Confirmed is rare here, so say "likely".

## 6. Manual action or security
1. Open both reports in Search Console. Quote the text.
2. Search the site for words that do not belong, and look for unknown URLs in the indexing report.
3. For a hack, bring in whoever runs the server before cleaning, so traces are kept.

Confirmed only by the report.

## 7. A rival
1. For the lost queries list who is above you now.
2. See whether one or two new names explain most rows.
3. Compare their page with yours.

Confirmed when few queries fell and the same pages replaced you.

## 8. Results layout
1. Position and impressions held, clicks fell.
2. Look at the live results on a phone in the right country.
3. Note what now sits above the first plain result.
4. Check whether question searches lost more than buying searches.

Likely when losses cluster in one kind of query and nothing on the site changed.

## 9. Lost links
1. In a backlink tool list links lost in the 90 days before the fall, to the losing pages.
2. Open the ten strongest. Is the page gone, was the link removed, or does your URL return 404?
3. Check for pages with links that were deleted or redirected to the home page.

Likely when the losing pages are the ones that lost strong links and the slide follows.

## 10. Your own pages competing
1. For each lost query list all your URLs with impressions by week.
2. Look for swaps.
3. Check for a new page on the same subject published just before.

Confirmed when impressions moved from one of your URLs to another.

## 11. Demand
1. Position held, impressions fell.
2. Same weeks last year.
3. A public trends tool for the main subject.
4. Other sites or paid search volumes for the same words, if available.

Confirmed when demand fell everywhere, not only for you.

## 12. Server
1. Crawl stats. Response time, failed requests, host status.
2. Uptime record and server log for 5xx and 429.
3. Firewall log for blocked search bots.

Confirmed when errors to bots rise before pages drop.
