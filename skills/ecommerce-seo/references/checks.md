# Store checks, one line each

`references/product-page.md` says what a good product and category page holds. This file is the walk through the whole store. Tick a line after opening real pages. A fail carries the address, the words or value found, and how many pages share it.

## Contents
- Which groups weigh most
- A Tree and categories, B Filters and sorting, C Product addresses and variants
- D Product text and facts, E Pictures and reviews, F Stock and life of a product
- G Page, markup and feed, H Search, menu and links, I Basket and trust
- J Brand, guide and sale pages, K Several countries or sellers, L Platform leftovers
- How to pick the sample
- How to rewrite supplier text
- How to decide on a filter value
- How to test stock rules
- Text patterns for the tail
- Where the platform and search facts come from

## Which groups weigh most
| Store | First | Then |
|---|---|---|
| Under 100 products | A, D, E | H, I |
| Thousands of products | B, C, F | A, text patterns |
| Sells other makers' brands | D, J | C, G |
| Makes its own | D, J | E, H |
| One off or used items | A, F | E |
| Marketplace | K, C | F, D |

## A. Tree and categories
- [ ] **A1 Each category is a search.** Fault. "Our favourites". Fix. The words buyers use, or take it out of the index.
- [ ] **A2 No twins.** Read all names in one list. Fault. "Jackets" and "Coats and jackets". Fix. Merge, redirect the weaker.
- [ ] **A3 Enough to choose from.** Fault. Two items. Fix. A filter on the parent.
- [ ] **A4 Not too much.** Fault. 900 items with no way to narrow. Fix. Sub categories by how people choose.
- [ ] **A5 The products belong.** Look at the first 24. Fault. Socks in "Running shoes". Fix. Correct the tags or the rule that fills it.
- [ ] **A6 Best items are on top.** Fault. Sold out or oldest first. Fix. Change the default order.
- [ ] **A7 Text helps to choose.** Read it without the name. Fault. It fits any category. Fix. Three differences that matter and who each suits.
- [ ] **A8 The text agrees with the range.** Fault. It praises a brand that is no longer sold. Fix. Update with the range.
- [ ] **A9 Empty categories.** Fault. Open to search with nothing in them. Fix. Hide and noindex until filled, or redirect if closed for good.
- [ ] **A10 Names on cards are readable.** Fault. Cut at twenty letters, so six cards look the same. Fix. Put the difference first or allow two lines.

## B. Filters and sorting
- [ ] **B1 Every parameter has a decision.** Fault. One nobody can explain. Fix. Add a row to the filter table.
- [ ] **B2 Filters people search for have a page.** Fault. "Waterproof hiking boots" has demand and only a parameter. Fix. A clean address with its own heading and title.
- [ ] **B3 Those pages are more than a filtered list.** Fault. The parent's title and text. Fix. Own title, heading and two useful lines.
- [ ] **B4 The rest cannot multiply.** Count indexed addresses with two filters. Fault. Any number that grows. Fix. noindex, and no crawlable links to them.
- [ ] **B5 No block and noindex together.** Fault. Both on one address. Fix. Let the noindex be read first.
- [ ] **B6 Values are clean.** Fault. "Navy", "navy blue" and "Dark navy" as three. Fix. Join them in the data.
- [ ] **B7 Values work.** Apply five. Fault. A size with no items, or items without that size. Fix. Correct the attributes.
- [ ] **B8 Order of choice does not matter.** Fault. Two addresses for one pair. Fix. A fixed order.
- [ ] **B9 Clearing works.** Fault. The back button loses the list. Fix. Report as a finding for conversion.

## C. Product addresses and variants
- [ ] **C1 One address in all links.** Open one product from a category, the search and the home page. Fault. Different addresses. Fix. Change the link in the template, not only the canonical.
- [ ] **C2 Canonical names that address.** Fault. It holds a variant or a collection. Fix. The clean one.
- [ ] **C3 Sitemap and feed use it too.** Fault. Another form. Fix. One source for all.
- [ ] **C4 Variants follow a rule.** Fault. Some colours have pages, some do not, and nobody knows why. Fix. The table in step 5, by demand.
- [ ] **C5 A variant page is about the variant.** Fault. The title and picture of another colour. Fix. Own title, picture, text line.
- [ ] **C6 The same item is not listed twice.** Search for one maker's number. Fault. Two products. Fix. Merge, keep the one with reviews and links, redirect.
- [ ] **C7 Bundles.** Fault. A bundle competes for the single item's search. Fix. Name what makes it a bundle, link both ways.
- [ ] **C8 The address survives a rename.** Fault. A changed name breaks the link. Fix. Keep the address, or redirect at once.

## D. Product text and facts
- [ ] **D1 It is your text.** Search a sentence in quotes. Fault. Forty shops have it. Fix. Rewrite the best sellers first.
- [ ] **D2 The first two lines say what it is and for whom.** Fault. A mood. Fix. Type, use, main difference.
- [ ] **D3 A benefit has a reason.** Fault. "Superior comfort". Fix. "Wider at the toes than the last model, 104 mm in size 42", from the maker's sheet.
- [ ] **D4 Facts agree in all places.** Title, short text, table, picture, markup, feed. Fault. Two weights. Fix. The maker's document, then one field for all.
- [ ] **D5 Units suit the country.** Fault. Inches only in a metric country. Fix. Both.
- [ ] **D6 Nothing from another product.** Read best sellers to the end. Fault. "This kettle" on a toaster. Fix. Correct, and look at what else was copied that day.
- [ ] **D7 Claims about health, safety or nature.** Fault. "Kills all germs", "eco friendly" with no proof. Fix. The test and its name, or cut it.
- [ ] **D8 What it does not do.** Fault. Buyers return it for one known reason and the page is silent. Fix. Say it. Ask the returns team for the reason.
- [ ] **D9 Tabs were opened.** Fault. Size, care and delivery tabs were never read, and hold old text. Fix. Read all of them.
- [ ] **D10 Compatibility is a list.** Fault. "Fits most models". Fix. Name them.
- [ ] **D11 Papers are there.** Manual, safety sheet, energy label where the law asks for one. Fault. Missing. Fix. Ask the maker, and let the owner confirm the law.

## E. Pictures and reviews
- [ ] **E1 The picture shows this item.** Fault. The sister model or another colour. Fix. Replace.
- [ ] **E2 Scale and detail.** Fault. One picture on white. Fix. In a hand, in a room, the part people ask about.
- [ ] **E3 Text in pictures is also on the page.** Fault. Sizes only in a graphic. Fix. A table.
- [ ] **E4 Reviews belong to the item.** Fault. Reviews of the old model, or of the shop. Fix. Label or remove.
- [ ] **E5 Bad ones are visible.** Fault. Nothing under four stars. Fix. Show them, and answer them.
- [ ] **E6 Reviews teach you something.** Read the last thirty. Fault. The same complaint in ten, and the page does not mention it. Fix. Add the answer to the text.
- [ ] **E7 Reviews are in the HTML.** Fault. A frame from another service. Fix. Print them, or a selection, on the page.

## F. Stock and the life of a product
- [ ] **F1 Sold out for now.** Fault. The page is gone or says nothing about when. Fix. Live, true state, alert, alternatives.
- [ ] **F2 Dropped for good.** Fault. "No longer available" for years. Fix. The table in step 8.
- [ ] **F3 Replaced by a new model.** Fault. Both live, the old one ranks. Fix. A line on top that points to the new one, then redirect when the old has no use.
- [ ] **F4 Seasonal.** Fault. Deleted in January, made anew in October. Fix. One address all year.
- [ ] **F5 New arrivals can be found.** Fault. Reached only through page 12. Fix. A place on the category or home for the first weeks.
- [ ] **F6 Pre order.** Fault. In stock in the markup. Fix. The true state with a date.
- [ ] **F7 Sold one off items.** Fault. Thousands of dead pages. Fix. A set time as "sold" with similar items, then 410 or a redirect to the category.

## G. Page, markup and feed
- [ ] **G1 Ten items agree on all fields.** Fault. Any difference. Fix. Find which of the three is not fed from the database.
- [ ] **G2 Sale begins and ends together.** Test one. Fault. The feed lags. Fix. Update more often or by the shop's direct link.
- [ ] **G3 Codes are real.** Fault. The shop's own number as a barcode. Fix. The code on the box.
- [ ] **G4 Feed titles name the item.** Fault. "Classic". Fix. Brand, model, type, main attribute.
- [ ] **G5 Rejected items are read.** Fault. A list nobody opened for months. Fix. Group by reason, fix the largest.
- [ ] **G6 The landing page opens the item in the feed.** Fault. Another colour or size is chosen. Fix. The address that opens the variant.

## H. Search, menu and links
- [ ] **H1 The shop's search finds ten best sellers.** By name, by a misspelling, by number. Fault. Nothing. Fix. Synonyms, and a list of words with no result.
- [ ] **H2 Searches with no result were read.** Fault. Nobody has. Fix. They show missing names, missing stock and missing categories.
- [ ] **H3 The menu follows money.** Fault. The third best category is four clicks down. Fix. Move it up.
- [ ] **H4 Every product has a way in.** Fault. In the sitemap, in no category. Fix. Assign it.
- [ ] **H5 Accessories meet their product.** Fault. No link either way. Fix. "Fits this model" on both.
- [ ] **H6 Breadcrumb is one path.** Fault. It changes. Fix. A main category for each item.

## I. Basket and trust
- [ ] **I1 Delivery cost is known before the basket.** Fault. A surprise. Fix. A line by the button.
- [ ] **I2 Who the seller is.** Fault. No name, address or phone. Fix. Contact page and footer.
- [ ] **I3 Returns in plain words.** Fault. A wall of law. Fix. Days, who pays, how, then the full text.
- [ ] **I4 Payment signs are true.** Fault. A logo for a method that is not offered. Fix. Remove.
- [ ] **I5 No false hurry.** Watch a timer twice. Fault. It starts again. Fix. Remove. It is a legal risk too.
- [ ] **I6 Boxes are not ticked beforehand.** Fault. Insurance or mail already chosen. Fix. Report it, and let the owner check the law.

## J. Brand, guide and sale pages
- [ ] **J1 Brand pages say why buy it here.** Fault. The maker's history. Fix. What you stock, what suits whom, service and parts.
- [ ] **J2 Guides lead to the shelf.** Fault. A guide with no link to a category. Fix. At the point of each choice.
- [ ] **J3 Guides do not take the category's search.** Fault. Both swap places. Fix. See `internal-linking` and `topical-map`.
- [ ] **J4 One sale page, one address.** Fault. A new one each year. Fix. Keep it, change the content, say when the next one is when it is over.
- [ ] **J5 Comparison is fair.** Fault. Your own item wins every line. Fix. Say who should buy the other.
- [ ] **J6 Vouchers.** Fault. Other sites rank for your name plus "code". Fix. One honest page with what exists now.

## K. Several countries or sellers
- [ ] **K1 Price, currency and delivery match the country.** Fault. Mixed. Fix. Each market from its own table.
- [ ] **K2 An item not sold there.** Fault. A 200 page with no way to buy. Fix. Hide it in that market, and drop it from that market's sitemap.
- [ ] **K3 Same item, many sellers.** Fault. A page for each. Fix. One page, offers on it.
- [ ] **K4 Seller text is checked.** Fault. Copied or false claims under your name. Fix. Rules for sellers, and a review of new listings.
- [ ] **K5 Your items on other marketplaces.** Fault. The same text there ranks above you. Fix. Other text there, the full one here.

## L. Platform leftovers
- [ ] **L1 Tag, vendor, type and attribute pages.** Fault. Made by the platform, thin and open. Fix. Close, or keep the few with demand.
- [ ] **L2 "All products".** Fault. Competes with real categories. Fix. noindex, keep links followed.
- [ ] **L3 Test products.** Search for "test", "copy" and "sample". Fault. Live. Fix. Hide after a yes.
- [ ] **L4 Apps that were removed.** Fault. Old code, empty boxes, dead scripts. Fix. List them for the developer.
- [ ] **L5 Default text.** "Default title", "Add description here". Fault. Any. Fix. Remove.

## How to pick the sample
Ten best sellers, ten chosen blind from the middle, five sold out, five dropped, five with variants, three bundles, two on sale and the newest three. Five categories by revenue, two small ones, one brand page. When three of one kind fail alike, stop and call it a template fault.

## How to rewrite supplier text
1. Take the facts from the maker's document, not from the supplier's prose.
2. Ask the person who packs or repairs it what people get wrong.
3. Read the reviews and returns for this item and mark the words that repeat.
4. Write in this order. What it is and for whom, the one difference that matters, how it is used, what it does not do, what is in the box.
5. Compare with two sister items. If the first lines could be swapped, start again.
6. Let someone who knows the item read it before it goes live.

## How to decide on a filter value
Ask four things for each value, not for each filter. Do people type it together with the category name? Are there enough items, today and next season? Would you write two lines about it that are not true of the parent? Will it still exist next year? Four times yes, a page. A no to the first, never a page. A no to one of the others, keep it as a filter and look again later.

## How to test stock rules
On a staging copy or a test item set the stock to zero, then to "coming back", then to dropped. After each step look at the page, the category, the shop's search, the markup, the feed and the sitemap. Write six short lines per state. Most stores handle the page and forget two of the other five.

## Text patterns for the tail
Use real attributes only, and leave a sentence out when its field is empty.
```
[Type] by [brand] for [use from the attribute]. [Main measure with unit].
[Material] with [feature that differs from the sister item].
Fits [models]. In the box [contents].
```
Read twenty results side by side. If more than a few open with the same five words, vary the first sentence by type of product. Pages with nothing beyond the name stay plain. Do not fill them with adjectives.

## Where the platform and search facts come from
Read on 26 December 2026.

| Fact | Source |
|---|---|
| Same product at a collection address | [Shopify, `within` filter](https://shopify.dev/docs/api/liquid/filters/within) |
| Hiding a page or product | [Shopify Help](https://help.shopify.com/en/manual/promoting-marketing/seo/hide-a-page-from-search-engines) |
| robots.txt can be edited | [Shopify Help](https://help.shopify.com/en/manual/promoting-marketing/seo/editing-robots-txt) |
| Sitemap is automatic | [Shopify Help](https://help.shopify.com/en/manual/promoting-marketing/seo/find-site-map) |
| Category, tag and attribute addresses | [WooCommerce permalinks](https://woocommerce.com/document/permalinks/) |
| Layered navigation | [Adobe Commerce](https://experienceleague.adobe.com/en/docs/commerce-admin/catalog/catalog/navigation/navigation-layered) |
| Filters and robots.txt | [Google, faceted navigation](https://developers.google.com/search/docs/crawling-indexing/crawling-managing-faceted-navigation) |
| Page two is not canonical to page one | [Google, pagination](https://developers.google.com/search/docs/specialty/ecommerce/pagination-and-incremental-page-loading) |
| Price must match page and checkout | [Merchant Center Help, price](https://support.google.com/merchants/answer/6324371) |
