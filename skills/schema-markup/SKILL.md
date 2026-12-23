---
name: schema-markup
description: Choose, write, check and fix structured data (Schema.org JSON-LD) for any page type, linked into one graph with stable ids. Use when asked to add schema markup, write JSON-LD, get rich results or rich snippets, fix structured data errors or warnings from Search Console or a rich result test, add Organization, WebSite, Article, Product, Offer, Review, BreadcrumbList, LocalBusiness, Event, VideoObject or FAQPage markup, or help search engines understand who the brand is.
metadata:
  version: 1.0.0
---

# Schema markup

Structured data does not raise rankings by itself. It makes a page eligible for rich results and tells search engines and AI answers exactly which entity the page is about. Valid markup makes a page eligible, never guaranteed.

**Source.** Built from the field method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)), refined on real client work.

## The method
1. **Match the template to a type.** Home page gets Organization and WebSite. Article gets Article or BlogPosting. Product gets Product with Offer. Location gets the most specific LocalBusiness type. Lists get ItemList. Deep pages get BreadcrumbList. Category pages usually need only breadcrumbs.
2. **Take the required and recommended properties from Google's documentation** for that feature, not only from Schema.org. Google's list is stricter.
3. **Write JSON-LD** in one `<script type="application/ld+json">` block per page, as a single `@graph` when there are several entities.
4. **Link the nodes with `@id`.** Use stable ids such as `https://example.com/#organization`. Article author points to a Person id, publisher to the Organization id, isPartOf to the WebSite id.
5. **Put sitewide nodes in the template.** Organization (name, url, logo, sameAs, contactPoint) and WebSite, defined once and referenced by id elsewhere.
6. **Fill values from the same data the page shows.** Price, stock, rating and dates must match the visible page at crawl time.
7. **Check the JSON.** No trailing commas, escaped quotes, ISO 8601 dates, no leftover template tags, no HTML in text fields.
8. **Validate twice.** A rich result test for eligibility and a Schema.org validator for correctness. Fix every error and the warnings you reasonably can.
9. **Test the rendered page** if scripts add the markup.
10. **Watch Search Console** enhancement reports and manual actions for two to four weeks.

Ready to adapt examples are in `references/templates.md`.

## Rules that matter
- Mark up only what is visible on the page. Content in a tab or accordion that is in the page code is fine. Content that is not on the page at all is never marked up.
- Reviews and ratings must attach to a product, recipe, event, course or similar. Reviews a business writes about itself are not eligible.
- Ratings stay inside the scale and counts above zero, from real reviews.
- Product needs name, image and one of review, aggregateRating or offers. For shopping listings add price, priceCurrency, availability, shipping and return policy.
- Article should carry headline (110 characters or fewer), image, datePublished, dateModified and an author object with name and url.
- FAQ and HowTo no longer show as rich results in Google. Keep FAQPage only when it helps answers be quoted, with text identical to the page.
- No duplicate `@id` across blocks. Do not add markup to a page that has no eligible type and no entity worth naming. Breadcrumbs and the sitewide nodes are enough.

## Output format
The JSON-LD block ready to paste, a short table of properties and where each value comes from on the page, and the validation results or the steps to run them.

## Script
`scripts/check_jsonld.py` reads a saved page or a `.json` file and checks every JSON-LD block. It reports blocks that do not parse, missing properties for common types, `@id` references that point nowhere, dates and prices in the wrong format and relative URLs. It needs Python 3 and nothing else. Run it on what you wrote before you hand it over, then run a rich result test.

```
python scripts/check_jsonld.py page.html
```

## Example
The sample page in `examples/product-page.html` carries two blocks with the mistakes seen most often. This is part of the script output, unedited.

| Severity | Node | Finding |
|---|---|---|
| Blocker | block 2 | does not parse. Expecting property name enclosed in double quotes at line 6. The whole block is ignored by search engines |
| Major | Organization https://shop.example/#organization | logo is '/img/logo.png', not a full URL |
| Major | Product https://shop.example/trail-runner-2/#product | missing image |
| Major | Offer | price is '$89.00'. Use digits and a dot only, with the currency in priceCurrency |
| Major | Offer | priceCurrency is 'usd', not an upper case three letter code such as USD |
| Major | https://shop.example/#brand | is referenced by @id but no node on the page has that @id |
| Minor | Offer | availability is 'InStock'. Use the full form such as https://schema.org/InStock |

The corrected offer.

```json
"offers": {
  "@type": "Offer",
  "url": "https://shop.example/trail-runner-2/",
  "price": "89.00",
  "priceCurrency": "USD",
  "availability": "https://schema.org/InStock"
}
```

The parse error in block 2 was a comma after the last property. One stray comma removes the whole block, so parse errors are always fixed first.

## Limits
Say whether you saw the rendered page or only the source, whether a rich result test was run, and that no markup can promise a rich result.
