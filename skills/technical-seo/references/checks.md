# Technical checks, one line each

Tick a line only after looking at a real response. Mark each one pass, fail, not needed or not checked. A fail becomes a finding with the URL, the exact header, tag or line found, and the time of the test. The ids (A1, D4) go into the report so a developer can come back to the line.

## Contents
- Which groups to run first
- A Access, B Status codes and redirects, C Host and URL form
- D Index rules and canonicals, E Sitemaps, F Rendering
- G Links and pagination, H Parameters and filters, I Copies and thin sets
- J Checks by site type
- K Release and monitoring
- Where the search engine facts come from
- How to sample, and how to record a line

## Which groups to run first
| Site | Run first | Usually light |
|---|---|---|
| Small service or local site | A, B, C, D, then the local lines in J | H, log work |
| Online shop | H, D, E, then the shop lines in J | F, unless the theme is headless |
| Publisher or blog | I, G, E, then the publisher lines in J | H |
| Software with an app and docs | F, A, D, then the software lines in J | H |
| Marketplace, jobs, property, listings | B, H, I, then the listings lines in J | C |
| Several languages | D, E, A6, then `international-seo` | none |
| New or just rebuilt site | A, D, F, K | I |

## A. Access
- [ ] **A1 robots.txt answers.** Request it on the live host. Fault. A 5xx, a login page, or HTML in place of text. Fix. Serve a plain text file from the web root, or let the CMS make it, then request it again.
- [ ] **A2 No sitewide block.** Look for `Disallow: /` under `*` or under a search bot. Fault. Present on a live site. Fix. Remove the line, and find out which deploy step put it there so it does not return.
- [ ] **A3 Each block earns its place.** For every rule name three live URLs it matches. Fault. One of the three should rank. Fix. Narrow the pattern with a trailing slash or `$`, or delete the rule.
- [ ] **A4 Bot groups repeat what they need.** Read any group that names one bot. Fault. It lacks rules the owner thinks apply to all. Fix. Copy the shared rules into the named group.
- [ ] **A5 Files needed to draw the page are open.** Test one CSS, one script, one font and one API address the page calls. Fault. Any is blocked and the text or layout depends on it. Fix. Allow that path.
- [ ] **A6 No country or language gate.** Request a page with no cookie and no language header. Fault. A redirect or a "choose your country" wall with no content. Fix. Show the page, and offer the switch as a banner.
- [ ] **A7 The firewall lets verified search bots in.** Compare a browser request with a crawler request, then read the firewall log. Fault. 403, 429 or a challenge page for a bot confirmed by reverse DNS. Fix. Use the firewall's verified bot rule, not a rule on the name alone.
- [ ] **A8 Consent and age walls leave the text in place.** Load the page with cookies refused. Fault. The main text is missing from the HTML until someone clicks. Fix. Lay the notice over the content, not in place of it.
- [ ] **A9 Staging is closed with a login.** Search the staging host name with a `site:` search and request it. Fault. It answers 200 to anyone. Fix. Add a password, then remove what is already in the index.
- [ ] **A10 Every host has the right rules.** Request robots.txt on each subdomain, and on the host that serves images. Fault. A rule copied from another host, or a block on the image host. Fix. Give each host its own file.

## B. Status codes and redirects
- [ ] **B1 Missing pages say so.** Request a made up URL at the root, in a product folder and in a blog folder. Fault. Any returns 200 or jumps to the home page. Fix. Return 404 from each route handler.
- [ ] **B2 Deleted items.** Request five removed products or posts. Fault. 200 with "not found" text. Fix. 404 or 410, or a 301 to a true replacement.
- [ ] **B3 Empty lists.** Open a category or tag with no items. Fault. 200, indexable, no content. Fix. noindex while empty if it will fill again, 404 if it will not.
- [ ] **B4 One hop.** Follow every redirect that appears in the crawl. Fault. Two or more hops. Fix. Point the first URL at the last and keep the middle rules.
- [ ] **B5 No loops.** Look for a URL that appears twice in its own chain. Fault. Any. Fix. Find the two rules that disagree, often one in the CMS and one on the server.
- [ ] **B6 Permanent means permanent.** List every 302 and 307 with its start date if known. Fault. The old page is never coming back. Fix. Change to 301 or 308.
- [ ] **B7 The target matches.** Read the source title beside the target page. Fault. Many old URLs sent to the home page or a loosely related category. Fix. Map to the closest page on the same subject, else return 404.
- [ ] **B8 Redirects by script or meta refresh.** Search the HTML of moved pages for `http-equiv="refresh"` and `location.replace`. Fault. Used for a permanent move. Fix. Replace with a server rule.
- [ ] **B9 Internal links skip the redirect.** List links that hit a 3xx. Fault. Any in the menu, footer or a template. Fix. Change the link itself. Template links first, since one edit repairs thousands.
- [ ] **B10 Server errors.** Pull 5xx counts by hour and by template. Fault. Repeats on one template or at one hour. Fix. Match the hour with backups, imports, cron jobs or releases.
- [ ] **B11 Errors dressed as success.** Search the crawl for "error", "try again", "unavailable" and "no results" in the text of 200 pages. Fault. Any on a page that should have content. Fix. Return the true status and repair the data source.
- [ ] **B12 Dead pages with value.** Join the 404 list with backlinks and with past clicks. Fault. A 404 that has either. Fix. Restore the page or send a 301 to the closest one.

## C. Host and URL form
- [ ] **C1 Four host versions, one answer.** Test http, https, www and bare on the home page and on a deep page. Fault. Two answer 200, or a deep page lands on the home page. Fix. One rule that keeps the path.
- [ ] **C2 Certificate.** Check the expiry date, the chain, and that it covers www and bare. Fault. A warning on any host that still has links. Fix. Renew with automatic renewal and cover both names.
- [ ] **C3 Insecure files.** Search the rendered HTML for `src="http:` and `href="http:` on your own host. Fault. Any. Fix. Update the stored addresses in the database and theme, not only a rewrite in the CDN.
- [ ] **C4 Trailing slash.** Request one page both ways. Fault. Both return 200 with different canonicals, or none. Fix. Choose the form the site already links to and redirect the other.
- [ ] **C5 Letter case.** Request a path with one capital letter. Fault. 200 as a second address. Fix. Redirect to lower case, or canonical where the server cannot.
- [ ] **C6 Index files.** Request `/index.html`, `/index.php` and `/home`. Fault. They answer as copies of the home page. Fix. 301 to `/`.
- [ ] **C7 Double slashes and stray endings.** Request `//page/`, `/page/index`, `/page/%20`. Fault. 200. Fix. Normalise at the server, and find the template that prints the bad link.
- [ ] **C8 Preview addresses from the host.** Look for the host's default domain (the kind that ends in the hosting company's name). Fault. It serves a full public copy. Fix. Redirect it to the real domain or close it.

## D. Index rules and canonicals
- [ ] **D1 Money pages are open.** Check meta robots and `X-Robots-Tag` on every money page. Fault. noindex, none or unavailable_after. Fix. Trace it to the page setting, the template, the plugin or the server, in that order.
- [ ] **D2 One robots tag.** Count robots tags in the rendered HTML. Fault. Two that disagree. Fix. Keep one source. Google applies the stricter rule, so assume the page is out until fixed.
- [ ] **D3 Files.** Request a PDF and an image with headers shown. Fault. An old price list in search, or a noindex on images you want found. Fix. Set the header by file type.
- [ ] **D4 One canonical, in the head.** Count canonical tags and note where they sit. Fault. Two, or one that sits below an element that does not belong in the head. Fix. Remove the second source, and close the head correctly.
- [ ] **D5 Canonical is a full address.** Look for the scheme, host and path. Fault. Relative, http, staging or a wrong host. Fix. Build it from one site setting.
- [ ] **D6 Canonical target is alive.** Request each target. Fault. A redirect, 404, noindex or blocked page. Fix. Point at the final 200 page.
- [ ] **D7 No chain of canonicals.** Check that the target names itself. Fault. A points to B and B points to C. Fix. Point A straight at C.
- [ ] **D8 Not everything points home.** Count pages whose canonical is the home page or the parent category. Fault. Pages with their own content. Fix. Self canonical from the template.
- [ ] **D9 Google's choice agrees.** In URL Inspection compare the declared canonical with the selected one for one URL per template. Fault. They differ. Fix. Line up links, sitemap, redirects and hreflang behind the one you want.
- [ ] **D10 noindex is not used on copies that earn links.** List noindex pages with backlinks. Fault. A copy with links is dropped and its value goes nowhere useful. Fix. 301 or canonical to the main page.
- [ ] **D11 Snippet limits are deliberate.** Look for `nosnippet`, `max-snippet`, `max-image-preview` and `data-nosnippet`. Fault. Left by a plugin and unknown to the owner. Fix. Remove, or write down why it stays.
- [ ] **D12 Raw and rendered agree.** Compare D1, D4 and the title in both versions. Fault. A script changes any of them. Fix. Print the final value on the server.

## E. Sitemaps
- [ ] **E1 Findable.** The address is in robots.txt and in Search Console. Fault. Only one, or an old address. Fix. Update both and delete the dead entry.
- [ ] **E2 It loads and parses.** Open every child file. Fault. 404, HTML, a blank line before the XML header, or a file cut off half way. Fix. Regenerate, and exclude sitemaps from page caching.
- [ ] **E3 Every listed URL is worth listing.** Request all of them, or 200 per file on a big site. Fault. Any 3xx, 4xx, noindex or canonicalised URL. Fix. Build the file from the same rule that sets index status.
- [ ] **E4 Nothing is missing.** Compare the crawl's indexable 200 pages with the list. Fault. A template or a language is absent. Fix. Switch that content type on.
- [ ] **E5 Junk types are out.** Look for page builder templates, attachments, thank you pages, author and tag pages with nothing on them, and test posts. Fault. Any. Fix. Exclude the type in the plugin.
- [ ] **E6 One file per template.** Fault. Products, posts and pages share a file, so the report cannot show which one is failing. Fix. Split by type, then by size.
- [ ] **E7 lastmod is honest.** Compare five dates with the real edit dates. Fault. Every URL shows today. Fix. Use the content edit date, or leave the field out.
- [ ] **E8 One owner.** Search for a second sitemap made by the CMS, a plugin, or an old static file. Fault. Two that disagree. Fix. Keep one and return 404 or a redirect for the other.
- [ ] **E9 Address form matches.** Compare host, scheme and slash with the canonicals. Fault. The sitemap lists another form. Fix. Correct the site address setting.

## F. Rendering
- [ ] **F1 Main text is in the raw HTML.** Copy a sentence from the middle of the page and search the raw source for it. Fault. Missing. Fix. Server render or prerender that template.
- [ ] **F2 Links are in the raw HTML.** Do the same with three child links. Fault. Missing, or a button with no address. Fix. Print `<a href>`.
- [ ] **F3 Nothing important waits for a gesture.** Load the page and do not touch it. Compare with the page after a scroll. Fault. Text, reviews or products appear only after a scroll or click. Fix. Put the text in the HTML and let the script only show or hide it.
- [ ] **F4 Lazy images have real addresses.** Look for `data-src` with an empty `src`. Fault. The image address exists only after a script. Fix. Use the browser's own `loading="lazy"` with a true `src`.
- [ ] **F5 The top image is not lazy.** Check the largest image on the first screen. Fault. `loading="lazy"` on it. Fix. Remove the attribute there.
- [ ] **F6 Failed data calls.** Block the API in the browser's tools and reload. Fault. A blank page that still returns 200. Fix. Keep the last good copy, or return 503.
- [ ] **F7 Routes have their own address.** Click through the app and watch the address bar. Fault. The page changes and the address does not, or only the part after `#` does. Fix. Use the History API and serve every route directly.
- [ ] **F8 Titles per route.** Request five routes raw. Fault. The same title on all. Fix. Set head tags on the server.
- [ ] **F9 Console errors.** Read the console on one URL per template. Fault. An error that stops later scripts from adding content. Fix. Repair it, then compare raw with rendered again.
- [ ] **F10 Text survives without fonts and styles.** Turn styles off. Fault. Text held in CSS `content`, a canvas or a picture. Fix. Move it into the HTML.
- [ ] **F11 The mobile version is complete.** Compare text, links and structured data at phone width with the desktop version. Fault. Something is removed, not folded. Fix. Serve the same content to both.
- [ ] **F12 The head is not broken.** Validate the head. Fault. An `<img>`, `<div>` or `<iframe>` inside it. Google stops reading the head at the first element that is not allowed there, so later tags are lost. Fix. Move that element down, often a tracking pixel.

## G. Links and pagination
- [ ] **G1 No orphans.** Compare the sitemap with the URLs reached by links. Fault. A listed page with no link in. Fix. Link it from its parent and one sibling, or retire it.
- [ ] **G2 Lists have real next links.** Open page two with scripts off. Fault. Only a "load more" button. Fix. Put a link with an address behind the button.
- [ ] **G3 Page two stands on its own.** Check its canonical. Fault. It points to page one. Fix. Self canonical.
- [ ] **G4 Past the end.** Request a page number far beyond the last. Fault. 200 with an empty list. Fix. 404.
- [ ] **G5 Deep lists are reachable.** Count the clicks to an item on the last page. Fault. Dozens. Fix. Add sub categories, or number links that jump.
- [ ] **G6 No nofollow inside the site.** Search internal links for `nofollow`. Fault. On links to pages you want found. Fix. Remove it. To keep a page out, use noindex on the page.
- [ ] **G7 Endless spaces.** Look for calendars, date archives and "next month" links. Fault. A crawl that never ends. Fix. Stop linking beyond the dates that have content.
- [ ] **G8 Broken links out of templates.** List 404 links by the template that prints them. Fault. Any. Fix. Repair the template first, single pages after.

## H. Parameters and filters
- [ ] **H1 A full list exists.** Count crawled URLs per parameter name. Fault. Nobody can say what a parameter does. Fix. Ask the developer, then write its rule in the table from step 6.
- [ ] **H2 Order does not matter.** Request `?a=1&b=2` and `?b=2&a=1`. Fault. Two indexable addresses. Fix. Always print them in one order and canonical the rest.
- [ ] **H3 Unknown parameters are harmless.** Add `?test=1` to a page. Fault. The canonical includes it. Fix. Build the canonical from a list of allowed parameters.
- [ ] **H4 Tracking stays off internal links.** Search the site's own links for `utm_`. Fault. Any. Fix. Use event tracking for internal banners.
- [ ] **H5 Filter pages worth ranking are complete.** For each open filter check title, H1, text and item count. Fault. It repeats the parent's. Fix. Give it its own, or close it.
- [ ] **H6 Filters that are closed are not linked.** View the HTML for links to closed combinations. Fault. Thousands of crawlable links to noindex URLs. Fix. Use a form or a button that needs no crawlable address.
- [ ] **H7 Empty combinations.** Request two filters that share no items. Fault. 200 and indexable. Fix. noindex or 404, and hide the choice in the interface.
- [ ] **H8 Internal search is closed.** Request the search page with a word. Fault. Indexable, or found in the index with odd words that strangers put there. Fix. noindex, and refuse to print links to searches.

## I. Copies and thin sets
- [ ] **I1 Same main text, two URLs.** Search one full sentence in quotes with `site:`. Fault. Two or more of your URLs. Fix. Merge and 301, or canonical.
- [ ] **I2 Print, feed and AMP versions.** Look for `/print/`, `/amp/`, `/feed/`, `?output=`. Fault. Indexable copies. Fix. Canonical to the page, or retire the version with a redirect.
- [ ] **I3 Taxonomies that mirror each other.** Compare a tag with a category that holds the same posts. Fault. Same list, two pages. Fix. Keep the one with demand.
- [ ] **I4 Template pages with one word changed.** Read three sibling pages side by side and mark what is truly different. Fault. Only the name. Fix. Add real detail, or keep one page. `programmatic-seo` has the test.
- [ ] **I5 Attachment and media pages.** Open the address of an uploaded image. Fault. A page with nothing but the image. Fix. Redirect to the file or to the page that uses it.
- [ ] **I6 Your text on other sites.** Search a sentence without `site:`. Fault. A partner or reseller shows your copy above you. Fix. Ask for a link and a canonical, or give partners a different text.

## J. Checks by site type
### Online shop
- [ ] **J1 One address per product.** Open a product through two categories. Fault. Two addresses, both self canonical. Fix. One product address with no category in it.
- [ ] **J2 Variants.** Check colour and size addresses. Fault. Each is indexable with the same text and no one searches for it. Fix. Canonical to the main product, unless a variant has its own demand.
- [ ] **J3 Out of stock.** Open three. Fault. 404, a redirect, or gone from every list while expected back. Fix. Keep it live with the stock state and a close alternative.
- [ ] **J4 Discontinued.** Open three. Fault. Hundreds of dead items still in the sitemap. Fix. Follow the decision table in the skill and drop them from the file.
- [ ] **J5 Price and stock without scripts.** Read them in the raw HTML and in the structured data. Fault. The two differ, or one is missing. Fix. Fill both from the same field.
- [ ] **J6 Cart, checkout and account.** Fault. Indexable, or in the sitemap. Fix. noindex, and keep links to them out of the main content.

### Publisher or blog
- [ ] **J7 Old posts are still reachable.** Pick five posts from the oldest year and find a path of links to each. Fault. Only page 80 of an archive. Fix. Topic hubs and links from newer posts.
- [ ] **J8 Paywall.** Look at what a visitor with no login gets in the HTML. Fault. The full text is served to bots only and not declared. Fix. Use the paywall markup the search engine documents, and serve the same HTML.
- [ ] **J9 Changing addresses.** Edit a headline on a test post. Fault. The address changes and the old one breaks. Fix. Freeze the address at publishing.
- [ ] **J10 Author and date archives.** Fault. One author site with an author archive that copies the blog. Fix. noindex or redirect it. Keep a true author page.

### Software, app and docs
- [ ] **J11 App and marketing site are separate.** Fault. Login screens and user areas in the index. Fix. noindex on the app host, and a real page for anything people search.
- [ ] **J12 Docs versions.** Search a doc title. Fault. An old version ranks above the current one. Fix. Canonical old versions to the current page where the text is the same, and add a notice where it is not.
- [ ] **J13 Docs render.** Run F1 and F2 on the docs tool. Fault. An empty shell. Fix. Turn on static export.
- [ ] **J14 User made pages.** Look for public profiles, shared files and free subdomains. Fault. Spam on your domain. Fix. noindex by default, open only after a quality rule is met.

### Listings, jobs, property and marketplaces
- [ ] **J15 Expired listings.** Open ten that ended. Fault. 200 with "no longer available" and no use to the reader. Fix. 404 or 410, or keep the page only if it still answers something.
- [ ] **J16 Search pages for places with nothing in them.** Fault. Thousands of "0 results in" pages. Fix. Publish a page only when it has enough live items, and set that number with the owner.
- [ ] **J17 Same listing from two sellers.** Fault. Two pages, one text. Fix. Group under one item page.

### Local and several locations
- [ ] **J18 Location finder.** Turn scripts off. Fault. Locations exist only inside a map. Fix. A plain list of links by region.
- [ ] **J19 One live page per open location.** Compare the list with the real branches. Fault. A closed branch is live, or an open one is missing. Fix. Ask the owner, then add, redirect or remove.

## K. Release and monitoring
- [ ] **K1 Search settings are in the release list.** Ask what stops a staging noindex from going live. Fault. Nothing. Fix. Add an automatic test that loads the home page and one URL per template and fails on noindex, a wrong canonical host or a non 200.
- [ ] **K2 robots.txt is watched.** Fault. Nobody would know if it changed. Fix. A daily comparison with the saved copy and a message on any change.
- [ ] **K3 Alerts go to a person.** Look at who receives Search Console mail. Fault. A former employee or agency. Fix. Add a current owner, and remove the old one only when the client says so.
- [ ] **K4 Both properties exist.** Look for a domain property. Fault. Only a www property, so errors on other hosts are unseen. Fix. Add the domain property.
- [ ] **K5 Logs are kept.** Fault. Overwritten daily. Fix. Keep 30 days or more, with addresses handled under the owner's privacy rules.

## How to sample
- Up to about 500 URLs. Check them all.
- Larger. Take every money page, then ten URLs per template picked from the start, middle and end of the list, then every URL that a crawl marks as odd.
- When three of ten fail the same way, treat it as a template fault and look at the template, not at more URLs.
- When one of ten fails, look at that URL's own settings first.
- Say the sample size beside every count. "7 of 10 tested" is honest. "70 percent of the site" is not.

## How to record a line
```
D6 fail. Canonical target is a redirect.
Where    /mens/boots/ and 41 more with the same template (42 of 42 category URLs)
Found    <link rel="canonical" href="http://shop.example/mens/boots">
Test     curl -sI on that address, 301 to https, 14 March 10:20
Fix      build the canonical from the site address setting, https and trailing slash
Recheck  request three categories, expect the canonical to equal the address bar
```

## Where the search engine facts come from
Read on 26 December 2026. Look again before you quote a number, because these pages change.

| Fact used in this skill | Source |
|---|---|
| robots.txt 4xx, 5xx, 24 hour copy, longest rule, letter case, one group per bot, no `Crawl-delay` | [Google, robots.txt rules](https://developers.google.com/search/docs/crawling-indexing/robots/robots_txt) |
| Stricter robots rule wins, noindex needs a crawl | [Google, robots meta tag](https://developers.google.com/search/docs/crawling-indexing/robots-meta-tag) |
| 2 MB per file, 64 MB per PDF | [Google, Googlebot](https://developers.google.com/search/docs/crawling-indexing/googlebot) |
| Sizes at which crawl budget matters | [Google, crawl budget guide](https://developers.google.com/search/docs/crawling-indexing/large-site-managing-crawl-budget) |
| 50,000 URLs, 50 MB, `priority` and `changefreq` ignored, honest `lastmod` | [Google, build a sitemap](https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap) |
| Canonical signals and the `Link:` header | [Google, canonical URLs](https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls) |
| Elements that end the head early | [Google, valid page metadata](https://developers.google.com/search/docs/crawling-indexing/valid-page-metadata) |
| Filters | [Google, faceted navigation](https://developers.google.com/search/docs/crawling-indexing/crawling-managing-faceted-navigation) |
| Status codes and slower crawling on 5xx and 429 | [Google, HTTP status codes](https://developers.google.com/search/docs/crawling-indexing/http-network-errors) |
| 503 for one to two days | [Google, pause a site](https://developers.google.com/search/docs/crawling-indexing/pause-online-business) |
| Paywall markup | [Google, paywalled content](https://developers.google.com/search/docs/appearance/structured-data/paywalled-content) |
| Real Googlebot | [Google, verify requests](https://developers.google.com/search/docs/crawling-indexing/verifying-googlebot) |
| Status names, validation, "submitted" | [Search Console Help, page indexing report](https://support.google.com/webmasters/answer/7440203) |
| 2,000 inspections a day | [Google, Search Console API limits](https://developers.google.com/webmaster-tools/limits) |
| Domain property | [Search Console Help, add a property](https://support.google.com/webmasters/answer/34592) |
| Removals for about six months | [Search Console Help, removals tool](https://support.google.com/webmasters/answer/9689846) |
