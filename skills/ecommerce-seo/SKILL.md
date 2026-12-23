---
name: ecommerce-seo
description: Plan and fix SEO for an online store so category and product pages rank and show price, stock and reviews in search. Covers category pages, product pages, faceted navigation and filters, product variants, out of stock and discontinued products, duplicate product URLs, pagination, product schema and shopping feeds. Use when asked about ecommerce SEO, Shopify, WooCommerce, Magento or BigCommerce SEO, product page SEO, category or collection page SEO, filter and facet URLs, duplicate products, product descriptions, or why store pages are not indexed or not ranking.
metadata:
  version: 1.0.0
---

# Ecommerce SEO

A store ranks through its category pages for the broad searches and its product pages for the specific ones. Most store problems come from the same few places. Filters that create endless URLs, products that exist at several addresses, thin copied descriptions and pages that vanish when stock runs out.

**Source.** Built from the working method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)) on client sites.

## Before you start (restate in five lines)
1. Store URL and platform.
2. Rough size. Number of categories, products and variants.
3. The categories and products that earn the most.
4. Data you have. A crawl export, Search Console, the product feed, sales by landing page.
5. Whether the feed is live in a merchant account for free and paid shopping listings.

## The method
1. **Map searches to page types.** Broad searches (mens running shoes) belong to category pages. Specific searches (a brand and model) belong to product pages. Questions (how to choose) belong to guides that link into the category. One search, one page.
2. **Fix the category tree.** Every category matches a real search, sits three clicks or fewer from the home page and has no twin under another name. Merge near duplicates and redirect the weaker one.
3. **Decide every filter.** Use the table below. Filters are the largest source of wasted crawling in most stores.
4. **Give each product one address.** A product reachable through several category paths needs one canonical URL, used in all internal links and the sitemap.
5. **Settle variants.** Sizes share one URL. A colour or material gets its own URL only when people search for it by name. Otherwise variants canonicalise to the main product.
6. **Write category pages people can use.** A short intro above the products that says what is here and how to choose, the products themselves in plain HTML links, then a longer buying section and real questions below. Never a wall of text above the grid.
7. **Write product pages that are not the supplier's text.** Your own description, specifications in a table, real photos, delivery and returns in plain words, genuine reviews, and answers to the questions buyers ask before they pay.
8. **Handle stock changes** with the table below.
9. **Add product structured data** that matches the visible page. Name, image, price, currency, availability, reviews where real, shipping and returns. The same values must be in the feed. See `schema-markup`.
10. **Link the store together.** Breadcrumbs on every page, related categories, guides linking down to categories, best sellers linked from the home page.

## Filters and facets
| Filter | Treatment |
|---|---|
| People search for it (brand, type, a popular colour) | A clean, indexable URL with its own title and heading, linked from the category |
| Useful to shoppers but not searched (price range, rating) | Crawlable with noindex. Block it in robots.txt only after it has dropped out of the index |
| Pure waste (sort order, view mode, session or tracking parameters) | Blocked in robots.txt and never linked as a plain link |
| Combinations of two or more filters | Not indexable unless a specific pair has proven demand |

## Stock and product changes
| Situation | Do this |
|---|---|
| Out of stock, coming back | Keep the page live at 200, mark it out of stock in the page and the markup, offer a back in stock alert and alternatives |
| Out of stock for a season | Keep the page live all year. Do not delete and rebuild it |
| Discontinued, has links or traffic | 301 to the direct replacement, or to the closest category if there is none |
| Discontinued, no links or traffic | 404 or 410, and remove it from the sitemap and internal links |
| New model replaces old | Keep the old URL if the name allows, or redirect old to new |

## Rules that matter
- Paginated category pages stay indexable with a self canonical, and every product is reachable through plain links. Do not canonicalise page two to page one.
- Internal site search result pages are blocked from crawling.
- Never mark up a rating that is not visible on the page, and never write your own reviews.
- A price or stock value in the markup that differs from the page can lose the listing. Fill both from the same data.
- Do not create a category only to hold a keyword. A category with three products is a thin page.
- Present every merge, redirect and filter rule as a suggestion the person confirms before anything changes on the store.

## Output format
1. Summary in five sentences or fewer.
2. Findings table. Issue, evidence (URL count and examples), fix, pages affected, priority.
3. The filter decision table for this store, one row per filter.
4. Page plans for the top categories and the product page template.
5. What was not checked and why.

## Example
The filter decision table for a shoe shop with 40 categories and five filters. Illustrative data.

| Filter | Do people search for it? | Decision | URL | Reason |
|---|---|---|---|---|
| Gender (men, women, kids) | Yes, "mens running shoes" | Indexable, built as real subcategories | `/running-shoes/men/` | Clear demand and a stable set of products |
| Brand | Yes, "nike running shoes" | Indexable, one page per brand within a category | `/running-shoes/nike/` | Clear demand. Own title, heading and intro |
| Colour | Rarely, "black running shoes" has demand, "teal" has none | Indexable for the five colours with demand, noindex for the rest | `/running-shoes/black/` | Decide per value, not per filter |
| Size | No | Noindex, follow | `?size=9` | Nobody searches by size and stock changes daily |
| Sort order and price range | No | Blocked in robots.txt | `?sort=`, `?price=` | Pure waste. Thousands of URLs with the same products |
| Two or more filters together | No | Noindex, follow, canonical to itself | `?color=black&size=9` | Combinations multiply without end |

One finding from the same store, as it goes in the table.

| Issue | Evidence | Fix | Pages affected | Priority |
|---|---|---|---|---|
| Discontinued products return 200 with "no longer available" | 1,140 URLs, for example `/p/trail-runner-1/`, 310 of them with links from other sites | 301 the 310 with links to the successor or the category. Return 410 for the rest and remove them from the sitemap | 1,140 | High |

## Related skills
`site-audit` and `technical-seo` for the full crawl, `keyword-research`, `schema-markup`, `internal-linking`.

## Limits
Say whether you had a crawl, the feed and Search Console, or only live pages, and how many pages of each type you read.
