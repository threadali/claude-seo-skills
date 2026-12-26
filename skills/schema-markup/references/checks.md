# Markup checks, one line each

Have two things open side by side, the page as a visitor sees it and the markup taken from the rendered page. Mark each line pass, fail, not needed or not checked. A fail carries the address, the property, the value found and the value on the page.

## Contents
- Which groups to run
- A Collecting, B Syntax, C Truth, D Ids and links
- E Organization and site, F Products, G Variants, H Ratings and reviews
- I Articles and people, J Places and services, K Breadcrumbs and lists
- L Events, jobs, video, questions, software
- M Release and upkeep
- How to find who prints a block
- How to fix by kind of fault
- How to compare 20 pages quickly
- Reading the reports
- Where the rules come from

## Which groups to run
| Site | Always | Then |
|---|---|---|
| Any site | A, B, C, D, E, K, M | |
| Online shop | the above | F, G, H |
| Publisher or blog | the above | I, video and question lines in L |
| Place or service | the above | J, H |
| Software | the above | software lines in L, I for the blog |
| Events, jobs, courses | the above | the matching lines in L |

## A. Collecting
- [ ] **A1 Rendered copy.** Save the page after it loads. Fault. Only the source was read, so blocks added by scripts are missing. Fix. Copy the outer HTML from the browser's element view.
- [ ] **A2 Source copy as well.** Fault. A block exists only after scripts and nobody knew. Fix. Note it, and move money page data to the server.
- [ ] **A3 One page per template plus one odd page.** Fault. Only the best product was tested. Fix. Add a sold out one, a sale one, one with no picture, one with no reviews.
- [ ] **A4 Other formats.** Search the HTML for `itemscope`, `itemtype` and `typeof`. Fault. Old markup in the theme that disagrees with the JSON-LD. Fix. Remove the older one.
- [ ] **A5 Every printer is named.** Theme, SEO plugin, shop, review app, tag manager. Fault. A block nobody owns. Fix. Use the method below.

## B. Syntax
- [ ] **B1 Each block parses.** Fault. A stray comma, a straight quote inside text, a comment. Fix. Build the block with the language's JSON function, never by joining strings.
- [ ] **B2 Context.** Fault. `@context` missing or misspelled. Fix. `https://schema.org`.
- [ ] **B3 Type names exist.** Fault. A made up type, or lower case. Fix. Copy the name from schema.org.
- [ ] **B4 Properties belong to the type.** Fault. `price` on a Product and not on its Offer. Fix. Move it.
- [ ] **B5 Values have the right form.** Fault. "10am to 6pm", "5 Jan", "$1,200". Fix. `10:00`, `2026-01-05`, `1200.00`.
- [ ] **B6 No empty strings.** Fault. `"telephone": ""`. Fix. Leave the property out when the field is empty.
- [ ] **B7 Clean text.** Fault. Tags, shortcodes or `&amp;` in a description. Fix. Strip and decode before printing.
- [ ] **B8 Nothing left from a template.** Search for `<`, `example`, `your`. Fault. A placeholder on a live page. Fix. Fill, or remove the property.

## C. Truth
- [ ] **C1 Each value has a place on the page.** Point at it. Fault. You cannot. Fix. Show it on the page, or take it out.
- [ ] **C2 Same number, same unit.** Fault. 1.2 kg in the text, 1200 in the markup with no unit. Fix. Write value and unit.
- [ ] **C3 Same day.** Change a price on a test item and reload. Fault. The markup keeps the old one because of a cache. Fix. Clear both together.
- [ ] **C4 Same for a new visitor.** Private window, no basket, default country. Fault. The markup shows a member's price. Fix. The public price.
- [ ] **C5 Language matches.** Fault. English names on the French page. Fix. Print from the translated fields.
- [ ] **C6 Nothing flattering was added.** Look for awards, degrees and "best" in the markup only. Fault. Any. Fix. Remove.

## D. Ids and links between entities
- [ ] **D1 Every `@id` that is referred to exists.** On the same page, or on the page the id names. Fault. It points nowhere. Fix. Print the entity, or correct the id.
- [ ] **D2 One id, one thing.** Fault. The same id on the shop and the brand. Fix. Two hash names.
- [ ] **D3 One thing, one id.** Compare home, product and article. Fault. Three ids for the company. Fix. One address, used by all templates.
- [ ] **D4 Ids do not move.** Fault. The id holds a date, a session or the current page for a sitewide thing. Fix. Home page address plus a fixed name.
- [ ] **D5 Right host.** Search the markup for staging, `http://`, the old domain. Fault. Any. Fix. Build addresses from the site address setting.
- [ ] **D6 The graph holds together.** Start from the page and follow the links. Fault. Loose islands, such as an Article with no link to its publisher. Fix. Add the reference by id.

## E. Organization and site
- [ ] **E1 One block, full details in one place.** Fault. Each template prints its own version. Fix. Full block on the home page, a reference elsewhere.
- [ ] **E2 Name is the public name.** Fault. Name plus keywords and a town. Fix. As on the sign and the invoice.
- [ ] **E3 Logo opens.** Request it. Fault. 404, blocked, or a white logo on nothing. Fix. A file that reads on a white background.
- [ ] **E4 Profiles are theirs.** Open each `sameAs`. Fault. A dead profile, a share link, someone else with the same name. Fix. Only profiles the business controls or a true reference page about it.
- [ ] **E5 Contact matches the contact page.** Fault. A former number. Fix. One setting for both.
- [ ] **E6 A closer type fits.** Fault. A school or a shop marked as plain Organization. Fix. Use the closer type when it is plainly true.
- [ ] **E7 WebSite is printed once.** Fault. On every page with changing names. Fix. Home page, name as the public name.

## F. Products
- [ ] **F1 Product data only on product pages.** Fault. Offers for thirty cards on a category. Fix. A plain list, or nothing.
- [ ] **F2 Name.** Fault. The SEO title, the shop name or "Buy". Fix. The H1.
- [ ] **F3 Brand is the maker.** Fault. The shop's name on another maker's goods. Fix. The product's brand field.
- [ ] **F4 Codes.** Compare gtin with the barcode. Fault. The shop's own number in gtin, or zeros. Fix. Real code or leave out.
- [ ] **F5 Price today.** Fault. The old price, the price with no tax where the page shows tax. Fix. The number beside the buy button.
- [ ] **F6 Sale.** Fault. A `priceValidUntil` in the past. Fix. The real end, or no such property.
- [ ] **F7 Stock.** Open a sold out item. Fault. InStock. Fix. Map each stock state of the shop to a Schema.org value and test all of them.
- [ ] **F8 Condition.** Fault. Used goods with no condition, or marked new. Fix. `itemCondition` from the item.
- [ ] **F9 Delivery and returns.** Compare with the policy pages. Fault. Free to everywhere, or other days. Fix. One entry per real rule.
- [ ] **F10 Two blocks for one product.** Fault. Shop and review app both print it. Fix. Switch one off, and move the ratings into the block that stays.
- [ ] **F11 Seller.** Fault. A marketplace names itself as seller of a partner's goods. Fix. The real seller.

## G. Variants
- [ ] **G1 Each variant has its own code, price and stock.** Fault. All copy the first. Fix. Loop over variants in the template.
- [ ] **G2 `variesBy` matches the choices on the page.** Fault. Colour named, size offered. Fix. Name both.
- [ ] **G3 A variant's address opens that variant.** Fault. All open the default. Fix. Add the choice to the address, or drop the address.
- [ ] **G4 The group is not an offer.** Fault. A price on the ProductGroup and different ones below. Fix. Prices on the variants.

## H. Ratings and reviews
- [ ] **H1 They are about this item.** Fault. The shop's score on every product. Fix. Remove.
- [ ] **H2 They can be seen.** Fault. A score in the markup and none on the page. Fix. Show the reviews first.
- [ ] **H3 The count is right.** Count, or read the review system. Fault. 5.0 from 1,200 on a new product. Fix. Feed from the system.
- [ ] **H4 Real customers.** Ask how they were collected. Fault. Written by staff or moved from another product. Fix. Remove. This is a legal matter as well.
- [ ] **H5 None yet.** Fault. A rating of zero or a count of zero is printed. Fix. Leave the whole property out until there is one.
- [ ] **H6 Review has an author.** Fault. "Anonymous" on all, or the shop's name. Fix. The name shown on the page.
- [ ] **H7 The scale is stated when it is not five.** Fault. 8.4 with no `bestRating`. Fix. Add it.

## I. Articles and people
- [ ] **I1 Headline is the H1.** Fault. An older title. Fix. One field for both.
- [ ] **I2 Two dates that a reader can see.** Fault. Modified changes on every load. Fix. The date of the last real edit.
- [ ] **I3 Author is a person with a page.** Fault. "admin", "By Jane Doe", or no address. Fix. The name alone, and the address of the author page.
- [ ] **I4 Several authors.** Fault. "Jane and John" as one name. Fix. A list of two.
- [ ] **I5 Reviewer.** Fault. The expert who checked it is named as the author. Fix. Keep the roles apart, and show both on the page.
- [ ] **I6 The Person has true details.** Fault. A degree or employer nobody confirmed. Fix. Ask the person.
- [ ] **I7 The kind of article fits.** Fault. NewsArticle on a buying guide. Fix. Article or BlogPosting.

## J. Places and services
- [ ] **J1 One block per real place, on that place's page.** Fault. All branches on every page. Fix. Each on its own.
- [ ] **J2 Closest type.** Fault. LocalBusiness for a dentist. Fix. Dentist.
- [ ] **J3 Same details as the map profile.** Fault. "Street" and "St", a tracking number. Fix. Copy the agreed string from `local-seo`.
- [ ] **J4 Hours as sets of days.** Fault. One text line, or 00:00 to 23:59 on a day the place is closed. Fix. One entry per set. Closed days are left out, or have both `opens` and `closes` at 00:00.
- [ ] **J5 No false address.** Fault. A home or a mailbox shown as a shop. Fix. Leave out the street, state the area served.
- [ ] **J6 Pin.** Open the coordinates on a map. Fault. The wrong building, or latitude and longitude swapped. Fix. Copy again from the entrance.
- [ ] **J7 Service names a provider.** Fault. A service with no link to the business. Fix. `provider` by id.

## K. Breadcrumbs and lists
- [ ] **K1 Same trail as on the page.** Fault. "Home, Blog" in the markup and "Home, Guides" on the page. Fix. One source.
- [ ] **K2 Each step opens.** Fault. A 404, a redirect or an empty level. Fix. Drop or repoint the step.
- [ ] **K3 Numbers run from 1 with no gaps.** Fault. Two steps with one number. Fix. Count in the loop.
- [ ] **K4 One trail, or two that are both real.** Fault. Theme and plugin both print it. Fix. Keep one.
- [ ] **K5 List items match the order and number shown.** Fault. A list of 50 for 24 visible items. Fix. Only what is on the page.

## L. Events, jobs, video, questions, software
- [ ] **L1 Event is over.** Fault. Last year's date with "scheduled". Fix. Keep the page as a record or retire it, and never move the date to keep the page alive.
- [ ] **L2 Event moved or cancelled.** Fault. The page says so, the markup does not. Fix. `EventCancelled` with the original date kept, or `EventRescheduled` with the new date and the old one in `previousStartDate`.
- [ ] **L3 Event place.** Fault. A town with no venue. Fix. Name and full address. An event that is only online gets no event result at Google.
- [ ] **L4 Job is open.** Fault. A filled job still marked up. Fix. An end date in `validThrough`, or removal on the day, by rule and not by memory. Expired jobs left open can bring a manual action.
- [ ] **L5 Job pay.** Fault. A figure in the markup that the advert hides. Fix. Show it, or leave it out.
- [ ] **L6 Video opens.** Play it logged out. Fault. Private, removed, or behind a form. Fix. Remove the markup.
- [ ] **L7 Video picture and date.** Fault. The thumbnail is gone, or the date is the page's. Fix. The video's own.
- [ ] **L8 Questions are on the page word for word.** Fault. Extra questions in the markup. Fix. Build from the visible block.
- [ ] **L9 One question block per page.** Fault. Two plugins, two blocks. Fix. Merge.
- [ ] **L10 Software price.** Fault. 0 for a product with only a free trial. Fix. The real lowest plan. Keep 0 for software that is truly free.
- [ ] **L11 Software rating.** Fault. Taken from a review site and not shown or credited. Fix. Remove.

## M. Release and upkeep
- [ ] **M1 Tested on the live address.** Fault. Only pasted code was tested. Fix. Test the address.
- [ ] **M2 Three pages per template, one odd.** Fault. One. Fix. Add two.
- [ ] **M3 Nothing that worked was lost.** Compare types and valid counts before and after. Fault. A type vanished. Fix. Roll back, then find out why.
- [ ] **M4 A test runs at each release.** Fault. Nobody would notice a broken block. Fix. Run the script on one saved page per template.
- [ ] **M5 Someone owns the numbers.** Fault. Prices, hours and ratings typed by hand. Fix. Feed them, or name who changes them.

## How to find who prints a block
1. Look for a comment above the block, a class or an id on the script tag. Many plugins sign their work.
2. Compare source and rendered copy. If it is only in the rendered one, a script or tag manager adds it.
3. Look at the way it is written. One plugin uses a graph, another prints small loose blocks.
4. Search the theme files for `ld+json`, and the tag manager for custom HTML.
5. On a staging copy, switch off one source at a time and reload. Never do this on the live shop.
6. Write the owner beside each block. A block with no owner is removed only after a yes.

## How to fix by kind of fault
| Fault | Where to fix | How | Check |
|---|---|---|---|
| Two sources | Plugin or app settings | Keep the one fed by the database. Move over what only the other had | One block per thing in the rendered copy |
| Wrong value | The field behind it | Correct the data, never the printed text | Change it once more on a test item and watch both |
| Wrong format | Template | Convert when printing, not in the database | An odd item, such as one with a comma in the price |
| Missing and visible | Template | Add with a condition, so an empty field prints nothing | One item with the field empty |
| Missing and not visible | The page first | Agree with the owner to show it | Page, then markup |
| Broken by a quote or line break | Template | Encode with the JSON function | A product with quotes in its name |
| Appears late | Server | Print it in the first HTML | The source copy |

## How to compare 20 pages quickly
Save the pages, run the script on each, and make one table with a row per page and columns for type, name, price, stock, rating, count and id of the company. Then read down the columns, not across the rows. A price that repeats twenty times, a rating that never changes or a second company id shows itself at once. Open the pages behind the odd values.

## Reading the reports
| You see | It usually means | Do |
|---|---|---|
| Error on all items | Template | Fix once, test three pages, then ask for validation |
| Error on a few | Data | Fix the fields, and ask why the shop allowed them empty |
| Warning on all | A recommended property is missing | Add if the fact exists. Else leave it and say why |
| Valid items fall | Pages left the index, or the block broke | Compare with the indexing report for the same template |
| Valid, no rich result | Not chosen, or a type with no feature | Check the feature still exists. Then wait |
| Types nobody added | An app or plugin update | Find the printer |

## Where the rules come from
Read on 26 December 2026. All pages are in [Google's structured data gallery](https://developers.google.com/search/docs/appearance/structured-data/search-gallery) unless named.

| Rule | Source |
|---|---|
| Visible content only, no guarantee of a rich result, manual actions | [General guidelines](https://developers.google.com/search/docs/appearance/structured-data/sd-policies) |
| Retired features and their dates | [Documentation updates log](https://developers.google.com/search/updates) |
| Name plus review, rating or offer | [Product snippet](https://developers.google.com/search/docs/appearance/structured-data/product-snippet) |
| Image, price, currency, past `priceValidUntil`, shipping and returns | [Merchant listing](https://developers.google.com/search/docs/appearance/structured-data/merchant-listing) |
| No required properties | [Article](https://developers.google.com/search/docs/appearance/structured-data/article) and [Organization](https://developers.google.com/search/docs/appearance/structured-data/organization) |
| Hours, five decimals, price range | [Local business](https://developers.google.com/search/docs/appearance/structured-data/local-business) |
| Own reviews, `bestRating` when the scale is not five | [Review snippet](https://developers.google.com/search/docs/appearance/structured-data/review-snippet) |
| Dates, status, place | [Event](https://developers.google.com/search/docs/appearance/structured-data/event) |
| Closing a job | [Job posting](https://developers.google.com/search/docs/appearance/structured-data/job-posting) |
| Needed properties | [Video](https://developers.google.com/search/docs/appearance/structured-data/video), [Breadcrumb](https://developers.google.com/search/docs/appearance/structured-data/breadcrumb), [Software app](https://developers.google.com/search/docs/appearance/structured-data/software-app) |
| Unparsable blocks | [Search Console Help](https://support.google.com/webmasters/answer/9166415) |
