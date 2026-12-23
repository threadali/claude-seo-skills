---
name: site-migration
description: Plan and check a website migration so rankings and traffic survive it, with a full URL inventory, a one to one redirect map, staging checks, a launch day list and a monitoring plan. Use when asked about a site migration, a domain change or rebrand, moving to HTTPS, changing CMS or platform (for example WordPress to Shopify or Webflow), a redesign or relaunch, changing URL structure, merging two sites, a redirect map or 301 redirect plan, or traffic that dropped after a migration or redesign.
metadata:
  version: 1.0.0
---

# Site migration

A migration is the riskiest routine job in SEO. Done well, search engines swap old addresses for new ones and little changes. Done badly, years of rankings go in a week. Almost every bad one fails the same way. Old URLs that were never listed, so they were never redirected.

**Source.** Built from the working method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)) on client sites.

## Before you start (restate in five lines)
1. What is changing. Domain, protocol, platform, URL structure, design, content, or several at once.
2. The launch date and whether it can move.
3. Who makes the redirects live and who can roll back.
4. Data you have. A crawl of the old site, Search Console, analytics, a backlink export, access to staging.
5. The pages that earn the most traffic, leads or sales today.

## The method
1. **Shrink the change.** Each thing that changes at once makes a drop harder to diagnose. Where the person can choose, move the platform first and change URLs or content later. If everything must change together, say the risk once and plan for it.
2. **Take the benchmark.** Clicks, impressions and positions for the top pages and queries, indexed page count, top linked pages, conversion by landing page and page speed. Save a full crawl of the old site. This is the only proof of what existed.
3. **Build the full URL inventory.** Join five lists and remove duplicates. The crawl, the XML sitemaps, pages with clicks in Search Console over 16 months, landing pages in analytics, and pages with external links. Old URLs that still get links or traffic count even if nothing links to them inside the site.
4. **Write the redirect map.** One row per old URL (format below). Each goes to the page that serves the same purpose. A page with no match goes to its closest parent, or returns 410 if it has no links, traffic or purpose. Never send everything to the home page.
5. **Check staging before launch.** Staging sits behind a password, not only a robots.txt block. Crawl it and compare with the old crawl. Titles, headings, body copy, canonicals, internal links pointing at new URLs, structured data, hreflang, image alt text, analytics tags.
6. **Test the redirects** on staging or with a script. Every old URL reaches its target in one hop with a 301 or 308 and the target returns 200.
7. **Launch** with the list below, at a quiet time, with the people who can fix things present.
8. **Monitor.** Daily for two weeks, then weekly for three months, against the benchmark.

## Redirect map format
| Old URL | New URL | Type | Reason | Clicks last 12 months | Linking domains | Checked |
|---|---|---|---|---|---|---|
| `/services/seo-audit.html` | `/seo-audit/` | 301 | Same page, new address | 4,210 | 12 | 200 in one hop |

## Launch day list
1. Remove the staging password, any sitewide noindex and any robots.txt block. Forgetting this is the most common cause of a collapse.
2. Make the redirects live and test a sample from every section, plus the top fifty pages.
3. Crawl the new site. No internal link should point at a redirected or old URL.
4. Submit the new XML sitemap. Keep the old sitemap submitted for a few weeks so the old URLs are recrawled and their redirects are seen.
5. For a domain change, verify both domains in Search Console and use its change of address tool.
6. Confirm analytics and conversion tracking record visits on the new site.
7. Update the links you control. Business profiles, social profiles, ads, email templates, and the strongest external links by asking the site owners.

## Rules that matter
- Redirects stay for at least a year, and the old domain stays registered. Links to the old addresses keep arriving for years.
- No redirect chains. If an old redirect already points at a URL that is moving, repoint it at the final address.
- Do not change the content and the address of the best pages on the same day unless there is no other way.
- A dip of a few weeks is normal while pages are recrawled. A drop that is still growing after four weeks is a fault to find, not a wait.
- Keep a rollback plan. Know what would be restored, by whom and how fast.
- Never promise a migration with no loss. Say what the plan protects and what is outside anyone's control.
- The plan and the map are suggestions the person approves. Nothing is deployed for them.

## After launch, where to look when traffic drops
Old URLs returning 404 in the crawl stats and server logs. Pages left noindex. Canonicals still pointing at the old domain or at staging. Redirects to the home page. Internal links through redirect chains. Content cut during the redesign. Titles rewritten on pages that ranked. Structured data lost. A new platform that renders content with scripts search engines do not see.

## Output format
1. The risk summary in five sentences or fewer.
2. The benchmark table.
3. The redirect map, or its first fifty rows with the rule for the rest.
4. The staging findings, each with the fix and an owner.
5. The launch day list, adapted to this migration.
6. The monitoring table. Metric, benchmark, day 1, week 1, week 4, week 12.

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

## Related skills
`technical-seo` (redirects, canonicals, rendering), `site-audit` before and after, `international-seo` for structure changes across markets, `seo-reporting` to mark the migration on trend lines.

## Limits
Say which of the five URL lists you had, whether redirects were tested live or only reviewed, and whether you saw staging.
