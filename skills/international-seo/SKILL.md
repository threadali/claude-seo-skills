---
name: international-seo
description: Plan and check a site that serves several countries or languages so each visitor lands on the right version. Covers the choice between country domains, subdomains and subfolders, hreflang tags with correct language and region codes, x-default, return links, canonical conflicts, translation and localisation, and location based redirects. Use when asked about international SEO, multilingual or multi region SEO, hreflang tags or hreflang errors, the wrong country or language page ranking, expanding a site to a new country or language, or duplicate content across regional versions.
metadata:
  version: 2.0.0
---

# International SEO

The goal is simple. A searcher in each country sees the version of the page written for them, and no version competes with its twins. Most international problems are a wrong structure choice made early or hreflang that contradicts the canonicals.

**Source.** Built from the working method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)) on client sites.

## Ground rules
- **Changing structure on a live site is a migration.** Plan it with `site-migration`, and never as a side effect of adding a country.
- **Suggest, then wait.** The structure, the version map and any redirect rule need a clear yes.
- **Never invent** a local office, phone number, delivery promise, price or law. An empty local fact is a question for the owner.
- **Legal text is for a local professional.** Flag it. Do not translate terms, warnings or health claims and call them done.
- **Translations are drafts** until a native reader has approved them. Say who and when.
- **Do not lock people in.** Every visitor can reach every version.

## Where the facts come from
The live tags on each version for hreflang. Search Console filtered by country for who sees what. Native speakers and local results for wording. The owner for what is sold where. When the sitemap and the page head give different hreflang sets, that is a blocker. Pick one place and remove the other.

## Start with the case
| Case | Main work | Watch for |
|---|---|---|
| One language, several countries (US, UK, Australia) | Real local differences plus hreflang | Pages folded into one |
| Several languages, one country (Switzerland, Canada, Belgium) | A version for each language | Region codes used where language is enough |
| Many languages, same offer everywhere | Language versions with no region | Country folders with nothing local |
| Entering the first new country | A small complete set of pages | Translating the whole blog on day one |
| Wrong version ranks | Steps 4 and 5 | Canonicals, links, weak local page |
| Many country domains | hreflang across domains, shared rules | One forgotten domain |
| Marketplace or travel site with thousands of pages | Sitemap hreflang made by code | Versions that exist only for some items |

## Before you start (restate in four lines)
1. The countries and languages served today and planned.
2. What truly differs per market. Language, currency, products, prices, delivery, legal text.
3. The current structure.
4. Data you have. Crawl with hreflang, Search Console per version, traffic by country.

## Questions worth asking
1. In which countries can you deliver, bill and answer in the language? Default. Only those shown on the delivery or contact page.
2. Who can approve the local text? Default. Nobody yet, so text stays a draft.
3. Can the platform give each version its own URLs? Default. Checked on the live site.

## Checks along the way
`references/checks.md` holds the lines to tick in twelve groups, each with the fault and the fix, and a table of which groups fit which job. It also shows how to check a version you cannot read, how to find the words people use in another language, how to test ten sets by hand, how to brief a translator, how to make two versions in one language truly different, and how to close a version.

## The method

### Step 1. Decide what you target
| Target | Choose when | Code |
|---|---|---|
| Language | The offer is the same wherever it is spoken | `es` |
| Country and language | Price, currency, products, delivery or law differ | `es-mx` |
| Both | A general version plus special ones | `es` and `es-mx` |

Check demand first. Look at impressions by country in Search Console, then at local results for five main searches. Are local rivals there? Does the same type of page rank? A market with no demand, no delivery and no one to answer waits.

### Step 2. Choose the structure
| Structure | Example | Good for | Cost |
|---|---|---|---|
| Subfolder | `example.com/de/` | Most sites. One domain keeps all its authority | Weakest country signal of the three, still enough for most |
| Subdomain | `de.example.com` | Separate teams or platforms per market | Authority is shared less well, more setup |
| Country domain | `example.de` | A strong local brand with budget for each market | Each domain earns its links from zero |
| Parameter | `example.com?lang=de` | Nothing | Hard to target and easy to break. Avoid |

The words on authority in this table come from practice. Google's own comparison speaks of clear targeting, setup and cost, says a country domain targets one country only, and advises against parameters.

For most businesses the answer is subfolders. Choose country domains only when each market has its own budget, team and links, or when law or custom demands it. Whatever you choose, use one pattern for every market.

### Step 3. Give every version its own URL
No versions switched by cookie, IP address, browser language or script on one URL. Googlebot usually visits from the United States and sends no language preference, so it could see only one version. Translate the slug where the script allows it, and keep one naming rule.

### Step 4. Localise, do not only translate
Run `keyword-research` again in each language. Do not translate the list. Then go through the page.

| Element | Local means |
|---|---|
| Main search | What people there type, not the dictionary word |
| Title and H1 | Written new, right length in that language |
| Price | Local currency, tax shown as custom requires, rounded naturally |
| Units, dates, sizes | Local system, no conversions in brackets everywhere |
| Examples and pictures | Known there |
| Proof | Local customers, local reviews |
| Delivery, returns, payment | True for that country |
| Contact | Hours in local time, in the language |
| Links | To pages in the same version |
| Alt text, structured data, emails, error texts | Same language as the page |

| Text source | Use for |
|---|---|
| Native writer from a brief | Money pages |
| Machine draft, edited by a native | Articles, product text |
| Machine draft, unread | Not for pages you want indexed |

### Step 5. Write the hreflang set
```html
<link rel="alternate" hreflang="en-gb" href="https://example.com/uk/pricing/" />
<link rel="alternate" hreflang="en-us" href="https://example.com/us/pricing/" />
<link rel="alternate" hreflang="de" href="https://example.com/de/preise/" />
<link rel="alternate" hreflang="x-default" href="https://example.com/pricing/" />
```
- The language code comes first and is required. The region code is optional and comes second. A region alone is invalid.
- Use the two letter language code and the two letter country code. The United Kingdom is `gb`, not `uk`. There is no code for a continent, so `en-eu` has no effect, and Google does not support `es-419` for Latin America. Use plain `es` there, or one code for each country.
- Every page in the set carries the full set, itself included. If a full set is too hard to keep, Google still reads the pairs that point at each other, so link each version both ways with the main one first.
- Links are returned. If the English page points to the German page, the German page points back, or both links are ignored.
- `x-default` names the page for everyone the set does not cover, often a language chooser or the global version.
- Use full URLs with the protocol, pointing at the final address, never at a redirect.
- A page's canonical points to itself. Google asks for a canonical in the same language. One that points to another language version asks search engines to show that one in place of this one, which works against the hreflang.

Choose one place and use it for every page.

| Place | Good for |
|---|---|
| HTML head | Up to roughly ten versions |
| XML sitemap | Large sites, many versions, no head access |
| HTTP header | PDF and other files |

Only pages that are true equals go in one set. A page that exists in two of five markets has a set of two. Do not point the missing three at the home page.

### Step 6. Check the set
```
python scripts/check_hreflang.py hreflang.csv
```

| Fault | Effect | Fix |
|---|---|---|
| Invalid code (`en-uk`, `eu`, `at` alone, `es-419`) | The wrong part or the whole tag is ignored | `en-gb`, a language, `de-at`, `es` |
| No return link | Pair ignored | Same full set on both |
| Target redirects, 404, noindex | Pair ignored | Final live address |
| Canonical to another language | This version drops out | Self canonical |
| No self reference | Set incomplete | Add it |
| Relative address | Not allowed, the full address is required | Full https address |
| Two sets that disagree | Unclear | Keep one |

Test ten page groups by hand, across templates and in both directions.

### Step 7. Replace forced redirects with a suggestion
A banner in the visitor's language offers the local version and remembers the choice. The switcher is made of plain links to the same page in the other version, not to its home page. Name languages in their own language (Deutsch, Español). A flag is a country, not a language.

### Step 8. Link each version together
Menu, breadcrumbs and body links stay inside the version. The switcher links across. Each version needs links from other sites in its country, since nothing in Google's documentation says hreflang passes strength.

### Step 9. Roll out in order
1. One market, 10 to 30 pages that make a full visit possible (home, main products, delivery, contact, policies).
2. Check indexing, hreflang and first leads after four to eight weeks.
3. More pages for that market where demand shows. Translate what that market needs, not everything.
4. The next market.

### Step 10. Measure for each market
Clicks by country against the version that received them. The key number is the share of a country's clicks that land on its own version, ideally over 90 percent for main pages.

| Wrong version shows because | Test | Fix |
|---|---|---|
| hreflang fault | Step 6 | Repair the set |
| Local page not indexed | URL Inspection, chosen canonical | Real differences, internal links |
| Folded in as a copy | Canonical chosen by Google is the twin | More local content. Prices alone may not be enough |
| Local page much weaker | Links and content | Improve it |
| Search is in the other language | Read the query | Nothing. That is right |

## Judgement calls
| Situation | Do this |
|---|---|
| Two countries, one language, same offer | One version, unless you can show real differences from the list in the checks file |
| The owner wants country domains for prestige | Say what each will cost in links and upkeep. Subfolders unless each market has its own team |
| Some pages exist in one market only | They stay out of the sets. No stand in page |
| Machine text is already live on thousands of pages | Keep what gets visits and have a native edit it. Ask before the rest is taken out of the index |
| The local page is right and the English one still shows | Read the search first. If it was typed in English, leave it |
| No native reader can be found | Do not launch that language. Offer one page with contact in English, and say so on it |
| Prices differ by market and the owner wants that hidden | Do not hide it by locking visitors in. Say on the page which country the price is for |
| Tags cannot be placed in the head | Use the sitemap, for all pages, and nothing in the head |

## Judge the setup
Say in words how each part stands, with the evidence.
1. Each version has its own indexable URL, on one pattern.
2. hreflang is valid, returned and agrees with the canonicals in every sampled set.
3. The money pages are localised and a native has approved the text.
4. Price, delivery and contact are true and complete.
5. Nobody is forced to a version, and the switcher works.
6. Results are measured by market.

A canonical that points across languages, or a forced redirect that hides versions from crawlers, comes before everything else, however good the rest is.

## Places a quick pass misses
- Page two of lists, filters and out of stock items, where sets often break.
- Mobile menus that link to another language.
- Titles translated, descriptions left in English.
- `lang` attribute still `en` on every version.
- Text in pictures, PDFs and videos.
- Cookie banners and chat in the wrong language.
- A CDN that caches one country's version for all.
- Structured data with the wrong currency.
- App store and map links to the wrong country.
- Old country domains that still answer 200.

## Output
Save as `seo/international-<domain>-<date>.md`, with the version map as `seo/version-map.csv`. The advice is short bullets. The map and findings are tables.
1. The structure recommendation with the reason, in three sentences.
2. Version map. One row for each page group, one column for each market, status (live, draft, missing).
3. The hreflang set for one page of each template, ready to paste.
4. Findings. Error, example URLs, count, fix, priority, effort, expected effect.
5. Localisation sheet for the main pages, with who approves.
6. Rollout order.
7. Not checked, then limits.

## Done means
- Each version has its own URL that returns 200, is indexable and names itself as canonical.
- Every sampled set is complete, valid and returned.
- Main searches were checked in local results, not translated.
- A native reader approved the money pages, by name.
- A visitor and a crawler can reach every version from anywhere.
- Groups in `references/checks.md` that fit the job and were not checked are named.
- Each market has its own numbers and a date to look again.

## Rules that matter
- Do not sell hreflang as a ranking gain. Its documented job is to help search show the right version.
- Two versions in one language with nearly the same text need real local differences, or one will be folded into the other.
- Do not create a market folder with nothing local in it.
- Make the visible text plainly one language, menus included. Google reads the language from the text and not from `lang` or the URL. Set `lang` all the same, for screen readers and other tools.

## Script
`scripts/check_hreflang.py` checks an export of hreflang tags (page, hreflang value, href). It finds invalid codes such as `en-uk`, pages that do not point to themselves, links that are not returned, pages that do not list every version and a missing `x-default`. It needs Python 3 and nothing else.

```
python scripts/check_hreflang.py hreflang.csv
```

## Example
The sample in `examples/hreflang.csv` holds the tags of one pricing page in three versions. This is the script output, unedited.

Pages 3. Tags 11. Findings 5.

| Severity | Page | Finding |
|---|---|---|
| Blocker | https://example.com/us/pricing/ | hreflang en-uk is not valid. Use en-gb |
| Blocker | https://example.com/us/pricing/ | points to https://example.com/de/preise/ (de) but that page does not link back |
| Major | https://example.com/de/preise/ | does not list every version. It lacks en-us |
| Major | https://example.com/pricing/ | is a target (x-default) but carries no hreflang tags in this file, so no link is returned. Add the full set to it or crawl it |
| Major | https://example.com/us/pricing/ | does not list every version. It lacks en-gb |

One fix clears four of the five. Put the same four tags on all four pages, with `en-gb` for the United Kingdom.

## Illustration
One product, three words. A sports shop selling the ball game most of the world calls football.

| Market | People search for | Trap |
|---|---|---|
| United Kingdom | football boots | none |
| United States | soccer cleats | "Football cleats" are for another sport |
| Australia | football boots, and also other codes of football | Say which game |

All three are English. Translation software would leave them alone, and two of the three pages would miss their buyers. This is why keyword work is done per market. Check live results before you build.

## Practical notes
- Old guides may name a country targeting setting in Search Console. If you cannot find it in the account, do not plan around it.
- Changes to hreflang need all pages in the set recrawled. Allow several weeks.
- `zh-hans` and `zh-hant` are valid and name the script. They suit Chinese better than a guess at country. A region can follow, as in `zh-hans-us`.
- To view local results, set the country in the search address or use a testing tool, and turn off personal results. A translated search from home is not the same.
- Test country rules with a real connection from that country. A changed browser language is not enough.

## Hand over to
`keyword-research` once for each market. `site-migration` if URLs will change. `technical-seo` for canonicals and rendering. `content-brief` for local pages. `schema-markup` for currency and language in data. `local-seo` for offices.

## Limits
Say which versions you could read, whether you checked return links on every page or a sample, and whether the keyword wording was checked in each market.
