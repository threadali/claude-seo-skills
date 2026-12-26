# Product and category page checklists

## Product page
| Check | Good looks like | Counts as a fault | Fix |
|---|---|---|---|
| Name (H1) | Brand, model, type, main attribute | Internal code, or a string of keywords | Rename as buyers say it |
| Title tag | Name plus one reason (size, use, delivery) | Same pattern with nothing specific | Pattern with a real attribute |
| First screen on a phone | Photo, name, price, rating, stock, button | Pop-up or banner above them | Reorder |
| Price | Final price a visitor pays, tax rule clear | Appears only after choosing a variant | Show the lowest true price with "from" |
| Old price | Really charged before | Permanent "sale" | Remove |
| Stock | True, with a date if delayed | Button works, order fails | Connect to stock |
| Delivery | Cost and days before the basket | Only at checkout | Add a line by the button |
| Returns | Days, who pays, link to the policy | Differs from the policy page | One source |
| Description | Own words. Use, benefit with a reason, limits | Supplier text, or adjectives | Rewrite the best sellers |
| Who it is not for | One honest line | Missing | Add |
| Specifications | Table with units, complete, matching the maker | Contradicts the text or the box | Check with the source |
| What is in the box | Listed | Missing | Add |
| Sizing or fit | Chart in text, how to measure | Picture only | Make it a table |
| Compatibility | Named models | "Fits most" | List them |
| Photos | Front, back, detail, scale, in use, packaging | One supplier picture | Shoot the best sellers |
| Video | Shows size, sound or use | Autoplay with sound | Fix |
| Reviews | Real, dated, all scores | Only five stars, or shop reviews posing as product reviews | Show all, label the source |
| Questions | From support and reviews | Written for keywords | Replace |
| Warranty and support | Length and how to claim | "Warranty available" | Say it |
| Related items | Accessories that fit, close alternatives | Random | Set by attribute |
| Breadcrumb | One main path | Changes with the visit | Fix in the template |
| Structured data | Same values as the page | Always in stock | See `schema-markup` |

## Category page
| Check | Good looks like | Counts as a fault | Fix |
|---|---|---|---|
| Name | The words people search | "Collection 3", or a slogan | Rename, keep the URL if it ranks |
| Intro | One or two useful lines | Over about 60 words before products | Move it below |
| Products | Plain links, name, price, rating, stock | Loaded only by script | Render on the server |
| Order | Best sellers or best rated, in stock first | Sold out items on top | Change the sort |
| Filters | Match how people choose | Internal attributes, dead values | Remove or rename |
| Empty filter result | Offers close options | Blank page with 200 | Message plus links, noindex |
| Buying guide | Follows the filters, own knowledge | Same text with names swapped | Write for the top categories first |
| Links to siblings | Close categories, parent | None | Add |
| Pagination | Numbered links | Only endless scroll | Add links |

## Sold out page
1. Say it is sold out, and when it returns if known.
2. Offer an alert.
3. Show the nearest alternatives.
4. Keep the description, reviews and structured data, with the true stock value.
5. Move the item to the end of its category.
