---
name: international-seo
description: Plan and check a site that serves several countries or languages so each visitor lands on the right version. Covers the choice between country domains, subdomains and subfolders, hreflang tags with correct language and region codes, x-default, return links, canonical conflicts, translation and localisation, and location based redirects. Use when asked about international SEO, multilingual or multi region SEO, hreflang tags or hreflang errors, the wrong country or language page ranking, expanding a site to a new country or language, or duplicate content across regional versions.
metadata:
  version: 1.0.0
---

# International SEO

The goal is simple. A searcher in each country sees the version of the page written for them, and no version competes with its twins. Most international problems are a wrong structure choice made early or hreflang that contradicts the canonicals.

**Source.** Built from the working method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)) on client sites.

## Before you start (restate in four lines)
1. The countries and languages served today and planned.
2. What truly differs per market. Language, currency, products, prices, delivery, legal text.
3. The current structure (separate domains, subdomains, subfolders, parameters).
4. Data you have. A crawl with hreflang columns, Search Console per property, traffic by country.

## The method
1. **Decide what you target.** A language (Spanish speakers anywhere) or a country (Spain). Target a country only when the offer really differs there.
2. **Choose the structure** with the table below and keep one pattern for every market.
3. **Give every version its own URL.** No versions switched by cookie, by IP address or by a script on one URL. Search engines index URLs, and they mostly crawl from one country.
4. **Localise, do not only translate.** Currency, units, spelling, examples, contact details, delivery terms and the searches themselves. People in two countries who share a language often search with different words. Machine translation with no human review is a thin page risk.
5. **Write the hreflang set** for each page that has versions (rules below). Pick one place for it. The HTML head, the HTTP header for files that are not HTML, or the XML sitemap for large sites. Never mix places for the same page.
6. **Check the set.** Every URL in it returns 200, is indexable and has a self canonical. Every version lists all versions including itself. Every link is returned by the page it points to.
7. **Replace forced redirects with a suggestion.** Show a small banner offering the local version and remember the choice. Never redirect by IP address in a way that stops crawlers and travellers reaching other versions.
8. **Measure per market.** A Search Console property or filter per version, and traffic by country against the version that received it.

## Structure choices
| Structure | Example | Good for | Cost |
|---|---|---|---|
| Subfolder | `example.com/de/` | Most sites. One domain keeps all its authority | Weakest country signal of the three, still enough for most |
| Subdomain | `de.example.com` | Separate teams or platforms per market | Authority is shared less well, more setup |
| Country domain | `example.de` | A strong local brand with budget for each market | Each domain earns its links from zero |
| Parameter | `example.com?lang=de` | Nothing | Hard to target and easy to break. Avoid |

## Hreflang rules
```html
<link rel="alternate" hreflang="en-gb" href="https://example.com/uk/pricing/" />
<link rel="alternate" hreflang="en-us" href="https://example.com/us/pricing/" />
<link rel="alternate" hreflang="de" href="https://example.com/de/preise/" />
<link rel="alternate" hreflang="x-default" href="https://example.com/pricing/" />
```
- The language code comes first and is required. The region code is optional and comes second. A region alone is invalid.
- Use the two letter language code and the two letter country code. The United Kingdom is `gb`, not `uk`. There is no code for a continent, so `en-eu` is invalid.
- Every page in the set carries the full set, itself included.
- Links are returned. If the English page points to the German page, the German page points back, or both links are ignored.
- `x-default` names the page for everyone the set does not cover, often a language chooser or the global version.
- Use full URLs with the protocol, pointing at the final address, never at a redirect.
- A page's canonical points to itself. A canonical that points to another language version tells search engines to drop this one, which cancels the hreflang.

## Rules that matter
- Hreflang does not raise rankings. It swaps which version is shown. A weak page stays weak in every language.
- Two versions in the same language with nearly the same text need hreflang and at least the real local differences (price, currency, delivery), or one will be folded into the other.
- Do not create a market folder with nothing local in it.
- Some search engines lean on the language of the content and the `lang` attribute more than on hreflang. Set the `lang` attribute on every version too.
- Present the structure and the hreflang map as a plan the person confirms. Changing structure on a live site is a migration and follows `site-migration`.

## Output format
1. The structure recommendation with the reason, in three sentences.
2. The version map. One row per page group with the URL for each market.
3. The hreflang set for one page of each template, ready to paste.
4. Findings table for an existing site. Error, example URLs, count, fix, priority.
5. What was not checked and why.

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

## Related skills
`technical-seo`, `site-migration`, `keyword-research` (run it per market), `local-seo` for businesses with premises.

## Limits
Say which versions you could read, whether you checked return links on every page or a sample, and whether the keyword wording was checked in each market.
