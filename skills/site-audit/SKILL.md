---
name: site-audit
description: Run a full SEO site audit and return a ranked findings table with evidence, severity, effort and the fix for each issue, plus an action plan. Use when asked to audit a website, run an SEO health check, find why a site does not rank, review a site before or after a migration or redesign, check a new client site, or produce an SEO audit report or deliverable. Works from a crawl export, Search Console data, a URL list or live pages. Covers architecture, crawl and index control, on-page, technical and schema, links, page experience and AI answer readiness.
metadata:
  version: 2.0.0
---

# Site audit

An audit finds the silent problems that hold a whole site back, then puts them in the order that unblocks the most pages first. The deliverable is a report the owner can act on and a ranked action list a developer can work through. A dump of tool warnings is not an audit.

**Source.** Built from the field method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)), refined on real client work.

## Ground rules
- **Read only.** An audit changes nothing on the site. Fixes are proposals until the person approves them.
- **Whole site.** Every template, the header, menu, footer, policy pages, blog, feeds and the 404 page are in scope unless the person narrows it. Say so if they do.
- **Ask first before** a crawl of more than about 5,000 URLs, a crawl of a live shop at peak hours, or a crawl that ignores robots.txt.
- **Never** submit a form, place an order, enter a password, or invent a traffic number, a ranking, a competitor or a review.
- **No evidence, no finding.** Each finding carries a URL, the exact value or sentence found, and the date it was seen.
- **Never promise** a ranking or a rich result. Say what the fix makes possible.

## Where the facts come from
Use the highest source available and name it next to the finding.
1. What the live server returns now (status, headers, raw HTML, rendered HTML).
2. Search Console (what Google did with the page).
3. A crawl export with its date.
4. Analytics and backlink exports.
5. What the owner says.

When two sources disagree, report both values and ask. A crawl that says "indexable" and a Search Console report that says "not indexed" is itself a finding, not a mistake to hide.

## Which kind of site is it
The type decides which checks carry the most weight. Pick one, or a main type with a second, and write it in the report.

| Type | Look hardest at | Money pages | Often wrong |
|---|---|---|---|
| Online shop | Filters, variants, stock states, category text, product data | Categories, best sellers | Thousands of filter URLs, category pages with no text, dead products |
| Local business | One name, address and phone, service pages, map profile | Service pages, location pages | City pages that swap only the place name |
| Software | Feature, pricing, comparison and integration pages, docs on a subdomain | Pricing, features, alternatives | App or docs pages that outrank the product pages |
| Publisher | Archives, authors, dates, ads, pagination | Section hubs, evergreen guides | Tag pages by the thousand, old news left to decay |
| Services or B2B | Proof, case studies, named people | Service pages, contact | Service pages that describe nothing specific |
| Many countries | hreflang, currency, duplicate English versions | Each market's top pages | Markets that canonicalise to one country |

Then ask which event brought the audit about. A **drop in traffic** starts in `traffic-drop-diagnosis`. A **planned move** starts in `site-migration`. A **new site** has no search history, so weight layers 1 to 3 and mark performance "no baseline". A **staging site** should be blocked from search, so report that as correct and check that the block will be lifted at launch.

## Questions worth asking
Ask only these, once, in one message. If there is no answer, use the default and write it down.
1. Which pages earn the money? Default. Propose up to ten from the menu and mark them "suggested, not confirmed".
2. Can you share Search Console and a crawl export? Default. Work from live pages and mark the gaps.
3. Is anything blocked or hidden on purpose? Default. Report it as a question, not a fault.

## Data and what each source adds
| Source | What it adds | If missing, write |
|---|---|---|
| Crawl export with rendering | Every URL, status, title, canonical, links in | skipped: no crawl, N pages read by hand |
| XML sitemaps | What the site says matters | skipped: no sitemap found (also a finding) |
| Search Console page indexing | Google's reason for each excluded URL | skipped: no access, index state unknown |
| Search Console performance, 16 months | Queries, pages that compete, decay | skipped: no access, no baseline |
| Analytics | Which pages lead to sales or leads | skipped: money pages are assumed |
| Backlink export | Dead pages with links, anchor mix | skipped: layer 5 not judged |
| Field speed data | Real user Core Web Vitals | skipped: lab data only, no pass or fail given |
| Server logs | What bots really fetch | skipped: not needed under about 10,000 URLs |

## The method

### Step 1. Set the scope and the baseline
Record the domain, host version, languages, type, money pages, and the last 28 days of clicks, impressions and indexed pages. With no numbers write "no baseline" in the report, because nobody can prove a result later without one.

### Step 2. Collect the URL lists
Build up to five lists and keep them as files.
1. Crawled from the home page.
2. In the XML sitemaps (read the `Sitemap:` lines in robots.txt first, then `/sitemap.xml`, `/sitemap_index.xml`, `/wp-sitemap.xml`).
3. Indexed, from Search Console.
4. With impressions or clicks.
5. With backlinks.

Every mismatch is a lead.

| Mismatch | Usually means | Do this |
|---|---|---|
| In the sitemap, not in the crawl | Orphan pages | Link them from a parent, or remove them if nobody needs them |
| In the crawl, not in the sitemap | A template left out, or waste URLs | Add if indexable and useful, else control it |
| Indexed, not in the crawl | Old URLs still live | Redirect, or 404 with a reason |
| In the sitemap, not indexed | Quality, duplicates or a mixed signal | Read ten of them by hand before naming a cause |
| Gets clicks, not in the sitemap | A page nobody is looking after | Add it and give it a parent |
| Has backlinks, returns 404 | Lost authority | 301 to the closest page on the same subject |

### Step 3. Count what can be counted
Run the script on the crawl export and the sitemap list. It gives the counts for layers 1 to 3 in one table.

```
python scripts/crawl_triage.py crawl.csv --sitemap sitemap-urls.txt --money money.txt
```

A count is a pointer. Open at least three URLs behind each count before it becomes a finding.

### Step 4. Read the pages yourself
Sort URLs into templates (home, category, product, service, location, article, archive, policy, tool). Read in full every money page, and three to five pages of each other template. More if the three disagree. On each page answer six questions and quote the sentence that settles it.
1. What is this page for, and can a stranger tell in five seconds?
2. Which one search should it win?
3. Is the answer to that search on the first screen?
4. Which sentences are wrong, empty, copied or about another business?
5. Does a fact here disagree with the same fact elsewhere (price, phone, hours, warranty, year founded)?
6. What would the reader do next, and does the link for it work?

`references/page-checks.md` turns this reading into 92 lines to tick, by kind of page, with the fault and the fix on each. It also has the fact table, which is the quickest way to find a phone number, price or warranty with two versions.

### Step 5. Look in the places a quick pass misses
- Text inside tabs, accordions, "read more" blocks and pop-ups.
- The mobile version, where content is sometimes left out. Google indexes the mobile version.
- Titles and descriptions of page two, three and beyond of a list.
- Schema descriptions, image alt text and feed text that still hold an old price or name.
- PDF files that rank instead of the page.
- Subdomains (blog, shop, docs, help, old campaign sites) and staging hosts that are open to search.
- The HTTP headers. `X-Robots-Tag: noindex` never shows in the page source.
- The page a crawler gets with scripts off, and the page a visitor from another country gets.
- The soft 404. A missing URL such as `/this-page-should-not-exist-123` must return 404 or 410, not 200 and not a redirect to the home page.
- Default leftovers such as sample posts, "lorem ipsum", empty archives and `/author/admin/`.

### Step 6. Go through the seven layers in order
An early failure makes later checks pointless, so never polish copy on a page Google cannot index. The full list, with the value to look for, what counts as a fault and the fix, is in `references/checklist.md`.

1. Architecture and structure
2. Crawl and index control
3. On-page and content
4. Technical and structured data
5. Links and authority
6. Page experience
7. AI answer readiness

Mark each line pass, fail or not checked. If layer 2 fails on a whole template, say so at the top of the report and still finish the other layers, but rank them below it.

### Step 7. Confirm the cause, not the symptom
| Symptom | Causes to separate | Test that separates them |
|---|---|---|
| Crawled, currently not indexed | Thin or near copy, weak internal links, soft 404 | Read ten URLs side by side. Same text means copy. Unique text with zero or one link in means weak links |
| Discovered, currently not indexed | Slow server, too many waste URLs, no links in | Check the crawl stats response time and host status, then count parameter URLs |
| Two URLs share one search | Same intent, or two intents with shared words | Compare the top five results for each page's own main search |
| Good page stuck at 11 to 20 | Wrong page type, fewer links, missing subtopics | Read the top five. If the type differs, copy work will not fix it. If the page answers as well as they do, it is links, not text |
| Title not shown as written | Too long, stuffed, or not like the H1 | Compare the shown title with the H1 and the anchors |

### Step 8. Grade each finding
Severity follows the effect on ranking, not how often a tool repeats the warning.

| Level | Meaning | When |
|---|---|---|
| Blocker | Stops pages ranking or being indexed | Before launch or sign off |
| Major | Clearly caps results | Ideally within a week or two |
| Minor | Polish | Backlog |

Always a blocker when it touches a page that matters.
- Two pages competing for the same query and intent.
- A money page with no internal links, set to noindex, or blocked in robots.txt.
- A canonical that points to the wrong page, a redirect or a 404.
- A thin money page.
- Structured data that disagrees with the visible page.
- A URL both blocked in robots.txt and set to noindex. On pages nobody needs in search, such as a cart, call it minor.

Then order them in words. What does it touch (money pages or not), how far does it reach (one page, a template, the whole site), and how much work is it (a setting, a template change, a rebuild)? Blockers go first. After them, a setting that frees a whole template beats a week of work on one page. Give each of the first ten a one line reason for its place.

### Step 9. Say how the site stands
| Layer | Sound | Weak | Failing |
|---|---|---|---|
| Crawl and index control | Every money page indexable, no mixed signals, clean sitemap | Faults only on low value URLs | A money page cannot be indexed |
| On-page and content | Money pages match the ranking page type and cover what readers expect | Gaps on some of them | Most are thin, copied or the wrong type |
| Architecture and structure | No orphans, money pages a few clicks from home, one page per search | A few orphans or one clash | Clashes or orphans among money pages |
| Technical and structured data | Valid data that matches the page, one host, HTTPS | Gaps in optional fields | False data or insecure pages |
| Links and authority | Relevant growing links, natural anchors | Flat or narrow profile | Harmful pattern or none at all |
| Page experience | Field data passes on mobile | One metric needs work | Several fail |
| AI answer readiness | Answers first, content in server HTML | Mixed | Main text appears only with scripts |

Give one line per layer with its reason, and "not checked" where you could not look. Do not turn it into a number. Then name the state of the whole site, because it decides the plan.

| State | When | What it means for the plan |
|---|---|---|
| Blocked | Money pages cannot be crawled or indexed | Fix layers 1 and 2 only, then audit again |
| Held back | Faults on money pages or whole templates cap results | Fixes before new content |
| Sound with gaps | Money pages are fine, majors remain elsewhere | Fix the majors, then grow |
| Healthy | Only minor findings | Grow. Go to `seo-strategy` for new pages and links |

A site with an open blocker on a money page is never called sound. If most layers could not be checked, give the findings and no overall state.

### Step 10. Write it up and check it again
Before handing over, reload every URL quoted in a blocker or major finding. If the fault has gone, take it out and say it changed during the audit.

## Judgement calls
| Question | Choose this when | Otherwise |
|---|---|---|
| Merge two pages or keep both | Same intent, same reader, three or more shared URLs in the top five | Keep both and point each at its own question |
| Improve or remove a thin page | It has impressions, links or a job to do for customers | Redirect to the closest page, or 410 when nothing is close |
| noindex or block a filter | noindex, left open to crawling, when people do not search for it but links and discovery matter | Block filter, sort and session patterns when crawling them is a real load. One of the two, never both |
| Report a low score from a tool | It matches something you saw on the page | Drop it |
| Call a gap a fault | The reader or the search suffers from it and you can say how | List it as an idea |
| Believe the owner over the page | They can show a record | Show both versions and mark the finding "waits for an answer" |
| Audit pages behind a login | The owner asks and logs in for you | Leave them out and say so |
| Keep reading a template | The last page showed a new kind of fault | Stop after three alike and call it a template fault |
| Report before the audit is finished | A blocker keeps the site or the money pages out of search. Send it the same day | Hold it for the report |
| Recommend a rebuild | Fixing templates costs more than replacing them and the owner already plans one | List template fixes |

## How to order the fixes
1. **Quick, one setting.** robots.txt rules, sitemap sources, host redirect, a wrong noindex switch, a broken menu link.
2. **Small, page by page.** Titles, internal links to redirects, dead pages with backlinks, wrong facts.
3. **Medium, template level.** Canonicals, heading order, structured data, pagination, filters.
4. **Large.** Thin money pages, merged sections, a new architecture.
5. **Needs approval.** Any deletion, any URL change, any block of a whole folder, platform updates. Take a backup first and list what would be lost.

For each fix give the place (the setting, template or page), the new value, who does it, and how to see that it worked.

## Output
Save the report as `seo/audit-<domain>-<date>.md` and the action list as `seo/audit-actions-<date>.csv`.

**The report uses short bullets, not tables.** Each finding appears once, in its layer.
1. Summary. Type of site, its state and why, then the biggest problems and what fixing them unlocks, in five sentences or fewer.
2. Answers needed from the owner, numbered.
3. Findings by layer. For each one the title and severity, the URL and exact text or value, why it matters in one line, the fix in one line.
4. What works and should be left alone.
5. Not checked, one `skipped: <reason>` line per source.
6. Limits, always the last line.

**The action list is a table,** most urgent first.

| # | Issue | Evidence | Layer | Severity | Reach | Effort | Why here | Fix | Owner | How to verify |
|---|---|---|---|---|---|---|---|---|---|---|

Group it into week one, month one and later. When the owner wants a short version, give the summary and the top ten rows only, in the form at the end of `references/page-checks.md`.

## The audit is done when
- Every money page was read in full, rendered, and has a line in the report or in "what works".
- Groups in `references/page-checks.md` that fit the site and were not checked are named.
- All seven layers are marked pass, fail or not checked, with a reason for each "not checked".
- Every finding has a URL, a quote or value, a fix and an owner.
- No finding is repeated in two layers.
- Every blocker was reloaded on the day of hand over.
- Nothing in the report is a guess written as a fact.

After the fixes, crawl again and tick the "how to verify" column. Give indexing changes two to four weeks before judging them.

## Script
`scripts/crawl_triage.py` needs Python 3 and nothing else. It reads a crawl export as CSV and understands the common column names (Address or URL, Status Code, Indexability, Title 1, H1-1, Meta Description 1, Word Count, Canonical Link Element 1, Unique Inlinks, Crawl Depth). A column that is missing is reported as skipped, never assumed. Try it on `examples/crawl.csv` with `examples/sitemap-urls.txt`.

## Example
The top of an audit for an online shop, from a crawl export and Search Console, with no backlink data. Illustrative data.

Summary. The shop has a sound structure but sends search engines mixed signals on a third of its URLs. The three biggest problems are a sitemap that lists 600 dead or hidden URLs, two category pages competing for the main search, and 310 product pages crawled but not indexed because they are near copies. Fixing the first two takes about a day and clears the way for every other page.

One finding as it appears in the report.

- **Two category pages compete for "mens running shoes"** (blocker, architecture)
  - Found. `/mens-running-shoes/` and `/running-shoes-men/` both get impressions and swap between positions 7 and 15
  - Why. Links and relevance are split, so neither settles
  - Fix. Keep the one with more links and clicks, 301 the other, repoint the menu and 14 internal links

The top of the action list.

| # | Issue | Evidence | Layer | Severity | Reach | Effort | Why here | Fix | Owner | How to verify |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Two categories compete | Both rank 7 to 15 for one query | Architecture | Blocker | Two pages | An hour | The main search of the shop | 301 the weaker one, update links | Developer | One URL gets all impressions for the query in 28 days |
| 2 | Sitemap lists dead URLs | 600 of 1,900 return 301 or carry noindex | Crawl and index | Major | Whole site | One setting | Quick, and clears the reports | Build it from indexable 200 pages only | Developer | Script shows 0 bad sitemap URLs |
| 3 | Variants are near copies | 310 "crawled, currently not indexed", colours with the same text | On-page | Major | Product template | Days | Many pages, more work | One URL per product, variants as options, canonical from old variant URLs | Developer | The count falls at the next recheck |
| 4 | Cart blocked and noindex | `Disallow: /cart` plus a noindex tag, so the tag is never read | Crawl and index | Minor | One page | Minutes | Nobody searches for a cart | Low risk here. Keep one of the two and never copy the pattern to pages that matter | Developer | Only one signal remains |

Limits. Layers 5 and 6 were not checked (`skipped: no backlink export`, `skipped: no field data`). The crawl did not render scripts. Crawl from the 2nd, Search Console for the 28 days before it.

## Illustration
How the type table changes an audit, using two made up sites.

- **Oakrow Furniture** sells online in nine countries, so it is a shop and a multi country site at once. The audit starts with filters on large categories, products sold in one market but not another, and whether each country version points at itself. Its showroom pages add a local layer.
- **The Pond Life Encyclopaedia** is run by volunteers and has no money pages at all. The same method weights internal links, duplicate subjects and redirects, and skips conversion checks. Marking it down for missing Product data would be a tool warning, not a finding.

## Practical notes
- The Search Console screen exports at most 1,000 rows per table. For more, filter by folder and export each part, or use the API.
- Rare queries are hidden for privacy, so the query table never adds up to the page total. That gap is normal.
- The `site:` search shows a rough sample. Use it to find strays, never to count indexed pages.
- "Submitted" in the page indexing filter means in a sitemap sent through the Sitemaps report or named in robots.txt. Look at submitted pages alone first, because the owner asked for those.
- Daily performance data follows Pacific Time, and the newest data is preliminary (a dotted line on the chart). Leave the last two or three days out of a comparison.
- A crawl that stops at a few pages usually means links built by scripts, a firewall rule or a country redirect. Turn rendering on and check one page by hand before calling the site small.
- Firewalls may answer a crawler with 403 while real visitors get 200. Confirm in a browser before reporting an error.

## Hand over to
| Finding | Next skill | Give it |
|---|---|---|
| Index, canonical, rendering, redirects | `technical-seo` | the URL list for that finding |
| One page that underperforms | `on-page-seo` | the URL and its main search |
| Orphans, depth, anchors | `internal-linking` | the link export |
| Structured data faults | `schema-markup` | one saved page per template |
| Missing or competing subjects | `keyword-research`, then `topical-map` | the page list with queries |
| Decaying pages | `content-refresh` | the 16 month export |
| Shops, countries, images, trust, links | `ecommerce-seo`, `international-seo`, `image-seo`, `eeat-audit`, `link-building` | the matching findings |
| What to do first across everything | `seo-strategy` | the report and the action list |

## Limits
End every audit with a "Limits" line. Name the layers you could not check, whether the crawl rendered scripts, how many pages were read by hand, and the date of each data source.
