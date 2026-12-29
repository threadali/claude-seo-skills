# Site audit checklist by layer

Mark each line pass, fail or not checked. A fail becomes a finding with a URL and the exact text or value found. Lengths and counts are ideals for most sites, not hard limits.

## 1. Architecture and structure

| Check | Good looks like | Counts as a fault | Fix |
|---|---|---|---|
| Purpose of each money page | Answers one search with a clear intent | No search it could win, or three at once | Pick one search, split or merge the rest |
| Orphans | Every indexable page has a link from a related page | In the sitemap but never reached by links | Link from the parent and one sibling, or retire it |
| Click depth | Money pages within about three clicks of home | Money page at four or deeper | Link from the menu, home or a hub |
| Menu | Goes to the real hub of each subject | Links to an empty archive, a redirect or `#` | Repoint to the hub |
| Parent and child links | Hubs link to all children, children link back | One direction only | Add a list on the hub and a link in the child's text |
| Breadcrumbs | On every deep page, each step a live link | Missing, or a step that returns 404 | Fix in the template |
| One page per search | One URL gets nearly all impressions for a query | Two or more swap places | Merge and 301, or refocus one |
| Pagination | Plain links to page 2 and on, each with its own canonical | Items reachable only by a "load more" script | Add real links behind the button |
| Folder names | Follow how the subject is organised | Dates or ids with no meaning | Leave ranking URLs alone, fix the pattern for new pages |
| Subdomains | Each has a reason | Old campaign or test hosts still open to search | Redirect or put a password on them |
| Footer | A short list of useful links | Hundreds of links on every page | Keep the pages people need sitewide |

## 2. Crawl and index control

| Check | Good looks like | Counts as a fault | Fix |
|---|---|---|---|
| robots.txt status | 200 with valid text, or a clean 404 | 5xx, a login page or HTML | Serve a plain text file. Google stops crawling for the first 12 hours of a 5xx |
| robots.txt rules | Block only waste | `Disallow: /` on a live site, blocked CSS or scripts | Remove the rule and test a sample URL |
| robots.txt size | Well under 500 KiB | Larger, so later rules are ignored | Replace lists of URLs with patterns |
| noindex on the right pages | Cart, account, internal search, thank you pages | On a money page, or left over from staging | Remove the tag and check the template setting |
| Block plus noindex | Never both | Both on one URL | Allow the crawl, keep the noindex |
| noindex placed in robots.txt | Not used | Used as a control | Google does not support it. Use a tag or header |
| X-Robots-Tag header | Absent, or on files that should stay out | noindex sent by the server on normal pages | Change the server or cache rule |
| Canonical on indexable pages | One tag, absolute URL, points to itself | Missing, two tags, relative or to staging | Fix in the template |
| Canonical target | A 200, indexable page | Redirect, 404, noindex or page one of a list | Point to the page itself |
| Parameters | Sort, view, session and tracking URLs stay out | Indexed copies of the same list | Canonical to the clean URL, stop linking to them |
| Filters | Indexable only where people search for them | Every combination open to crawling | Choose per filter with `technical-seo` |
| Archives | Tag, date and author pages out unless they earn visits | Hundreds of thin tag pages | noindex, follow, and remove from the sitemap |
| Sitemap content | Only 200, canonical, indexable URLs | Redirects, 404s, noindex pages | Generate from the live index rules |
| Sitemap coverage | Every page that should rank | A template missing | Add that content type |
| Sitemap size | Up to 50,000 URLs and 50 MB per file | Over either limit | Split and use an index file |
| lastmod | The date of a real change | Today's date on every URL | Use the true edit date or leave it out |
| Status codes | Missing pages give 404 or 410 | A "not found" page that returns 200 | Return the right code |
| Redirects | One hop, 301 or 308 for permanent moves | Chains, loops, 302 left for months | Point the first URL at the last |
| Links to redirects | Internal links use the final URL | Menu or body links that hop | Update the link |
| Host | One of http, https, www and bare domain answers, the rest redirect | Two versions return 200 | 301 to one host |

## 3. On-page and content

| Check | Good looks like | Counts as a fault | Fix |
|---|---|---|---|
| Title | Unique, names the search and the promise, ideally 50 to 60 characters | Missing, repeated, brand only, "Home" | Rewrite with the main search near the front |
| Meta description | Unique, says what the reader gets, ideally 140 to 160 characters | Missing on money pages, or copied | Write for money pages first |
| H1 | One that says the same as the title in plain words | None, a slogan, or the logo | Set in the template |
| Heading outline | Each heading says what its section answers | Headings used for styling, repeated or empty | Change the style, not the level |
| Page type | Same type as the pages that rank | A blog post where shops rank | Build the right type |
| First screen | Says what, for whom, and the next step | A slider or company history | Lead with the answer or offer |
| Subtopics | Covers what most ranking pages cover | Missing price, size, process or comparison | Add the section |
| Depth | Enough to finish the reader's task | Short because there is nothing to say | Add real facts, or merge |
| Copies inside the site | Each page has its own main text | Swapped place or colour names | One page with options, or true local detail |
| Copies from outside | Own wording | Supplier text used by many shops | Rewrite the best sellers first |
| Facts | Price, phone, hours, warranty agree everywhere | Two values for one fact | Ask which is right, then change every place |
| Leftovers | None | Sample text, notes to the writer, old years | Replace or remove |
| Claims | Each has proof beside it | "Best", "number one", awards with no source | Prove or soften |
| Dates | Changed when the content changed | New date on old text | Update the content or restore the date |
| Images | Add information, have alt text that describes them | File names as alt, text only inside an image | See `image-seo` |
| Next step | One clear action per page that works | Dead buttons, forms that go nowhere | Fix the target. Test forms only with permission |

## 4. Technical and structured data

| Check | Good looks like | Counts as a fault | Fix |
|---|---|---|---|
| HTTPS | Valid certificate, no insecure files | Warnings or http images and scripts | Change the file addresses |
| Raw against rendered page | Main text, links and canonical in both | Main content only after scripts run | Server render or prerender |
| Links | `<a href>` with a URL | Click handlers without an address | Use real links |
| Mobile version | Same text, links and data as desktop | Content dropped on small screens | Show it, folded if needed |
| HTML size | Main content early in the file | Megabytes of inline data before the text | Move data to files |
| Structured data parses | No errors in a validator | A stray comma, or a wrong type | See `schema-markup` |
| Structured data is true | Same price, stock, rating and date as the page | Any difference, or invented ratings | Feed both from one source |
| Organization data | One entity with one `@id` across the site | A different name or logo per template | Print one block from the site settings |
| hreflang | Valid codes, return links, self link | Missing return links | See `international-seo` |
| Sold out products | Live with the right stock state | 404 while people still search | Keep the page and offer the nearest choice |
| Security | Admin and test areas closed | Open staging host, public user list | Password, not just robots.txt |
| Measurement | Search Console and analytics verified | Two tags counting twice, or none | Fix before starting the plan |

## 5. Links and authority

| Check | Good looks like | Counts as a fault | Fix |
|---|---|---|---|
| Referring domains | Growing, on the same subject | Flat for a year while rivals grow | Plan with `link-building` |
| Anchors | Mostly brand, bare URL and natural phrases | One sales phrase repeated from many sites | Vary new links, ask the worst ones to change |
| Dead pages with links | None | A 404 with links from real sites | 301 to the closest page |
| Paid or traded links | Marked sponsored or nofollow | Bought links that pass authority | Stop, then mark or remove |
| Odd links | Noted, then left alone | A disavow file made from a tool's score | Disavow only with a manual action or a clear history of buying links |
| Business details elsewhere | Same name, address and phone | Old address on main profiles | Correct the main profiles first |
| Trust pages | About, contact, privacy, terms, returns | Missing, or copied from another company | Write true ones |

## 6. Page experience

| Check | Good looks like | Counts as a fault | Fix |
|---|---|---|---|
| LCP, field, 75th percentile | 2.5 seconds or less | Over 4 seconds is poor | Main image first, faster server reply |
| INP, field, 75th percentile | 200 ms or less | Over 500 ms is poor | Cut long scripts |
| CLS, field, 75th percentile | 0.1 or less | Over 0.25 is poor | Set image and ad sizes |
| Field against lab | Decisions rest on field data | A lab score used as proof that a site is slow | Quote both and say which is which |
| Pop-ups | Do not cover the content on arrival | Full screen pop-up on mobile | Delay it or make it a banner |
| Tap targets | Easy to hit, with space around them | Links touching each other | Add padding |
| Path to the goal | Few steps, no surprises | A forced account, hidden costs | Report it as a business finding |

The metric limits are the ones published on web.dev for Core Web Vitals, with INP as the measure of response. Check them there before a formal report.

## 7. AI answer readiness

| Check | Good looks like | Counts as a fault | Fix |
|---|---|---|---|
| Direct answer | In the first one or two sentences of the page and section | The answer comes after a long lead in | Move it up |
| Sections that stand alone | Name the subject, make sense if quoted | "It" and "this" with no name | Use the full name once per section |
| Answer and brand kept apart | One finding on whether pages get quoted as the answer, another on whether assistants name the brand as a choice | Both in one line, with one fix | Page work for the first. Reviews, mentions and fair comparisons for the second |
| Entity | The page says plainly who and what it is about | A name that changes between pages | Pick one and use it everywhere |
| Liftable facts | Tables, lists and definitions with units and dates | Numbers inside images | Put them in text |
| Server HTML | Main content present with scripts off | Empty shell | Render on the server |
| AI crawler rules | A deliberate choice, written down | A firewall blocks them and nobody knew | Tell the owner. Blocking may be right |
| Authorship | Named author and date on advice pages | "Admin" | Add a real person with a short bio |

## Where the numbers come from
Read on 26 December 2026.

| Fact | Source |
|---|---|
| 500 KiB, 5xx and 4xx for robots.txt | [Google, robots.txt rules](https://developers.google.com/search/docs/crawling-indexing/robots/robots_txt) |
| noindex in robots.txt is not supported | [Google, block indexing](https://developers.google.com/search/docs/crawling-indexing/block-indexing) |
| 50,000 URLs and 50 MB per sitemap | [Google, build a sitemap](https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap) |
| Mobile version is indexed | [Google, mobile first indexing](https://developers.google.com/search/docs/crawling-indexing/mobile/mobile-sites-mobile-first-indexing) |
| 2.5 seconds, 200 ms, 0.1 at the 75th percentile | [web.dev, Web Vitals](https://web.dev/articles/vitals) |
| 1,000 rows and hidden rare queries | [Search Console Help, about the data](https://support.google.com/webmasters/answer/96568) |
| When to disavow | [Search Console Help, disavow links](https://support.google.com/webmasters/answer/2648487) |
| What "submitted" means | [Search Console Help, page indexing report](https://support.google.com/webmasters/answer/7440203) |
