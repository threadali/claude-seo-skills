---
name: site-migration
description: Plan and check a website migration so rankings and traffic survive it, with a full URL inventory, a one to one redirect map, staging checks, a launch day list and a monitoring plan. Use when asked about a site migration, a domain change or rebrand, moving to HTTPS, changing CMS or platform (for example WordPress to Shopify or Webflow), a redesign or relaunch, changing URL structure, merging two sites, a redirect map or 301 redirect plan, or traffic that dropped after a migration or redesign.
metadata:
  version: 2.0.0
---

# Site migration

A migration is the riskiest routine job in SEO. Done well, search engines swap old addresses for new ones and little changes. Done badly, years of rankings can go in a week. The first failure to guard against is old URLs that were never listed, so they were never redirected.

**Source.** Built from the working method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)) on client sites.

## Ground rules
- **Nothing is deployed from here.** The plan, the map and the list are for people to approve and run.
- **Backups first.** Files, database, DNS records, redirect rules, robots.txt, sitemap and a full crawl of the old site, all dated, before anything moves.
- **Never send everything to the home page.**
- **Never delete** the old site, domain or its Search Console property. The old domain stays registered for years.
- **No launch with an open blocker,** whatever the date. Say so in writing, once and early.
- **Never promise a move with no loss.** Say what the plan protects and what is outside anyone's control.
- **No passwords.** People with access make DNS and server changes.

## Where the facts come from
The old live site and its crawl for what exists. Search Console and analytics for what matters. The backlink export for what others point to. The staging site for what will exist. The agency's list of pages is a claim to be checked against these. If the counts disagree, find the missing URLs before going on.

## Start with the case
| Move | Main risk | Extra steps |
|---|---|---|
| http to https | Mixed content, two hosts live | Redirect rule by pattern, update internal links |
| New domain | Trust has to be passed on | Change of address tool, keep the old domain, update profiles |
| New platform, same URLs | Hidden template losses | Compare templates field by field |
| New platform, new URLs | Missing redirects | Full map |
| Redesign only | Content and links cut | Compare words, headings and links page by page |
| Two sites into one | Duplicate pages, wrong survivors | Decide the winner for each pair first |
| Part sold or split off | Both sides need the links | Agreement on who redirects, and how long |
| Subdomain to folder | Two platforms on one host | Proxy setup, robots.txt per host |
| It already went wrong | Time | Go to `references/after-launch.md` now |

## Before you start (restate in five lines)
1. What is changing. Domain, protocol, platform, URL structure, design, content, or several at once.
2. The launch date and whether it can move.
3. Who makes the redirects live and who can roll back.
4. Data you have.
5. The pages that earn the most traffic, leads or sales today.

## Questions worth asking
1. Can URLs or text stay the same in this round? Default. Recommend keeping both, and changing them later.
2. Can the date avoid your busy season? Default. Recommend a quiet month, early in a week.
3. Does the new platform allow 301 rules in bulk, and how many? Default. Checked in its documentation before the map is built.

## Checks along the way
`references/checks.md` is the tick list for the whole project, 86 lines in twelve groups with the fault and the fix, and a table of which groups fit which move. Lines marked "stop" hold the launch. It also shows how to join the address lists, match old to new, write pattern rules safely, test redirects before the switch and run the launch call.

## The method

### Step 1. Shrink the change
Each thing that changes at once makes a drop harder to diagnose and to undo.

| Changing together | Risk | Advice |
|---|---|---|
| One thing | Low | Go |
| Platform and design | Middle | Go with a strict template comparison |
| Platform and URLs | High | Keep old URLs if the platform can |
| Domain, platform, URLs and text | Very high | Split it. Platform first on the old domain, then URLs or text, then domain, weeks apart |

If it cannot be split, say the risk once in writing, and freeze the text of the top fifty pages.

### Step 2. Take the benchmark
Clicks, impressions and position for the top 100 pages and 100 queries, brand and non brand, indexed count for each sitemap, linked pages, leads by landing page, response time and Core Web Vitals. Save a full crawl with titles, H1s, words, canonicals, links and structured data. Archive it. This is the only proof of what existed.

### Step 3. Build the full URL inventory
Join these lists and remove duplicates.
1. The crawl.
2. XML sitemaps, including old ones.
3. Pages with impressions in Search Console over 16 months.
4. Landing pages in analytics over 12 months or more.
5. Pages with external links.
6. Redirects that exist today.
7. Images, PDFs and other files that get visits or links.
8. Server logs, if any, for addresses still requested.

Mark each URL as A (earns leads, many clicks or links), B (some), or C (none). Count the URLs that appear only in lists 3 to 8. That number shows what a crawl alone would have lost.

### Step 4. Write the redirect map
| Old URL | New URL | Type | Reason | Clicks last 12 months | Linking domains | Checked |
|---|---|---|---|---|---|---|
| `/services/seo-audit.html` | `/seo-audit/` | 301 | Same page, new address | 4,210 | 12 | 200 in one hop |

| Old page | Goes to |
|---|---|
| Same page exists | That page |
| Merged | The section or page that now holds the content |
| Product replaced | The successor |
| Product gone, category exists | The category |
| Article dropped, a close one exists | The close one |
| Nothing close, has links or visits | Rebuild it, or its true parent |
| Nothing close, no links, no visits | 410 |
| Parameters, sort orders | The clean URL by one rule |

Use pattern rules where a folder maps cleanly, and single rows for A pages, always. Put single rows before patterns. Map old redirects straight to the new target. Every A page is approved by a person.

```
python scripts/check_redirect_map.py map.csv --live new-urls.txt --flat map-fixed.csv
```

### Step 5. Check staging
Staging sits behind a password, not only a robots.txt block. Crawl it with login and compare with the old crawl, page by page for A pages and by template for the rest. The full comparison list is in `references/staging-and-launch.md`. The faults that cost most.
- Text, headings or questions cut from pages that rank.
- Titles and descriptions replaced by a pattern.
- Internal links lost with the old menu, sidebar or related block.
- Canonicals that point to staging, or to the old domain.
- Main text that appears only after scripts.
- Structured data, hreflang or image alt text not carried over.
- Pagination and filters that behave in another way.

### Step 6. Test the redirects
Test every A page and a sample of 100 others on staging or with a hosts file. Each must reach its target in one hop with a 301 or 308, and the target must return 200, be indexable and be about the same thing. Open twenty by hand. A script sees a 200, not a wrong subject.

### Step 7. Go or no go
Two days before, answer each with yes.
1. Zero blockers in the map check.
2. All A pages match in text, title and links.
3. Redirect rules work under load on the real server.
4. Tracking tested, with a test event seen.
5. Backup restored once as a test.
6. Rollback plan with a name, a time limit and a trigger.
7. The people who can fix things are there for the next two days.

One no means the date moves or the owner accepts it in writing.

### Step 8. Launch
1. Remove the staging password, any sitewide noindex and any robots.txt block. This comes first because one forgotten switch can take the whole site out.
2. Make the redirects live and test a sample from every section, plus the top fifty pages.
3. Crawl the new site. No internal link should point at a redirected or old URL.
4. Submit the new XML sitemap. Google says the old one can go at this point. Keeping it for a few weeks is optional, and gives you a simple count of old URLs still in the index.
5. For a domain change, verify both domains in Search Console and use its change of address tool.
6. Confirm analytics and conversion tracking record visits on the new site.
7. Update the links you control. Business profiles, social profiles, ads, email templates, and the strongest external links by asking the site owners.

### Step 9. Watch
| When | Check |
|---|---|
| First hour | Home, one page per template, robots.txt, noindex, 20 redirects, a form, a basket |
| Day 1 | Full crawl, 404 log, all A pages, tracking |
| Days 2 to 14 | Daily clicks of A pages, 404s with visits, server errors, index report |
| Weeks 3 to 12 | Weekly, old URLs falling and new rising, by template |

Set triggers now. For example, "more than a tenth of A pages down by half after two weeks starts a review that day".

## Severity of what you find
| Level | Examples |
|---|---|
| Blocker | Noindex or block left on, A page with no redirect, loops, wrong canonicals, text missing without scripts |
| Major | Chains, lost titles, lost internal links, B pages sent to a poor match |
| Minor | C pages, trailing slash style, old images |

## Judge readiness
Say ready, or not ready and what is missing, for each part. There is no average. One gap can sink the move.

| Part | Ready when |
|---|---|
| Inventory complete | All eight lists, or reasons |
| Map correct | Zero blockers, A pages approved |
| Content and templates match | All A pages compared |
| Rollback and backups | Tested |
| Benchmark and tracking | Saved and working |
| People and date | Named, quiet period |

A gap in the map, the A pages or the rollback means recommending a later date. The go or no go in step 7 still decides.

## Judgement calls
| Situation | Do this |
|---|---|
| The platform cannot keep old addresses | Accept it, map every one, and change nothing else in that round |
| The date is fixed and a stop line is open | Launch without that section, or keep the old pages for it behind the same host |
| 40,000 old addresses, few with clicks | Rules for the mass, single rows for all with clicks, leads or links |
| Orders work and rankings fall on day three | Fix forward. Check group J, and do not go back for a normal dip |
| Orders fail | Go back inside the time limit |
| The owner wants new texts at launch | Offer B and C pages only. A pages follow after week four |
| The old site has poor pages with links | Move them, then improve. Do not drop them in the move |
| Nobody knows who holds the domain | Stop the project until it is found |

## Places a quick pass misses
- Old campaign pages, print pages, feeds and PDF files with links.
- Both slash styles, upper case and `index.html` versions of old addresses.
- Images that ranked, whose addresses change.
- URLs in emails, apps, QR codes and printed material.
- Subdomains served by other systems.
- The old redirects, forgotten when the server is switched off.
- A robots.txt on the old domain that blocks crawlers, so they never see the redirects.
- hreflang and canonicals in the sitemap still on old addresses.
- The platform's own limits on the number or length of redirects.
- Disavow file, change of address and verification, which belong to each property.
- The DNS time to live. Lower it a day before.

## Output
Save the plan as `seo/migration-<domain>.md`, the map as `seo/redirect-map.csv` and the inventory as `seo/url-inventory.csv`. The plan is short bullets. Benchmark, map, findings and monitoring are tables.
1. Risk summary in five sentences or fewer, with what is not ready.
2. Decisions needed, each with a recommendation.
3. Benchmark.
4. Redirect map, or its first fifty rows with the rules for the rest.
5. Staging findings. Page, was, is, severity, fix, owner, effort.
6. Timeline back from launch, with owners.
7. Launch day list, adapted to this move.
8. Monitoring table. Metric, benchmark, day 1, week 1, week 4, week 12, trigger.
9. Rollback plan.
10. Not checked, then limits.

## Done means
- Every old URL in the inventory has a target or a reasoned 410.
- Old A pages reach the right page in one hop on the live site.
- No noindex, block or staging address is left.
- New pages are indexed and old ones are leaving.
- Clicks of A pages are inside the agreed range at week 12, or each exception is explained.
- The old domain and redirects are paid for and have an owner.
- Every group in `references/checks.md` that fits the move is ticked with a name and a date, or named as not checked with a reason.

## Rules that matter
- Redirects stay for at least a year, ideally for good. Google's guide names one year as the general minimum.
- A dip of a few weeks is normal while pages are recrawled. A drop still growing after four weeks is a fault to find.
- Tell visitors and crawlers the same thing. Redirect, canonical, hreflang and sitemap all name the new address.
- Do not fix rankings by rewriting pages in week one. Check redirects first.

## Script
`scripts/check_redirect_map.py` checks the redirect map file before launch. It finds loops, chains, an old URL listed with two targets, targets that are not on the new site, non HTTPS targets and too many pages sent to the home page. It needs Python 3 and nothing else. `--flat` writes a copy of the map with every chain shortened to one hop.

```
python scripts/check_redirect_map.py map.csv --live new-urls.txt --flat map-fixed.csv
```

## Example
The sample map in `examples/redirect-map.csv` has fourteen rows for a shoe shop moving to a new domain. This is the script output, unedited.

Rows 14. Blockers 6. Major 3. Minor 1.

| Severity | Line | Finding |
|---|---|---|
| Blocker | 6 | target https://shop.example/guides/shoe-size/ is not in the list of live new URLs |
| Blocker | 11 | https://old-shop.example/womens-shoes/ is listed twice with different targets (first on line 10) |
| Blocker | 12 | target http://shop.example/contact/ is not in the list of live new URLs |
| Blocker | 13 | loop. https://old-shop.example/a/ > https://old-shop.example/b/ > https://old-shop.example/a/ |
| Blocker | 14 | loop. https://old-shop.example/b/ > https://old-shop.example/a/ > https://old-shop.example/b/ |
| Blocker | 15 | target https://shop.example/Kids/ is not in the list of live new URLs |
| Major | all | 3 of 14 rows (21 percent) point at the home page. Give each a closer match or let it return 404 or 410 |
| Major | 4 | chain of 2 hops. https://old-shop.example/sale-2022/ > https://old-shop.example/sale/ > https://shop.example/sale/. Point https://old-shop.example/sale-2022/ straight at https://shop.example/sale/ |
| Major | 12 | target http://shop.example/contact/ is not HTTPS |
| Minor | 15 | target https://shop.example/Kids/ has capital letters in the path |

A map goes to launch only with zero blockers. Here the sizing guide was never rebuilt on the new site, so either build it or pick a real target before the day.

## Illustration
Picture a made up firm, Harrow Lane Kitchens, that becomes Northlight Kitchens and moves to a new domain. Its old address sits in magazine articles, on supplier pages, on vans and in ten years of quotes sent as PDF. For a move like that the redirects are not a job for launch week. They are part of the business for as long as people use the old links. Nobody will hear about the new name on the news, so redirects, profiles and a line saying "formerly Harrow Lane Kitchens" do the telling.

## Practical notes
- The change of address tool is for domain and subdomain moves. It is not for https, for www against the bare name, or for new paths on one domain. File it for every subdomain that moves, www included, because it moves only the host you name. Its signals run for 180 days, so keep the redirects far longer and pay for the old domain for at least a year. Checked 26 December 2026.
- Browsers remember 301s. Test in a private window.
- Hosted builders often have limits on patterns in redirects. Test ten odd addresses early.
- Google advises small and medium sites to move all URLs at once. A large site can move in sections, with one folder first as a trial.
- Clicks split over two properties after a domain move. Add them together before you report a fall.
- Friday launches fail on Saturday, when nobody is there.

## Hand over to
`technical-seo` for rendering, canonicals and server rules. `internal-linking` to repoint links. `schema-markup` and `international-seo` for data and hreflang. `traffic-drop-diagnosis` if the fall passes the trigger, with the benchmark. `link-building` for the list of strongest links to update. `seo-reporting` marks the date. `site-audit` about three months later.

## Limits
Say which of the URL lists you had, whether redirects were tested live or only reviewed, and whether you saw staging.
