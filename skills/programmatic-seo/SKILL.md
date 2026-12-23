---
name: programmatic-seo
description: Plan pages built at scale from a dataset and a template so each one deserves to be indexed, with the search pattern, the data each page must have, the template, the quality bar, the link structure and a batch release plan that stops when indexing drops. Use when asked about programmatic SEO, pSEO, building hundreds or thousands of landing pages, template or data driven pages, location or integration or comparison pages at scale, whether a page set is thin or doorway content, why generated pages are not indexed, or index bloat from generated pages.
metadata:
  version: 1.0.0
---

# Programmatic SEO

Many pages from one template work when each page holds facts the others do not and answers a search real people make. They fail when the only thing that changes is one word. This skill plans the first kind and says no to the second.

**Source.** Built from the working method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)) on client sites.

## Risk, said once
Search engines treat large sets of near identical pages made mainly to rank as scaled content abuse. The cost can be the whole site's visibility, not only the page set. If the plan cannot pass the quality bar below, say so plainly once. The person decides.

## Before you start (restate in four lines)
1. The search pattern in mind, written as a head term plus a variable (for example "payroll software for" plus an industry).
2. The data the business holds or can lawfully get for each value of the variable.
3. How many pages the pattern would create.
4. What a visitor should do on the page.

## The method
1. **Prove the pattern.** Check ten values of the variable. People search for them, the results show pages of the kind you plan, and the pages that rank are not all giant brands. No demand for the pattern means no project.
2. **Audit the data.** List the fields you have per value. Mark which are unique to that value, which are shared and which are missing. A page needs enough unique fields to read differently from its neighbours.
3. **Set the quality bar before the template.** The minimum data a page must have to exist. For example at least five unique data points, one unique paragraph of analysis, and one element the visitor can use (a table, a price, a map, a calculator result). Values below the bar get no page.
4. **Design the template around the data.** Title, H1 and opening built from real fields, not only the variable. Sections that appear only when their data exists. No empty tables and no sentences that read the same on every page.
5. **Plan the URLs and links.** One clean pattern such as `/payroll-software/construction/`. A hub page that links to every child, children that link to the hub and to close siblings. Every page reachable in three clicks.
6. **Sample by hand.** Build ten pages across strong and weak values and read them side by side. If two read the same after swapping the variable, go back to the data.
7. **Release in batches.** Start with fifty to one hundred of the strongest values in their own sitemap. Wait two to four weeks. Release the next batch only if the gate below passes.
8. **Prune on a schedule.** At ninety days, pages with no impressions are improved with more data, merged into the hub or removed.

## Release gate
| Check after each batch | Go | Stop and fix |
|---|---|---|
| Share of the batch indexed | About 70 percent or more | Under half, or "crawled, currently not indexed" rising |
| Pages with impressions | Growing week on week | Flat after four weeks |
| The rest of the site | Stable | Other pages losing positions since the release |

The numbers are starting values. Tune them to the site and say so.

## Rules that matter
- The dataset is the product. Public data everyone has needs something added (a comparison, a calculation, your own numbers) before it earns a page.
- Never fill a template with text written only to differ. Different words with the same facts is still the same page.
- Never invent data to pass the bar. A missing field stays missing or the page is not built.
- Do not let the set compete with pages you already have. Check each value against the existing site first.
- One sitemap per batch, so indexing can be read per batch.
- Present the page list as suggestions. Nothing is generated or published without the person's approval.

## Output format
1. Verdict. Build, build a smaller set, or do not build, with the reason.
2. The pattern and ten checked examples with what ranks for each.
3. The data table. Field, unique or shared, coverage, source.
4. The quality bar and the count of values that pass it.
5. The template outline with which field feeds each part.
6. The batch plan and the gate.

## Example
A payroll software company wants a page for every "payroll software for [industry]" search and has a list of 400 industries. Illustrative data.

Verdict. Build a smaller set. 46 of the 400 pass the quality bar today.

| Field | Unique or shared | Coverage | Source |
|---|---|---|---|
| Industry name | Unique | 400 of 400 | The list |
| Pay rules that apply (tips, piece rate, shift premiums, union scales) | Unique | 71 of 400 | Product team's rule library |
| Customers in that industry, with a count | Unique | 58 of 400 | Customer database, only industries with 10 or more |
| A named customer story | Unique | 12 of 400 | Published case studies |
| Product screenshots | Shared | 400 of 400 | Same for every page |
| Pricing | Shared | 400 of 400 | Same for every page |

Quality bar. A page exists only when it has the pay rules and a customer count of 10 or more. 46 industries have both. For the other 354 the page would be the industry name dropped into shared copy, which is the thin pattern search engines remove.

| Batch | Pages | Gate before the next batch |
|---|---|---|
| 1 | 10, the industries with a customer story | 7 of 10 indexed after four weeks and impressions on each |
| 2 | 36, the rest that pass the bar | 70 percent indexed after four weeks |
| Later | Any industry that reaches the bar | Same gate. Pages with no impressions after 90 days are improved or removed |

## Related skills
`keyword-research`, `topical-map`, `internal-linking`, `technical-seo` for crawl and index checks, `local-seo` when the variable is a place.

## Limits
Say whether demand was checked on live results or assumed, how much of the dataset you saw, and that the gate numbers are starting values.
