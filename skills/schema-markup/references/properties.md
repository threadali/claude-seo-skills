# Properties by type

Where each value comes from, and the fault seen most often. "Needed" means the feature will not work without it at the time of writing. Confirm in Google's search documentation, because lists change.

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
| offers.priceValidUntil | Only for a real end date | Sale terms | A date long past |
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
| url, logo | Home page, a square logo that works on white | Relative address |
| sameAs | Profiles the business controls | Dead profiles, a search result page |
| contactPoint or telephone | Contact page | An old number |
| address | Public address only | A home address the owner wants private |
| foundingDate, founder | The owner | Differs from the About page |

## LocalBusiness subtypes
| Property | Take it from | Common fault |
|---|---|---|
| type | The closest subtype (Dentist, Plumber, Restaurant) | LocalBusiness when a closer one exists |
| name, address, telephone | Exactly as on the business profile | Small differences |
| geo | Map pin, five decimals | City centre |
| openingHoursSpecification | Contact page | `closes` before `opens`, or 24 hours by mistake |
| priceRange | Short symbol or range | A sentence |
| areaServed | Places truly served | Every town in the country |

## BreadcrumbList
Positions start at 1 and rise by one. Names match the visible trail. Every `item` is a live, canonical URL. The last step may leave `item` out.

## Event
name, startDate with time zone, location as a Place with an address or a VirtualLocation with a URL, and eventStatus when it moves or is cancelled. One page per event. A course that runs every week is not one event.

## VideoObject
name, thumbnailUrl, uploadDate with time zone, then description, duration in ISO 8601 (`PT4M30S`) and contentUrl or embedUrl. The video must be easy to find on the page.

## JobPosting
title without salary or place in it, description in full, datePosted, validThrough, hiringOrganization, jobLocation or remote details. Take the markup down on the day the job closes.

## FAQPage
Only questions visible on the page, answered by the site itself, with the same words. One block per page. Forum threads where users answer are not FAQPage.
