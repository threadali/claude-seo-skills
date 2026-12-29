---
name: schema-markup
description: Choose, write, check and fix structured data (Schema.org JSON-LD) for any page type, linked into one graph with stable ids. Use when asked to add schema markup, write JSON-LD, get rich results or rich snippets, fix structured data errors or warnings from Search Console or a rich result test, add Organization, WebSite, Article, Product, Offer, Review, BreadcrumbList, LocalBusiness, Event, VideoObject or FAQPage markup, or help search engines understand who the brand is.
metadata:
  version: 2.0.0
---

# Schema markup

Structured data does not raise rankings by itself. It makes a page eligible for rich results and tells search engines and AI answers exactly which entity the page is about. Valid markup makes a page eligible, never guaranteed.

**Source.** Built from the field method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)), refined on real client work.

## Ground rules
- **Mark up only what a visitor can see.** Text in a tab or accordion that is in the page code is fine. Content that is not on the page is never marked up.
- **Never invent** a rating, review, award, author, price or opening time. An empty property is left out, not filled with a guess.
- **One source of truth.** Price, stock and rating come from the same data that fills the page.
- **Ask before** removing markup that currently earns a rich result, and before adding code to a live template.
- **Never promise** stars, prices or any other feature in the results.

## Where the facts come from
1. The visible page.
2. The shop or CMS database behind it.
3. The owner, for legal name, founding date and profiles.
4. Google's documentation for each feature, for required properties. It is stricter than Schema.org.
5. Schema.org, for meaning and types.

If the page and the database disagree, the markup waits until the page is right.

## Start with the case
Decide what the business is before you judge any markup.

| Business | Main entity | Page types to mark up |
|---|---|---|
| Online shop | `OnlineStore` or `Organization` | Product or ProductGroup, Offer, breadcrumbs |
| Shop or clinic people visit | The closest `LocalBusiness` subtype, one per place | Services, opening hours, map position |
| Works at the customer's place | `LocalBusiness` subtype with `areaServed` and no street address | Service pages |
| Software | `Organization` | `SoftwareApplication` on the product page, only with true ratings |
| Publisher or blog | `Organization` or `NewsMediaOrganization` | Article types with named authors |
| Personal site | `Person` | `ProfilePage`, articles |
| Events, jobs, recipes, courses | `Organization` | The matching type on each item's own page |

A business nobody can visit is not a LocalBusiness. A brand that makes a thing and a shop that sells it are two entities.

## Questions worth asking
1. What is the exact public name, and the legal name if it differs? Default. The name in the footer.
2. Are the ratings on the page from real customers, and on which system? Default. Leave ratings out.
3. Can code go in the template, or only page by page? Default. A block per page, ready to paste.

## Checks along the way
`references/checks.md` holds 89 lines in thirteen groups, each with the fault and the fix. Run A to D on every site, then the groups its table names for this kind of business. The same file shows how to find which plugin prints a block, how to fix by kind of fault, and how to compare many pages in one table.

## The method

### Step 1. List what exists
Save one rendered page per template and run the script. Also note blocks printed by the theme, the SEO plugin, the review app and the tag manager. In shops look first for two sources that describe one product.

```
python scripts/check_jsonld.py page.html
```

Fill one row per template. Types found, who prints them, errors, what the page shows that has no markup.

### Step 2. Choose the type
| Page | Use | Do not use |
|---|---|---|
| Home | Organization and WebSite | Product, or ratings of the company |
| Article | Article, BlogPosting or NewsArticle | FAQPage on the whole article |
| Product, one version | Product with Offer | Product on a category page |
| Product with sizes or colours | ProductGroup with `hasVariant` | One Product with a price range that hides the variants |
| Product compared or reviewed by you | Product with Review by a named author | Offer, unless you sell it |
| Category or list | BreadcrumbList. ItemList if it helps | Product data for each card that differs from its own page |
| Place | LocalBusiness subtype | The same block on every page |
| Service | Service with provider and `areaServed` | Product |
| Video page | VideoObject where the video is the main content | VideoObject for a decorative clip |
| Author page | ProfilePage with Person | Person with invented degrees |
| Every deep page | BreadcrumbList | A trail that does not match the visible one |

### Step 3. Take the property list from the feature's documentation
For each type write three lists. Required, recommended, and useful to people who read data. Fill all required. Fill recommended when true. The property tables by type, with the source of each value and common faults, are in `references/properties.md`.

### Step 4. Write it as one graph
- JSON-LD in one `<script type="application/ld+json">` block, with `@graph` when there are several entities.
- Give each entity a stable `@id`, the page URL plus a hash name, such as `https://example.com/#organization`. It never changes, even when the name does.
- Define the Organization once. Everywhere else refer to it by `@id`.
- Article points to its author and publisher by `@id`. WebPage uses `isPartOf` for the WebSite and `about` for the main entity.
- Use full URLs. Dates in ISO 8601. Prices as digits with a dot. Country and currency as codes.

Ready to adapt blocks are in `references/templates.md`.

### Step 5. Fill it from the page
For each value write where it is visible. If you cannot point at it, take it out.

| Value | Look at | Common mismatch |
|---|---|---|
| name | H1 | The long SEO title used as the product name |
| price | The price a new visitor sees | Price without tax, or an old sale price |
| availability | The buy button | Always InStock from the theme |
| ratingValue, reviewCount | Visible stars and count | Shop reviews placed on a product |
| datePublished, dateModified | Visible dates | Today's date on every load |
| openingHours | Contact page | Holiday hours, or 24 hours by mistake |
| image | The main picture | A logo or a placeholder |

### Step 6. Validate twice, then look
1. Run the script again. Zero blockers.
2. Rich Results Test for eligibility and errors.
3. Schema Markup Validator at schema.org for meaning.
4. Test the live URL, not only the code, when scripts add the markup.
5. Read the finished block beside the page, line by line.

### Step 7. Watch
Check the matching report in Search Console after one, two and four weeks. Valid items should grow to about the number of pages in the template. Look at manual actions too.

## Decide what is worth doing
| Situation | Do |
|---|---|
| Markup says something false | Fix or remove today |
| Block does not parse | Fix today. Google cannot tell what the block is, and lists it as unparsable in Search Console |
| Required property missing | Fix in the template |
| Recommended property missing and the fact exists | Add |
| Recommended property missing and no such fact | Leave the warning |
| Type with no rich result, entity worth naming | Add if cheap. It helps understanding |
| Nothing on the page fits a type | Breadcrumbs and the sitewide entities are enough |
| The owner hopes markup lifts rankings | Say no. Google promises eligibility for a feature, not a higher place |

## Judgement calls
| Situation | Do this |
|---|---|
| The owner wants stars and has no reviews | Explain once why invented ratings are out. Offer a way to collect real ones |
| Reviews live on another platform | Link to them. Do not mark them up as your own |
| Two plugins each do half the job well | Pick the one fed by the database, then add the missing properties to it by template |
| A tool says "missing field" for a fact you do not have | Leave the warning, and write the reason in the notes |
| Page and markup differ, and the markup is right | Correct the page first. The visitor saw the wrong one |
| One product sold in several shops of yours | One Offer per shop on that shop's own page |
| The page mixes a guide and a product | Mark the main content. The other thing gets a link, not a second main entity |
| Markup can only be added by a tag manager | Accept it for breadcrumbs and Organization. For price and stock ask for the template |

## Rich results that changed
Rules move, and older guides still promise results that are gone. This list was checked against Google's documentation log on 26 December 2026. Look again before you promise anything.
- **FAQ.** Gone for every site. Google stopped showing it on 7 May 2026 and removed the documentation. Keep `FAQPage` only when the questions are visible and you want the meaning in the data. It earns no rich result.
- **HowTo.** Gone since 2023, on desktop and mobile.
- **Sitelinks search box.** Gone since late 2024. No need to rush to remove old markup.
- **Course info, estimated salary, learning video, special announcement, vehicle listing and practice problem.** No longer shown. Dataset markup is read by Dataset Search only.
- **Reviews of your own business** on your own site. A page that uses `LocalBusiness` or another `Organization` type for a business that controls those reviews gets no stars. A review widget from another platform counts the same.

## Judge the markup
Ask in this order, and stop at the first no.
1. Is every value true and visible on the page? One false value, such as an invented rating, fails the page.
2. Does every block parse with no errors?
3. Is the type right for each template?
4. Are the required properties there, and the recommended ones for which a fact exists?
5. Is it one linked graph with one Organization, stable ids and no doubles?

The first no is the first fix. Then go on down the list.

## Places a quick pass misses
- Markup inserted by a review app or tag manager after load.
- Microdata in the theme's HTML that repeats or contradicts the JSON-LD.
- Breadcrumb links to a staging or old domain.
- The sold out page and the sale page, where price and stock go wrong.
- Variants, where every colour shows the price of the first.
- Pages in another language with English values.
- `reviewCount` left at the number it had on launch day.
- HTML tags and `&amp;` inside descriptions.

## How to fix, in order
1. Remove false data and duplicate blocks (switch one source off).
2. Repair syntax.
3. Correct the main entity and its `@id` sitewide.
4. Fix the money template, product or service.
5. Add missing properties, then extra types.
Do it in the template and test three pages of it, one of them an odd case such as sold out.

## Output
1. The JSON-LD block, ready to paste, with nothing left in angle brackets.
2. A table. Property, value, where it is visible on the page, required or recommended.
3. Notes in short bullets. What was left out and why, where to put it, how to test it.
4. For an audit, the template table and a fix list. Template, fault, fix, severity, effort. Save as `seo/schema-<date>.md`.

## Done means
- Every block parses and passes both tests, or the person has the exact steps to run them.
- Every value was matched to visible text.
- Groups in `references/checks.md` that fit the site and were not checked are named.
- Each block has a named owner (theme, plugin, app or template).
- One Organization `@id` is used across the site, and no `@id` points nowhere.
- No page has two blocks for the same thing.
- The live page was tested, including a sold out or odd one.

## Rules that matter
- Ratings must attach to a product, recipe, event, course or similar, stay inside their scale, and have a count above zero.
- Product needs a name and one of review, aggregateRating or offers. A shopping listing needs name, image, and an offer with price and currency. Add availability, shipping and return policy when true.
- Article has no required properties at Google. As a rule of this skill it still carries headline, image, dates and an author with a name and URL. Keep the headline short enough to show in full.
- SoftwareApplication needs a name, a price in the offer (0 for a free app) and a true rating or review before a rich result is possible.
- Escape quotes, and allow no comma after the last item.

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

## Illustration
Entities for a shop that sells building sets from another maker, to show who is who. The shop and the maker, Blockwell, are made up.

| Thing | Type | Why |
|---|---|---|
| The shop | `OnlineStore`, with `@id` `https://bricks.example/#organization` | It is the seller |
| Blockwell | `Brand` named "Blockwell" inside each Product | It makes the sets. The shop must not claim to be it |
| One set | `Product` with the set number as `mpn` | The number is printed on the box, so it is visible and true |
| The price | `Offer` with `seller` pointing to the shop's `@id` | This shop's price, not the maker's |

The usual mistake is to put the maker's logo and profiles in the shop's Organization block.

## Practical notes
- Rich results can take weeks and may show for some searches only. A valid report with no stars is not an error.
- The Rich Results Test only reports types that have a feature. Service and Organization details may show nothing there and still be fine.
- Google says product markup added by scripts makes shopping crawls less frequent and less reliable. Print it on the server.
- Google recommends setting shipping and return details once for the whole business on the Organization, or in Merchant Center. Put them on an offer only when that product differs.
- The `.html` you save must be the loaded page (save from the browser's element view), or data added by scripts is missing.

## Hand over to
`technical-seo` when data appears only after scripts. `ecommerce-seo` for variants, stock and feeds. `local-seo` for the name, address and phone string. `eeat-audit` for author pages. `content-qa` checks new markup before publishing.

## Limits
Say whether you saw the rendered page or only the source, whether a rich result test was run, the date you checked the documentation (or that you did not), and that no markup can promise a rich result.
