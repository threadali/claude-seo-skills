# Country and language checks

SKILL.md holds the choices, the tag rules and how to judge the setup. This file holds the lines to tick on the live versions and in the text, and the techniques behind them. Test each line on every version, not only on the one you can read. A fail carries the address, the version and the exact words.

## Contents
- Which groups to run
- A Before a new market, B Addresses, C The tags on the page
- D Tags across the set, E Switcher and redirects, F Words
- G Local facts, H Copy behind the page, I Links and lists
- J The version that shows, K Lines by type of site, L Upkeep
- How to check a version you cannot read
- How to find the words people use in another language
- How to test ten sets by hand
- How to brief and check a translator
- How to make two versions in one language truly different
- How to close or merge a version
- Questions for the owner, by market
- Where the search engine facts come from

## Which groups to run
| Job | Groups |
|---|---|
| Planning the first new market | A, B, F, G |
| "Check our hreflang" | C, D, then L |
| Wrong version ranks | J first, then what it points to |
| New version ready to launch | B to I |
| Full check | All |

## A. Before a new market
- [ ] **A1 Someone there wants it.** Read impressions by country in Search Console. Fault. "We feel there is demand". Fix. Numbers, or a small test of ten pages.
- [ ] **A2 You can serve them.** Ask about delivery, billing, support and returns. Fault. The page sells what cannot be sent. Fix. Settle that first, or a page that says what is possible.
- [ ] **A3 Someone answers in the language.** Fault. A local form that nobody can read. Fix. Name the person and the hours.
- [ ] **A4 Local results were read.** Five main searches. Fault. The home plan is copied. Fix. Note who ranks and with what kind of page.
- [ ] **A5 The brand name works there.** Ask a native. Fault. It is hard to say, means something else or is another firm. Fix. The owner decides before any page is built.
- [ ] **A6 The first set is complete.** Fault. Forty articles and no contact page. Fix. Home, main offers, price, delivery, contact, policies.
- [ ] **A7 Upkeep is paid for.** Fault. Money for translation, none for next year. Fix. Fewer pages, kept true.

## B. Addresses
- [ ] **B1 One address for each version.** Open the page, change the language, look at the bar. Fault. The address stays the same. Fix. An address for each.
- [ ] **B2 One pattern.** Fault. `/de/`, `/france/` and `es.` on one site. Fix. Choose one. If live pages must move, use `site-migration`.
- [ ] **B3 The home of each version has an address of its own.** Fault. `/` changes with the visitor. Fix. `/en/` or a fixed home version.
- [ ] **B4 Slugs are readable there.** Fault. English words in a Spanish address, or letters turned into codes nobody can read. Fix. Local words for new pages. Do not rename good old ones for this alone.
- [ ] **B5 No copy with and without the folder.** Try `/pricing/` and `/en/pricing/`. Fault. Both answer 200 with the same page. Fix. Redirect one to the other.
- [ ] **B6 Each version returns 200 to everyone.** Fault. The German page answers with a redirect outside Germany. Fix. Group E.
- [ ] **B7 Old country domains.** Type each one. Fault. A forgotten copy, or a parked page. Fix. Redirect page by page to the right version.

## C. The tags on the page
- [ ] **C1 They are in the code as delivered.** Look at the source, not only the inspector. Fault. A script adds them later. Fix. Print them on the server.
- [ ] **C2 They stand in the head.** Fault. In the body, after a stray element. Fix. Move them up.
- [ ] **C3 The page names itself.** Fault. Only the others are listed. Fix. Add itself.
- [ ] **C4 Codes are valid.** Run the script. Fault. `en-uk`, a lone country, an underscore. Fix. The table in step 6.
- [ ] **C5 The code fits the page.** Read the first paragraph. Fault. `es-mx` on a page with prices in euros. Fix. The code follows the content.
- [ ] **C6 Addresses are full and final.** Click three. Fault. A redirect, an error, or a test host. Fix. The address that answers 200.
- [ ] **C7 The canonical names the page itself.** Fault. All versions name the English one. Fix. Self canonical in every version.
- [ ] **C8 Both agree on the address.** Fault. The canonical ends with a slash and the hreflang does not. Fix. One form everywhere.
- [ ] **C9 One source.** Fault. The head says four versions, the sitemap three. Fix. Keep one, remove the other.
- [ ] **C10 `lang` on the page.** Fault. `en` on all. Fix. The language of the text, which also tells screen readers how to speak it.

## D. Tags across the set
- [ ] **D1 Each points back.** Fault. A new version lists the old ones, and they were never updated. Fix. Build all sets from one table.
- [ ] **D2 The pages are true equals.** Open two side by side. Fault. A product tied to a category, or an article to the home page. Fix. Only the same page in another version.
- [ ] **D3 Missing versions are left out.** Fault. The set points to a home page or an empty page. Fix. A smaller set.
- [ ] **D4 One page for each code.** Fault. Two addresses for `de`. Fix. Choose one.
- [ ] **D5 `x-default` goes somewhere useful.** Open it. Fault. An error, or a version nobody outside can use. Fix. The chooser, or the version most strangers can read.
- [ ] **D6 Lists beyond page one.** Look at `?page=2` and a filtered list. Fault. They carry the set of page one. Fix. Their own set, or none.
- [ ] **D7 Pages out of the index.** Fault. A noindex page sits in a set. Fix. Take it out of the set.
- [ ] **D8 All domains take part.** Fault. The set stops at the edge of one domain. Fix. Same table, all domains.

## E. Switcher and redirects
- [ ] **E1 It leads to the same page.** Click it on a deep page. Fault. You land on the home page. Fix. The equal page, or a clear note that it does not exist there.
- [ ] **E2 It is made of links.** Fault. A form or a script with no address. Fix. Plain links.
- [ ] **E3 It can be found.** Give a stranger ten seconds. Fault. Hidden in the footer in grey. Fix. Header, and in the phone menu.
- [ ] **E4 Names in their own language.** Fault. "German" for Germans, or a flag alone. Fix. "Deutsch". Add the country when price differs.
- [ ] **E5 No forced redirect.** Open a foreign version from home. Fault. You are thrown back. Fix. A banner that suggests, and can be closed.
- [ ] **E6 The choice is kept.** Fault. Asked on every page. Fix. Remember it.
- [ ] **E7 The banner does not cover the page.** On a phone. Fault. It fills the screen. Fix. A strip.
- [ ] **E8 The cache keeps versions apart.** Ask somebody in another country for the same address. Fault. They see your version. Fix. The host must not store one answer for all.

## F. Words
A native reads these, not a tool.
- [ ] **F1 The main phrase is what people type.** Fault. A dictionary word. Fix. The method below.
- [ ] **F2 It sounds written there.** Fault. Correct words, foreign order. Fix. Rewrite the sentence, do not mend it.
- [ ] **F3 One way of address.** Formal or friendly "you". Fault. Both on one page. Fix. Choose for the whole version and write it down.
- [ ] **F4 One word for each thing.** Fault. Three names for the same product. Fix. A word list that all translators use.
- [ ] **F5 Nothing was left behind.** Look at buttons, errors, dates, captions and the cookie notice. Fault. English scraps. Fix. Add them to the translation files.
- [ ] **F6 Longer words fit.** Look at menus and buttons on a phone. Fault. Cut words. Fix. A shorter word or a wider button.
- [ ] **F7 Jokes and sayings.** Fault. Word for word. Fix. Say it plainly.
- [ ] **F8 Names of places and people.** Fault. Translated by a machine. Fix. The local form.
- [ ] **F9 Right to left scripts.** Open a page with a table and a form. Fault. Arrows, numbers or columns the wrong way. Fix. The layout must turn as well.

## G. Local facts
- [ ] **G1 Price and currency agree.** Page, basket, structured data. Fault. A pound sign with a dollar price. Fix. One source for each market.
- [ ] **G2 Tax is shown as people there expect.** Fault. The home custom. Fix. Ask the owner's accountant, and say it beside the price.
- [ ] **G3 Delivery time and cost are true for that place.** Fault. "Next day" copied from home. Fix. The real one, or a range.
- [ ] **G4 Returns address and rules.** Fault. The home address, with the cost unsaid. Fix. The owner states it.
- [ ] **G5 Phone.** Fault. A number that cannot be dialled from there. Fix. The international form, with hours in local time.
- [ ] **G6 Dates.** Fault. 04/05 read two ways. Fix. Month in letters.
- [ ] **G7 Sizes and units.** Fault. US shoe sizes in Europe. Fix. Local size first.
- [ ] **G8 Proof.** Fault. Reviews and clients unknown there. Fix. Local ones, or say where they are from.
- [ ] **G9 Holidays and seasons.** Fault. A winter sale in the southern summer. Fix. A calendar for each market.
- [ ] **G10 Legal texts.** Fault. Translated terms with no local reader. Fix. Mark as open until a professional has read them.
- [ ] **G11 No office that does not exist.** Fault. A local address that is only a mail box, shown as an office. Fix. Say what it is.

## H. Copy behind the page
- [ ] **H1 Titles and descriptions.** Read as a list for each version. Fault. English, or the wrong country. Fix. Written new.
- [ ] **H2 Alt text and captions.** Fault. Left in the first language. Fix. In the translation file.
- [ ] **H3 Structured data.** Fault. Home currency, home phone. Fix. From the local fields.
- [ ] **H4 Words in pictures.** Fault. An English chart on a French page. Fix. A local picture, or the facts in text.
- [ ] **H5 Files.** Fault. A link to the English manual with no hint. Fix. Local file, or "in English" beside the link.
- [ ] **H6 Mails and thank you pages.** Ask to see them. Fault. The order mail is in another language. Fix. Same version throughout.
- [ ] **H7 Site search.** Type a local word with accents, and without. Fault. Nothing found. Fix. Report with the words used.
- [ ] **H8 Share text and image.** Fault. English on all. Fix. For each version.

## I. Links and lists
- [ ] **I1 Links stay inside the version.** Click ten in the text. Fault. The German article links to English products. Fix. The local page, or no link.
- [ ] **I2 Breadcrumbs and menu.** Fault. A step leads to another language. Fix. Local parents.
- [ ] **I3 Each version has its sitemap or its part of one.** Fault. Only the first language is listed. Fix. List all.
- [ ] **I4 No orphans.** Fault. Translated pages reached only by the switcher. Fix. Links inside the version.
- [ ] **I5 Local sites link to it.** Fault. All links go to the first version. Fix. Partners, dealers and press in that country link to theirs.
- [ ] **I6 Empty lists.** Fault. A category with no local products. Fix. Leave it out until there are some.

## J. The version that shows
- [ ] **J1 The complaint was seen by you.** Repeat it with the country set and signed out. Fault. Only a screenshot from a traveller. Fix. Reproduce it first.
- [ ] **J2 Share of clicks on the right version.** Filter by country in Search Console, then by page. Fault. Under the mark in step 10. Fix. Go down the table there in order.
- [ ] **J3 The chosen canonical.** Inspect the local page. Fault. Another version is named. Fix. More that is truly local, then ask for a new look.
- [ ] **J4 The local page is in the index.** Fault. Not known at all. Fix. Links and sitemap before anything about hreflang.
- [ ] **J5 The search itself is foreign.** Fault. A fault is reported for an English search in Spain. Fix. None. The English page is right.
- [ ] **J6 One page or all.** Test five. Fault. A rule made from one page. Fix. If one, mend the page. If all, mend the template.

## K. Lines by type of site
- [ ] **K1 Shop. Items sold in some markets only.** Fault. A local page for an item that cannot be ordered. Fix. No page, and no place in the set.
- [ ] **K2 Shop. Feeds.** Fault. The feed of one country leads to the page of another. Fix. Match country, currency and page.
- [ ] **K3 Software.** Fault. The page is local, the product is not. Fix. Say which languages the product speaks.
- [ ] **K4 Publisher.** Fault. Everything is translated. Fix. Only stories that matter there, and local ones.
- [ ] **K5 Services.** Fault. A promise to work in a country where a licence is needed. Fix. The owner confirms it in writing.
- [ ] **K6 Travel.** Fault. The page sells the trip from the home airport. Fix. Start from theirs.
- [ ] **K7 One country, several languages.** Fault. Different facts on the two versions. Fix. Facts from one place, words from two.

## L. Upkeep
- [ ] **L1 One table of versions.** Fault. Nobody knows which pages exist where. Fix. The version map, kept by a named person.
- [ ] **L2 Changes travel.** Change a price in the first version and look at the others after a day. Fault. Old price. Fix. A flag on "source changed".
- [ ] **L3 New pages join the set.** Fault. The set is made by hand and forgotten. Fix. Made by code from the table.
- [ ] **L4 Pages that go, go everywhere.** Fault. Deleted in one version, still named by the others. Fix. The same table.
- [ ] **L5 A crawl each quarter.** Fault. Checked once at launch. Fix. The script on a fresh export.

## How to check a version you cannot read
You can find much without the language, as long as you do not judge the wording.
1. Compare its shape with the version you know. Missing blocks, tables or questions stand out.
2. Compare all numbers. Prices, sizes, phones, dates and percentages can be read in any language.
3. Look for words from the first language that were left in place.
4. Search the page for the brand and product names. They should be spelt the same.
5. Send five sentences to a native with one question. "Would you have written it like this?" Choose the title, the first paragraph, a button, an error text and a promise.

Write "wording not checked" for the rest. A machine translation back into your language hides bad style, so never use it as proof that the text is good.

## How to find the words people use in another language
1. Describe the thing in two sentences to a native buyer and ask what they would type.
2. Type that into the search box with the country set, and note the suggestions.
3. Read the titles of the first ten results. The word that most local sellers use is the likely winner.
4. Look at the picture results. If they show another object, the word is wrong.
5. See what local shops and forums call it. Shops use the trade word, forums the everyday one.
6. Only then ask a tool for numbers.

Write the result as a small table. The thing, the dictionary word, the word people use, and where you saw it.

## How to test ten sets by hand
Pick the home page, two categories, two products or services, two articles, one page made this month, one page that exists in only some markets, and one second page of a list. For each one do this.
1. Open the source and copy the set.
2. Open each address in the set. Note the status and where you end.
3. Look in that page for the way back.
4. Read the canonical of each.

One bad set in ten is normally a page fault. The same fault in three sets is the template. Two different faults on the newest page usually mean the set is made by hand.

## How to brief and check a translator
Give them the goal of the page, the reader, the main phrase you found, the word list, the form of address, and what must not change (numbers, names, claims). Say which parts they may rewrite freely. Titles, first lines and buttons should be.

Then check. Numbers against the source. The main phrase in the title and the first lines, in a natural form. Links go to local pages. Nothing was added that the owner has not confirmed. Last, a second native reads it aloud. Where they stumble, it is rewritten.

## How to make two versions in one language truly different
Changing the currency is rarely enough. Work down this list and stop when a buyer would notice which country the page is for within ten seconds.
1. Price, tax, delivery and returns in a block near the top.
2. The local word for the thing, in title and text.
3. The range. Leave out what is not sold there.
4. Local proof, one review or one customer.
5. Rules, plugs, sizes or seasons that differ.
6. A question that only buyers there ask.

If you cannot fill three of the six, one version for both is normally the better answer. Three is a starting value.

## How to close or merge a version
Closing takes a clear yes from the owner. Save a copy of the pages and their numbers first. Redirect each page to its equal in the version that stays, not to the home page. Take the closed version out of every set, the sitemap and the switcher on the same day. Tell visitors on arrival, in their language, what has changed and whether you still deliver. Keep the redirects.

## Questions for the owner, by market
1. What can be ordered here, and what cannot?
2. Who answers, in which language, at which hours?
3. What does delivery cost, and how long does it take?
4. Which price is right, and does it include tax?
5. Who reads our texts before they go live?
6. Who is our local rival?
7. What did the last unhappy customer from here complain about?

## Where the search engine facts come from
Read on 26 December 2026.

| Fact | Source |
|---|---|
| Codes, return links, full set, script codes, `x-default`, three places for the tags, no `es-419` | [Google, localized versions](https://developers.google.com/search/docs/specialty/international/localized-versions) |
| Structures compared, no forced redirects, language read from the text | [Google, multi regional sites](https://developers.google.com/search/docs/specialty/international/managing-multi-regional-sites) |
| Where Googlebot visits from | [Google, locale adaptive pages](https://developers.google.com/search/docs/specialty/international/locale-adaptive-pages) |
| Canonical in the same language | [Google, canonical URLs](https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls) |
