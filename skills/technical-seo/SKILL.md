---
name: technical-seo
description: Diagnose and fix crawl and index problems so search engines can find, read and keep the right pages. Use when pages are not indexed, Search Console shows "crawled, currently not indexed", "discovered, not indexed", soft 404 or duplicate without canonical, when checking robots.txt, noindex, canonical tags, XML sitemaps, redirects, status codes, faceted navigation, URL parameters, pagination, JavaScript rendering, HTTPS and host settings, crawl budget, log files or IndexNow. A full site move has its own skill, site-migration.
metadata:
  version: 2.0.0
---

# Technical SEO

Make sure every page that should rank can be crawled, rendered and kept in the index, and every page that should not is kept out cleanly. Start from what Google actually did (the Search Console indexing report), not from theory.

**Source.** Built from the field method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)), refined on real client work.

## Ground rules
- **Diagnose first, change nothing.** Hand over exact changes. The person or their developer applies them.
- **Ask first before** any rule that blocks a folder, any noindex on a template, any change of URL pattern, host or HTTPS setup, and any removal request. One wrong line here can take a site out of search.
- **Test on one URL, then the template.** Never roll out an index rule sitewide without checking three live URLs first.
- **Keep the old state.** Save the current robots.txt, sitemap index and redirect rules with the date before anyone edits them.
- **Never** claim a cause from the report name alone. Show the URL, the setting found and the rendered evidence.

## Where the facts come from
In this order. URL Inspection live test, raw response with headers, rendered HTML, server logs, crawl export, then tool warnings. When the live test and the stored report disagree, the page changed after the last crawl. Give both dates and judge by the live test.

## Start with the case
| What the person says | Start at | First question to settle |
|---|---|---|
| "Pages are not indexed" | Step 2 | Which reason does Search Console give, and for which template |
| "It vanished overnight" | Step 1, then headers | Was there a release, a host move or a plugin update that day |
| "Too many URLs indexed" | Step 5 | Which parameter or archive makes them |
| "New site, nothing shows" | Steps 1 and 4 | Is a staging block still on, are there any links to the site |
| "The app is built in JavaScript" | Step 3 | Is the main text in the raw HTML |
| "Google picked another URL" | Step 5 | Which signals point at the other URL |
| "We changed domain or platform" | `site-migration` | That skill owns it |

**What changes by site type.** Read the site type from what it sells and how its URLs are made, then run the groups of `references/checks.md` in this order.

| Site type | Look here first | Typical fault |
|---|---|---|
| Small service or local | Access, host versions, noindex | A staging or "discourage search engines" switch left on |
| Shop | Filters, product addresses, sitemaps | One product on several addresses, filters open to crawling |
| Publisher | Copies, deep archives, pagination | Old posts reachable only through an endless archive |
| Software and docs | Rendering, app host, docs versions | An empty shell in the raw HTML, old docs outranking new ones |
| Listings, jobs, property | Expired items, empty searches | "0 results" and "no longer available" pages that return 200 |
| Several languages | Country redirects, canonicals, hreflang | Every language canonical to the English page |

**What changes by platform.** WordPress has a sitewide switch that asks search engines to stay away, and archives for tags, authors and dates. Shopify writes canonicals and the sitemap itself, so most work is in links, filters and theme code. A custom or headless build needs the rendering step before any other. The settings and code for each are in `references/fixes.md`.

## Questions worth asking
1. Can I see the page indexing report, or an export of it? Default. Work from live tests of up to ten URLs and say the size of the problem is unknown.
2. Which pages should be in search? Default. Money pages, articles and hubs yes. Filters, internal search, cart and account no.
3. What changed in the last 60 days? Default. State that no release history was available.

## Data and what each source adds
| Source | What it adds | If missing, write |
|---|---|---|
| Page indexing report | Google's own reason and count | skipped: no access, reasons are inferred |
| Crawl stats report | Response time, host errors, what is fetched | skipped: no access |
| Rendered HTML | Tags and text added by scripts | skipped: raw HTML only |
| Crawl export | Every URL and its signals | skipped: N URLs tested by hand |
| Server logs, ideally 30 days | True bot visits | skipped: no logs |

## How to use the check list
`references/checks.md` holds the full list, 109 lines in eleven groups, each with what to look for, the fault and the fix. The steps below say in which order to think. The list makes sure nothing is skipped.

1. Pick the groups for the site type and say which you left out.
2. Work one URL per template first. Fetch it once raw and once rendered, then tick every line that this pair can answer. That is quicker than one line at a time across the site.
3. Read the response yourself. The script and any crawler only point at a suspect URL. Open it before you write the finding.
4. When a line fails, ask three things. Is it one URL or the template, since when, and which setting makes it.
5. Group failed lines that share one cause into one finding. A broken site address setting can fail C1, D5, E9 and B9 together, and it is one fix.

## The method

### Step 1. Can bots get in
1. Fetch `/robots.txt`. It should return 200 with plain text. A 404 means nothing is blocked. A 5xx or a 429 is urgent, because Google stops crawling the site for the first 12 hours and then works from its last good copy for up to 30 days.
2. Read each group. A bot follows only the most specific group that names it, so rules under `User-agent: *` do not apply to a bot with its own group.
3. For each `Disallow`, name three live URLs it blocks. Keep it only if all three are waste.
4. Test the home page, one URL per template, one CSS file and one script file against the rules.
5. Request a page as a browser and as a crawler. A 403 or a challenge page for the crawler points to the firewall. Real Googlebot is confirmed by reverse DNS, not by its name.
6. Read the response headers for `X-Robots-Tag`.

### Step 2. Read the index report
1. Filter to submitted pages first. Those are the ones the owner asked for.
2. Write down indexed, not indexed, and each reason with its count and trend.
3. Take ten example URLs per large reason, spread over templates.
4. Match each reason to its test and fix in `references/index-report.md`. That file covers every common status.
5. Mark reasons that are correct as they are. Redirects, canonicalised copies and noindex pages in this report are normal, not errors.

### Step 3. Compare raw with rendered
For one URL of each template, compare four things in the raw HTML and the rendered HTML.

| Compare | Fault | Fix |
|---|---|---|
| Main text | Appears only after scripts | Server render or prerender the template |
| Links to children | Added on click or scroll | Output `<a href>` in the HTML |
| Canonical and robots tags | Differ between raw and rendered | One value, set on the server. A raw noindex may stop rendering, so scripts cannot reliably remove it |
| Title and H1 | Same shell title on all URLs | Set per route on the server |

Bots do not click, scroll or accept cookies. Anything that needs one of those is invisible until proven otherwise.

### Step 4. Clean the sitemaps
- Listed in robots.txt and submitted in Search Console.
- Only 200, canonical, indexable URLs. Up to 50,000 URLs and 50 MB uncompressed in each file.
- One file per template (products, categories, articles), so the report shows the index rate per template.
- `lastmod` is the date of a real change. Spend no time on `priority` and `changefreq`.
- Compare submitted with indexed for each file. Ideally over about 90 percent for money templates. A low rate in one file tells you which template has the problem. Treat this as a signal, not a law.

### Step 5. Put every URL in one bucket
Each crawled URL gets exactly one. Indexable with a self canonical, noindex, canonical to another URL, redirect, blocked, or gone. Then hunt for mixed signals.

| Conflict | Why it fails | Fix |
|---|---|---|
| Disallow and noindex together | The noindex is never read | Allow the crawl, keep the noindex |
| noindex with a canonical to another URL | Two different wishes | Pick one goal per URL |
| In the sitemap and noindex | Asks for and refuses indexing | Remove it from the sitemap |
| In the sitemap and canonicalised away | Points to the copy | List only the canonical |
| Canonical points to a redirect or a 404 | No valid target | Point it to a live 200 page |
| Canonical says A, internal links say B | Google may trust the links | Link to the canonical version |
| hreflang points at a non canonical URL | The pair is dropped | Use canonical URLs in hreflang |

### Step 6. Decide each parameter and filter
List every parameter with the number of URLs it makes, then use the table. Put one control on an address, either a robots.txt block or a noindex that bots can crawl, never both. A blocked page is never read, so its noindex and its canonical do nothing.

| Parameter | People search for it | Decision |
|---|---|---|
| Brand, type, material | Yes, and there are enough items | A clean indexable URL with its own title and text |
| Colour, size | Sometimes | Indexable only for combinations with proven searches |
| Two or more filters together | Rarely | Do not link to them in the HTML, canonical or noindex |
| Sort order, view, items per page | No | Canonical to the clean list, keep links out of the HTML |
| Any filter set nobody needs in search, on a site where crawling is a real load | No | Disallow the pattern in robots.txt. Google names this first for filters, and calls canonical and nofollow weaker over time |
| Session id, tracking | No | Stop creating them on internal links, canonical to the clean URL |
| Internal search results | No | noindex, and block later if crawling them is a real load |

Canonical is a hint that Google can ignore. noindex is obeyed once read. A block saves crawling and leaves the bare URL able to appear. Choose by which of those three you need.

### Step 7. Fix status codes and redirects
- Permanent moves use 301 or 308 in one hop. Collapse chains by pointing the first URL at the last.
- Temporary moves use 302 or 307. One older than about six months is probably permanent.
- Request a made up URL. It must return 404. A 200 or a jump to the home page creates soft 404s.
- Test five discontinued products, five deleted posts and the empty state of a category.
- Repeated 5xx and 429 responses can slow crawling down. Find the hour and the cause before anything else.
- For planned downtime serve 503. Google's guide allows one to two days at most. Keep robots.txt answering as normal, never with a 503.

### Step 8. Check the host
Request the four versions (http and https, with and without www) of the home page and of one deep page. One answers 200. The other three reach it in one 301. Then test upper case letters, a missing or extra trailing slash, and `/index.html`. Each version either redirects or canonicalises to one form.

### Step 9. Read logs when size makes it worthwhile
Google's own guide to crawl budget is for sites with 10,000 or more pages that change daily, a million or more pages that change about weekly, or a large share of URLs marked "discovered, currently not indexed". A site with a few hundred pages does not have this problem.

From 30 days of verified bot hits count the share spent on 200 canonical pages, on parameters, on redirects and on errors, and the days since each money page was last fetched. Fix the largest waste first. Remove the links that lead to it before you block it.

### Step 10. Bots, pings and recrawl
- Report which AI crawlers robots.txt and the firewall allow. Search bots and training bots have different names, so the owner can allow one and refuse the other.
- Set up IndexNow on publish, update and delete for Bing and the other engines that use it. Do not count on it for Google.
- After a fix, request indexing for a few key URLs by hand (there is a daily limit), resubmit the sitemap, and press validate in the report. Then wait. A recrawl can take days or weeks.

## Places a quick pass misses
- `X-Robots-Tag` on PDF files or on a whole folder.
- The noindex left on by a staging copy, a coming soon plugin or a cached template.
- A second canonical added by a plugin or tag manager.
- robots.txt on subdomains and on the file host for images and scripts. Each host has its own.
- Pages that return 200 with an error message in the text.
- Geo or language redirects that send every bot to the version of the country it crawls from, so the others are never seen.
- A CDN that serves an old robots.txt or an old noindex after the fix.
- Links that exist only in the mobile menu, or only in the desktop one.
- A canonical or noindex that sits in the body, because a stray tag closed the head early.
- `Link:` headers, which can carry a canonical or hreflang that nobody sees in the HTML.
- Rules in three places at once (CMS plugin, server file, CDN). Ask for all three before you call a redirect missing.
- A page cache that stored a 404, a noindex or a cookie wall and hands it to everyone. Test with a random parameter added, then without.
- Feeds, `/wp-json/`, print and AMP addresses that nobody lists.
- A service worker in your own browser that shows an old copy. Test in a private window or with curl.
- The hosting company's preview address, open and complete.
- Scheduled jobs that take the site down at the same hour every night, when nobody is looking.

## Decisions
| Goal | Do this |
|---|---|
| Keep a page out of the index | Let it be crawled and serve noindex |
| Stop crawling of pure waste | Disallow in robots.txt (it may still show as a bare URL) |
| One page copies another | Canonical to the main version |
| Moved for good | 301 or 308, one hop |
| Moved for now | 302 or 307 |
| Gone, may return | 404 |
| Gone for good | 410 |
| Product out of stock for now | Keep it live, 200, mark it out of stock |
| Product discontinued | 301 to the closest page if it has links or traffic, else 404 or 410 |
| Paginated list | Each page self canonical and indexable, plain links to items, page one in the sitemap |
| Content appears only after scripts | Server render or prerender if the page must rank |

## How to fix
Order by reach and safety.
1. **One setting.** Site visibility switch, robots.txt line, sitemap source, host redirect.
2. **One template.** Canonical, robots tag, title, pagination links.
3. **A list of URLs.** Redirect chains, dead pages with links, soft 404s.
4. **Structure.** Filter rules, rendering, internal search.
5. **Needs approval.** Anything under "ask first" above.

Copy and paste rules for Apache, nginx, WordPress and Shopify, with a test for each, are in `references/fixes.md`.

**Finding the source of a bad tag or header.** Go from the outside in and stop at the first place that changes the result.
1. Request the page through the CDN, then straight from the origin server. If only the first is wrong, the CDN or its cache is the source.
2. Compare a cached page with the same page plus a random parameter. If only the first is wrong, purge the cache.
3. Compare raw HTML with rendered HTML. If only the second is wrong, a script or the tag manager adds it.
4. Compare two pages of the same template. If only one is wrong, it is the page's own setting.
5. If all are wrong, turn off SEO plugins one at a time on staging, then look at the theme's head file.

**Rolling out an index rule safely.**
1. Write the rule and the list of URLs it should touch, with the count.
2. Apply it on staging. Test three URLs it should catch and three it should not.
3. Release at a quiet hour with someone who can undo it.
4. Test the same six URLs live, after purging the cache.
5. Recrawl the template. The count touched should match the count planned. If it is higher, undo first and look for the reason after.

**When the fix cannot be made at the source.** Some platforms do not let you change robots.txt, headers or canonicals. In order of preference, change what the page links to, then use the sitemap to show the right URLs, then a rule in the CDN. Injecting tags with a tag manager is the last choice, because it works only after rendering and is easy to forget. Write it down as a stopgap.

## Severity
| Level | Test |
|---|---|
| Blocker | A page that should rank cannot be indexed, or the wrong URL is indexed in its place |
| Major | A template sends mixed signals, chains, soft 404s, main text only after scripts |
| Minor | Waste or untidiness on pages nobody needs in search |

This skill reports severity and counts, not a score. The state of the whole site belongs to `site-audit`.

## Output
Save as `seo/technical-<domain>-<date>.md`. The report is written in short bullets. The URL level data is a table.
1. Verdict in three sentences. What Google does today, the main cause, the first fix.
2. Findings, each with the URL or pattern, what was found, why it matters, the fix, how to test it, and severity.
3. The action table below, best first.
4. URLs to recrawl.
5. The date to recheck the indexing report, two to four weeks out.
6. Lines not checked, with the reason for each, then limits.

Every finding has the same shape, so a developer can act without a call.

```
Title      what is wrong in plain words, with the check id
Severity   blocker, major or minor
Where      one example URL, the pattern, and N of M tested
Found      the exact line, header or status, copied, with date and time
So what    one sentence on what the search engine or the visitor gets
Cause      the setting or template, or "not found yet, suspected ..."
Fix        the exact change, who can make it, minutes, hours or days
Test       the command or page to load, and the result to expect
Undo       how to go back
```

**For the owner, not the developer,** add a half page on top. What is broken in one sentence without jargon, what it costs them today, the three jobs in order, what you need from them. Keep status codes and tag names out of that half page.

**Style.** Say each thing once, in the finding where it belongs. Quote, do not paraphrase. Say what works too, in one line, so nobody "fixes" it.

| URL or pattern | Count | Found | Why it matters | Fix | Severity | Effort | Test after the fix |
|---|---|---|---|---|---|---|---|

## Done means
- Every large reason in the index report has a cause proven on real URLs, or is marked as correct behaviour.
- The groups chosen for this site type were worked through, and lines not checked are named.
- Every template was compared raw against rendered.
- Every fail has a copied line or header, a time and a sample size.
- No URL carries two conflicting signals after the fix.
- A made up URL returns 404 and the four host versions end at one.
- Each fix was tested on the live site after the cache was cleared, and the test result is in the report.

## Rules that matter
- Do not sell crawl budget work to a fifty page site.
- Keep each HTML file and each script or style file under 2 MB before compression, with the main content and key tags early in the file. Googlebot reads the first 2 MB for Search and drops the rest. For a PDF the limit is 64 MB. Checked 26 December 2026.
- Links must be plain `<a href>` elements.
- For "Crawled, currently not indexed" look at the page's worth and at duplicates before you look for a technical switch.

## Script
`scripts/check_page.py` checks one URL from the raw HTML. It follows the redirects one hop at a time, reads robots.txt, the `X-Robots-Tag` header, the meta robots tag, the canonical, the title, the H1 count and hreflang, and flags signals that disagree. It needs Python 3 and nothing else. With `--html` it reads a saved file and does not touch the network, which lets you check a rendered copy saved from the browser.

```
python scripts/check_page.py https://example.com/page/
python scripts/check_page.py https://example.com/page/ --html rendered.html
```

## Example
A filter URL on a shop, saved as `examples/filter-page.html`. This is the script output, unedited.

| Check | Found |
|---|---|
| Meta robots | noindex, follow |
| Canonical | https://shop.example/running-shoes/ |
| Title | Running shoes in blue, size 9 (29 characters) |
| H1 count | 2 |

| Severity | Finding |
|---|---|
| Blocker | canonical points to another URL and the page is also noindex. Pick one goal for the URL |
| Minor | 2 H1 headings in the raw HTML. One is the norm |

The finding as it goes into the report.

| URL or pattern | Found | Why it matters | Fix | Severity |
|---|---|---|---|---|
| `/running-shoes/?color=` and `&size=` | noindex together with a canonical to the category | The two tags ask for different things. The canonical asks for the page to be folded into the category, and the noindex removes it from search | Nobody searches for blue in size 9 as a page, so keep the noindex, make the canonical point to the URL itself and leave the filter out of the sitemap | Blocker |

## Illustration
Filters grow faster than products. Take a made up shoe store with 300 boots. Ten brands, six price bands, five ratings and twelve sizes already allow 3,600 combinations, before anyone sorts the list. The decision in step 6 keeps that in hand. "Waterproof hiking boots" is something people type, so it earns a clean page with its own text. "Waterproof hiking boots, size 9, under 80, sorted by rating" is a useful view for one visitor and should never be a link a crawler can follow.

## Practical notes
- The URL Inspection API allows 2,000 checks a day for each property. Plan a sample of every template within it.
- Google keeps a copy of robots.txt for up to 24 hours, longer when the live file fails. Test the live file, then allow a day.
- The removals tool hides a URL for about six months. It does not delete anything, so pair it with a noindex, a 404 or a login.
- Google does not support `Crawl-delay`. Do not rely on `rel="next"` and `rel="prev"` to join a list either. Use server capacity for the first and plain links for the second.
- A page that stays noindex may be crawled less over time, so links on it should not be the only path to other pages.
- Report counts lag by several days. Compare dates before saying a fix did not work.

## Hand over to
`internal-linking` for orphans and depth (give it the link export). `on-page-seo` or `content-refresh` when the cause is thin content (give it the URL list). `site-migration` for host or URL changes. `international-seo` for hreflang. `schema-markup` for data that fails to parse. `site-audit` when more than one layer is failing.

## Limits
Say whether you saw rendered HTML, logs and Search Console, or only raw pages, and how many URLs were tested.
