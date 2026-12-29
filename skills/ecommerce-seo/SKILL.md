---
name: ecommerce-seo
description: Plan and fix SEO for an online store so category and product pages rank and show price, stock and reviews in search. Covers category pages, product pages, faceted navigation and filters, product variants, out of stock and discontinued products, duplicate product URLs, pagination, product schema and shopping feeds. Use when asked about ecommerce SEO, Shopify, WooCommerce, Magento or BigCommerce SEO, product page SEO, category or collection page SEO, filter and facet URLs, duplicate products, product descriptions, or why store pages are not indexed or not ranking.
metadata:
  version: 2.0.0
---

# Ecommerce SEO

A store ranks through its category pages for the broad searches and its product pages for the specific ones. Most store problems come from the same few places. Filters that create endless URLs, products that exist at several addresses, thin copied descriptions and pages that vanish when stock runs out.

**Source.** Built from the working method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)) on client sites.

## Ground rules
- **Suggest, never switch.** Every merge, redirect, filter rule and template change is a proposal the person confirms before anything changes on the store.
- **Never delete** products, categories, reviews or URLs. Redirect, hide from lists, or mark out of stock.
- **Never invent** reviews, ratings, stock, a "was" price, a specification or a delivery promise. A crossed out price that was never charged is a legal risk in many countries.
- **Never place an order** or enter payment details. Adding to the basket to look at the checkout page is fine. Empty it afterwards.
- **Avoid risky days.** No URL or template change in the two weeks before a peak such as Black Friday unless something is broken.

## Where the facts come from
The product database and the maker's documents for specifications. The live page for what shoppers see. The feed for what shopping results use. Sales data for what matters. When the box, the page and the feed show different facts, list all three and ask which is right.

## Start with the case
| Store | Look hardest at |
|---|---|
| Under about 100 products | Category text and product pages. Filters are hardly a problem |
| Thousands of products | Filters, duplicates, index control, template text |
| Sells other makers' brands | Own descriptions, brand pages, reasons to buy here |
| Makes its own products | Brand plus model searches, comparison pages, resellers that outrank it |
| One off or used items | Categories carry everything, sold items need a rule |
| Marketplace with sellers | Many near copies of one product. One page per product with offers on it |
| Subscriptions or made to order | Explain and compare. Price "from" must be true |

Platform notes. On **Shopify** the same product can answer at a second address under a collection, and Shopify's own developer guide warns about it. Older themes also filter by tag. **WooCommerce** gives categories, tags and attributes their own addresses. **Magento** (Adobe Commerce) has layered navigation, so test whether each filter choice makes a URL. **BigCommerce** and hosted builders differ in how far templates can be changed. On every platform open three live examples before you write the finding.

## Before you start (restate in five lines)
1. Store URL and platform.
2. Number of categories, products and variants.
3. The categories and products that earn the most.
4. Data you have. Crawl, Search Console, feed, sales by landing page.
5. Whether the feed is live in a merchant account for free and paid listings.

## Questions worth asking
1. Which categories make the money, by margin and not only sales? Default. Order by clicks and say so.
2. What happens today when a product sells out or is dropped? Default. Test five and describe what you find.
3. Who writes product text, and how much time is there? Default. Best sellers only.

## Checks along the way
`references/checks.md` holds 86 lines in twelve groups, each with the fault and the fix, and a table that says which groups weigh most for this kind of store. It also shows how to pick the sample, how to rewrite supplier text, how to decide on a single filter value, and how to test the stock rules.

## The method

### Step 1. Map searches to page types
| Search | Page |
|---|---|
| Broad ("mens running shoes") | Category |
| Broad plus an attribute people type ("waterproof") | Subcategory or indexable filter |
| Brand | Brand page |
| Brand and model | Product |
| "Best ... for ..." | Buying guide that links to the category |
| "A vs B" | Comparison page |
| Fault, size, care | Help page or guide |

One search, one page. Use the category names people search for, not the internal ones.

### Step 2. Fix the category tree
Every category matches a real search, sits three clicks or fewer from home, and has no twin under another name. Merge near copies and 301 the weaker one. A category with only two or three products is normally better as a filter.

### Step 3. Decide every filter
List each filter with its number of values and the URLs it makes. Then use the table and decide value by value where demand differs.

| Filter | Treatment |
|---|---|
| People search for it (brand, type, a popular colour) | A clean, indexable URL with its own title and heading, linked from the category |
| Useful to shoppers but not searched (price range, rating) | Crawlable with noindex. Block it in robots.txt only after it has dropped out of the index |
| Pure waste (sort order, view mode, session or tracking parameters) | Blocked in robots.txt and never linked as a plain link |
| Combinations of two or more filters | Not indexable unless a specific pair has proven demand |

Do not put noindex and a robots.txt block on the same URL at once, because the noindex is then never read.

### Step 4. Give each product one address
A product reachable through several paths needs one canonical URL, used in all internal links, the sitemap, the feed and structured data. A canonical tag alone, with links pointing to the other version, is a weak fix. Change the links in the template.

### Step 5. Settle variants
| Variant | Own URL | Why |
|---|---|---|
| Size, length | No | Nobody searches for it and stock changes daily |
| Colour with real searches | Yes, with its own photo, title and self canonical | It can win its own search |
| Colour with none | No. An option on the main page | Near copies |
| Another model, capacity or material that changes the price and use | Yes | Buyers compare them |
| Pack size | Usually an option | Same product |

Variants without their own page canonicalise to the main product. A shareable address such as `?variant=` still helps the feed.

### Step 6. Write category pages people can use
Products first. One or two lines above them that say what is here and how to choose. Then the products as plain links with name, price, rating and stock. Below the grid a short buying guide that follows the filters, links to close categories and the questions buyers really ask, if there are any. Fault. A wall of text above the grid, or the same paragraph with another category name.

### Step 7. Write product pages that are not the supplier's text
Go through the full checklist in `references/product-page.md`. The parts that decide most.
1. The name as buyers type it. Brand, model, type, main attribute.
2. What it is for and who it is not for.
3. Specifications in a table, with units.
4. Own photos, including scale and the parts that fail.
5. Price, delivery cost, delivery time and returns near the button.
6. True reviews, including the poor ones.
7. Answers to the questions asked before buying.

With thousands of products write the top sellers by hand, build the rest from real attributes, and leave the tail plain rather than padded.

### Step 8. Handle stock and product changes
| Situation | Do this |
|---|---|
| Out of stock, coming back | Keep the page live at 200, mark it out of stock in the page and the markup, offer a back in stock alert and alternatives |
| Out of stock for a season | Keep the page live all year. Do not delete and rebuild it |
| Discontinued, has links or traffic | 301 to the direct replacement, or to the closest category if there is none |
| Discontinued, no links or traffic | 404 or 410, and remove it from the sitemap and internal links |
| New model replaces old | Keep the old URL if the name allows, or redirect old to new |

Test it. Open five sold out and five dropped products and write down the status code, what the page says and what it offers instead.

### Step 9. Match page, markup and feed
Take ten products, two of them on sale and one sold out. Compare name, price, currency, stock, shipping, returns and rating on the page, in the structured data and in the feed. Any difference is a finding. See `schema-markup`.

### Step 10. Link the store together
Breadcrumbs on every page from one main path. Links between related categories. Guides that link down to categories. Best sellers linked from home. New products linked from a page that gets crawled often. Related products chosen by fit, not at random.

### Step 11. Walk through it as a buyer, on a phone
Search the shop for a real product and for a misspelling. Use two filters. Open a product. Note how many screens you scroll before the price and the button, what covers them, and what surprises you in the basket. These findings are for conversion, so keep them in their own section.

## Judge the store
Say how each part stands and why, in a line each.

| Part | Sound when |
|---|---|
| Index control of filters, parameters and variants | Only wanted URLs are indexed |
| Category pages | They match searches, with useful text and products first |
| Product pages, best sellers | Own text, photos, answers |
| Stock and discontinued rules | Consistent and tested |
| Page, markup and feed agree | No difference in the sample |
| Internal links | Every product reachable, guides feed categories |

Then name the part that holds the store back most. When far more URLs are indexed than the store has real pages, or best sellers are missing from the index, fix index control before writing anything.

## Places a quick pass misses
- Internal search pages open to search engines.
- Tag, vendor and "all products" pages made by the platform.
- Page two and beyond canonicalised to page one, which hides products.
- Products only in a "load more" list.
- Specifications inside images, or in tabs that load after a click.
- Accessories and parts with no description at all.
- Reviews pulled in by script from another service.
- Sale pages rebuilt at a new URL every season. Keep one URL, with no year in it.
- Currency and language versions made by an app.
- Copied text the shop supplied to marketplaces, which then outrank it.

## Judgement calls
| Situation | Do this |
|---|---|
| 5,000 thin products and one writer | Top fifty by margin by hand, patterns from true attributes for the rest, and leave the tail plain |
| The category ranks and the owner wants a new name | Change the label on the page, keep the address, and watch the main search |
| A reseller outranks you for your own product | Add what only the maker has. Parts, repairs, sizes measured by you, the reason for each change |
| A colour sells well and nobody searches for it | An option, shown first. No page of its own |
| A dropped product still earns visits | Keep the page with help for owners and a link to the successor, as long as it is of use |
| Platform cannot do what is needed | Say so with the limit found, and give the closest thing that works. A move goes to `site-migration` |
| Conversion and search want different things | Show both, name the cost, and let the owner choose. Text below the products is often enough |
| The peak season starts next week | Text, stock and links only. Templates and addresses wait |

## Fix in this order
1. Block or canonicalise pure waste, clean the sitemap.
2. Stock and discontinued rules.
3. One address per product, in links and feed.
4. Top five categories by revenue.
5. Top twenty products.
6. Templates for the rest.
7. New categories, brand pages and guides.

## Output
Save as `seo/store-<domain>-<date>.md`. Findings are short bullets with the URL and exact text. These are tables.
1. Summary in a few sentences, with the part that holds the store back most.
2. Action list. Issue, evidence (URL count and examples), fix, pages affected, priority, effort, expected effect.
3. Filter decisions, one row per filter.
4. Stock rules, one row per situation, with what happens today.
5. Page, markup and feed check for ten products.
6. Page plans for the top categories, and the product template.
7. Buyer walk through on a phone.
8. Not checked, then limits.

## Done means
- Every filter and parameter has a decision with a reason.
- Each sampled product has one canonical address, used in links, sitemap and feed.
- Sold out and dropped products were tested, not assumed.
- Top categories and products were read in full, tabs open.
- Ten products agree between page, markup and feed, or the differences are listed.
- The person confirmed the filter table before any rule went live.
- Groups in `references/checks.md` that fit the store and were not checked are named.

## Rules that matter
- Paginated category pages stay indexable with a self canonical, and every product is reachable through plain links.
- Never mark up a rating that is not visible on the page.
- Do not create a category only to hold a keyword.
- Blocking filter URLs that are already indexed can leave them there. Let the noindex or canonical be read first.

## Example
The filter decision table for a shoe shop with 40 categories and five filters. Illustrative data.

| Filter | Do people search for it? | Decision | URL | Reason |
|---|---|---|---|---|
| Gender (men, women, kids) | Yes, "mens running shoes" | Indexable, built as real subcategories | `/running-shoes/men/` | Clear demand and a stable set of products |
| Brand | Yes, "stridewell running shoes" | Indexable, one page per brand within a category | `/running-shoes/stridewell/` | Clear demand. Own title, heading and intro |
| Colour | Rarely, "black running shoes" has demand, "teal" has none | Indexable for the five colours with demand, noindex for the rest | `/running-shoes/black/` | Decide per value, not per filter |
| Size | No | Noindex, follow | `?size=9` | Nobody searches by size and stock changes daily |
| Sort order and price range | No | Blocked in robots.txt | `?sort=`, `?price=` | Pure waste. Thousands of URLs with the same products |
| Two or more filters together | No | Noindex, follow, canonical to itself | `?color=black&size=9` | Combinations multiply without end. If crawling them loads the server, block the pattern in robots.txt instead, which Google names first |

One finding from the same store, as it goes in the table.

| Issue | Evidence | Fix | Pages affected | Priority |
|---|---|---|---|---|
| Discontinued products return 200 with "no longer available" | 1,140 URLs, for example `/p/trail-runner-1/`, 310 of them with links from other sites | 301 the 310 with links to the successor or the category. Return 410 for the rest and remove them from the sitemap | 1,140 | High |

## Illustration
Variants, shown with two products from made up makers.

- **Blockwell building sets.** Each set has its own number, picture and contents, and a buyer can search by that number. Every set is a product with its own page.
- **Fenwick 12 jeans.** A buyer can search for the model and perhaps for a colour. A search for one waist and leg size is unlikely, and a keyword tool will show whether that is true. One page for the model, perhaps a page for a colour with real demand, and sizes as options.

The same platform setting for both would be wrong for one of them. The searches decide.

## Practical notes
- Shopify's robots.txt and theme code can be edited. Its sitemap is made by the platform. Setting the `seo.hidden` metafield to 1 takes a page, post or product out of the sitemap, out of search engines and out of the shop's own search.
- Google Merchant Center compares the feed price with the landing page and checkout, and disapproves items that do not match. Its automatic updates only patch small gaps, so refresh the feed as often as prices move.
- Descriptions generated in bulk tend to repeat one shape. Sort them by first sentence to see it.
- Reviews earned on an old URL can be lost in a merge. Ask the review app to move them.

## Hand over to
`technical-seo` for the filter rules, with the filter table. `schema-markup` for product data. `keyword-research` for categories and brand pages. `image-seo` for product photos. `content-brief` for guides. `internal-linking` for guides to categories. `site-migration` if the platform changes.

## Limits
Say whether you had a crawl, the feed and Search Console, or only live pages, and how many pages of each type you read.
