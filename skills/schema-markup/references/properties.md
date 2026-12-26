# Properties by type

Where each value comes from, and the fault seen most often. "Needed" means Google's documentation called it required on 26 December 2026. Sources are at the end of `checks.md`. Look again before a large rollout, because lists change.

## Product with Offer
| Property | Needed | Take it from | Common fault |
|---|---|---|---|
| name | Yes | H1 | SEO title with the shop name |
| image | For shopping listings | Main photos, full URLs | Thumbnail or placeholder |
| description | Recommended | Visible text, no HTML | Cut in the middle of a word |
| sku, mpn, gtin | Recommended | Product data, barcode | SKU placed in gtin |
| brand | Recommended | The maker | The shop's own name on other makers' goods |
| offers.price | Yes with offers | Price a new visitor sees | Currency sign or thousands comma |
| offers.priceCurrency | Yes with offers | Shop settings | Lower case, or missing |
| offers.availability | Recommended | The buy button | Fixed as InStock |
| offers.priceValidUntil | Only for a real end date | Sale terms | A date in the past, which can stop the listing from showing |
| offers.shippingDetails | Recommended | Delivery page | Free shipping claimed for all countries |
| offers.hasMerchantReturnPolicy | Recommended | Returns page | Days differ from the policy |
| aggregateRating | One of three | Visible reviews of this product | Reviews of the shop |

## ProductGroup for variants
| Property | Use |
|---|---|
| productGroupID | The parent id in the shop |
| variesBy | What differs, such as `https://schema.org/size` or `https://schema.org/color` |
| hasVariant | Each variant as a Product with its own sku, image, price and stock |
| url of each variant | A URL that opens with that variant selected |

## Article, BlogPosting, NewsArticle
Google lists no required properties here. These are the ones worth filling.

| Property | Take it from | Common fault |
|---|---|---|
| headline | H1 | Different from the page |
| image | Main picture, wide enough to show large | Logo |
| datePublished, dateModified | Visible dates, with time zone if time is given | Modified date set on every load |
| author | Person with name and url, or an Organization | "Admin", or a name with "By" in it |
| publisher | The Organization `@id` | A second Organization with other details |

## Organization
| Property | Take it from | Common fault |
|---|---|---|
| name, legalName | Public name, company register | Keywords added |
| url, logo | Home page, a logo of at least 112 by 112 pixels that works on white | Relative address |
| sameAs | Profiles the business controls | Dead profiles, a search result page |
| contactPoint or telephone | Contact page | An old number |
| address | Public address only | A home address the owner wants private |
| foundingDate, founder | The owner | Differs from the About page |

## LocalBusiness subtypes
| Property | Take it from | Common fault |
|---|---|---|
| type | The closest subtype (Dentist, Plumber, Restaurant) | LocalBusiness when a closer one exists |
| name, address (both needed), telephone | Exactly as on the business profile, phone with country and area code | Small differences |
| geo | Map pin, at least five decimals | City centre |
| openingHoursSpecification | Contact page. For hours past midnight `closes` may be earlier than `opens`, such as 18:00 to 03:00 | Late hours cut in two wrong entries, or 24 hours by mistake |
| priceRange | Short symbol or range, under 100 characters | A sentence |
| areaServed | Places truly served | Every town in the country |

## BreadcrumbList
At least two steps. Positions start at 1 and rise by one. Names match the visible trail. Every `item` is a live, canonical URL. The last step may leave `item` out.

## Event
name, startDate with time zone, and location as a Place with a name and a street address, plus eventStatus when it moves or is cancelled. Google does not show events that take place only online, so promise nothing for those. One page per event. A course that runs every week is not one event.

## VideoObject
name, thumbnailUrl and uploadDate (with time zone, else Google assumes its own) are needed, then description, duration in ISO 8601 (`PT4M30S`) and contentUrl or embedUrl. The video must be easy to find on the page.

## JobPosting
title (the job itself, with no salary, place, code or company name), description in full, datePosted, hiringOrganization, jobLocation or remote details, and validThrough when the job has an end date. When the job closes, let validThrough be in the past, remove the markup, or return 404 or 410. Google warns that expired jobs left open can bring a manual action.

## FAQPage
No rich result since May 2026. If you still use it, only questions visible on the page, answered by the site itself, with the same words. One block per page. Forum threads where users answer are not FAQPage.
