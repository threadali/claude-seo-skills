---
name: internal-linking
description: Plan and audit internal links so authority flows to the pages that matter, with anchors, placement and link counts per page. Use when asked to add internal links, build an internal linking plan or strategy, find orphan pages, fix click depth, choose anchor text, link a topic cluster or pillar page, audit internal links, or decide how many links a page should have.
metadata:
  version: 3.0.0
---

# Internal linking

An internal link tells readers and search engines that two pages are related, what the target is about (the anchor) and which page matters more (the direction). A few links in the right places do more than many scattered ones.

**Source.** Built from the working method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)) on client sites.

## Ground rules
- **Only real URLs.** Targets come from the live sitemap, a crawl, or a list the person gave. Never guess or build a URL by hand. With none, plan with clear placeholders (pillar, post 1 to post 14) and ask for the list.
- **Suggest first.** Every link is a row the person confirms before a page is edited.
- **Links serve the reader.** If a sentence has to be bent to hold the anchor, the link belongs elsewhere.
- **Do not remove** a link from the menu or footer without checking how many visits and pages depend on it.
- **One anchor per target.** Never the same anchor for two targets.

## Where the facts come from
A crawl with rendering for the links that exist. The topical map for parents. Search Console and analytics for which pages have strength and which pages earn money. A backlink export for pages other sites point to. If the menu and the map disagree on what matters most, ask.

## Start with the case
| Case | Do this first |
|---|---|
| New site, few pages | Menu, hub pages and one link up from each page. Skip the audit |
| Established blog, no plan | Audit, then links from the strongest articles to money pages |
| New page going live | Three to five links in from related pages on the same day |
| One pillar and its articles | The full pattern in step 4, in both directions |
| Online shop | Breadcrumbs, related categories, guides to categories, sold out products to live ones |
| After a merge or move | Repoint every link at the final URL before adding any |
| Very large site | Rules by template, then hand work on the top 50 pages |

## Questions worth asking
1. Which five to ten pages matter most to the business? Default. Pages nearest a sale in the menu, marked "suggested, not confirmed".
2. Can you edit templates, or only page text? Default. Page text only.

## Inputs
| Input | What it adds | If missing, write |
|---|---|---|
| Crawl export of links (source, target, anchor, position) | The graph | skipped: no crawl, plan uses placeholders |
| Sitemap | True orphans | skipped: orphans cannot be proven |
| `seo/topical-map-<date>.csv` | Parents and planned anchors | skipped: parents proposed here |
| Clicks by page | Strong sources | skipped: sources chosen by subject only |
| Backlinks by page | Pages with outside authority | skipped |

## Checks along the way
`references/checks.md` holds 75 lines in eleven groups, each with the fault and the fix. Tick A to C for an audit, D to F while you plan, G to J for the templates and the kind of site, K after the edit. It also shows how to choose source pages, how to write the sentence, at which level to repair a fault, and what to do on a new page's first day.

## The method

### Step 1. Take targets from the live site only
Fetch the sitemap now. Each target must answer 200 with no redirect, no noindex and a canonical that points to itself. Drop the rest, and list them for `technical-seo` if they should have passed.

### Step 2. Measure what exists
```
python scripts/link_graph.py links.csv --home https://example.com/ --pages pages.txt
```

Judge what it prints.

| Finding | Fault when | Fix |
|---|---|---|
| No links in | The page should rank | Link from its parent and one sibling. If nobody needs the page, retire it |
| No path from home | Always for a page that should rank | Link the group from a hub |
| Deeper than three clicks | It is a money page or pillar | Link from the menu, a hub or a strong article |
| Only one linking page | The page matters | Add two or more from related text |
| Link to a redirect | Always | Replace with the final URL |
| Link to a 404 | Always | Replace or remove |
| Generic or empty anchor | In body text | Use the target's anchor. An image link needs alt text |
| One anchor, several targets | Always in body text | Decide which target owns the anchor |
| Many anchors, one target | More than about three, unlike each other | Settle on one main anchor. Close natural variants are fine |
| Links only in menu or footer | The page matters | Add links in body text |

### Step 3. Rank the pages
Give each page two marks. **Need.** Money pages first, then pillars and pages at positions 4 to 20, then the rest. **Strength.** Links from other sites, clicks, links in, and how close to home. The best new link goes from a page with high strength to a page with high need on the same subject.

### Step 4. Plan links for each page
- Up. At least one link to its parent or pillar, high in the text.
- Down. A pillar links to each supporting page from the section that touches its subject, not only from a list at the end.
- Across. One link to the closest sibling. Ask what the reader wants next.
- Forward. One link towards the page that sells, where the text raises the need.
- Precise. Link to a `#section` when the answer is one section, not the whole page.

Do not link across branches just to use an anchor. If a reader of page A would not thank you for page B, leave it out.

### Step 5. Choose the anchor
| Good | Weak | Why |
|---|---|---|
| winter tyre pressure | click here | Names the subject |
| how to descale a kettle | our helpful guide | Says what you get |
| pricing | best cheap CRM software pricing | Plain where plain is enough |
| the 2026 size chart | a whole sentence as a link | Two to six words is ideal |

The anchor must fit the target's main search and must not be another page's main search. In running text small changes of form are natural. "Descaling a kettle" and "how to descale a kettle" are one anchor.

### Step 6. Place it
Put the link in a sentence that already talks about the target, or write one short sentence that gives a reason to click. The most important link goes in the first third. Never in a heading, never two links side by side, never the first words of the page.

### Step 7. Stay in budget
Ideally two to five body links for each thousand words, more on a hub whose job is to send people on. When over, cut in this order. Repeats of one target, vague anchors, links to low value pages, links that lead away from the page's goal.

### Step 8. Deal with templates
| Element | Good looks like |
|---|---|
| Menu | Real hubs only, plain `<a href>`, same pages on phone and desktop |
| Breadcrumbs | Every level a live page, the parent from the map |
| Related posts | Chosen by subject, not by date. Fixed enough that links do not change every load |
| Footer | Pages people look for. Not a second menu of keywords |
| Pagination | Plain links to numbered pages |
| Tag clouds | Remove, unless the tag pages earn visits |

### Step 9. Log it, then check it
Each link gets a row with a status. After the edit, crawl the changed pages and confirm the link is in the HTML, answers 200 and has the right anchor. Then run the script again and compare the two tables.

## Score the link structure
| Part | Points | Full marks |
|---|---|---|
| No orphans among pages that should rank | 25 | None |
| Money pages within three clicks | 20 | All |
| Money pages with five or more body links from related pages | 20 | All |
| Links up and down inside each group | 15 | Complete |
| Anchors clear and unshared | 10 | No conflicts |
| No links to redirects or errors | 10 | None |

Take off points in proportion to the share that fails. The pass line is 80. An orphan money page caps the score at 60.

## Places a quick pass misses
- Links that exist only after a click, in a script menu or a "load more" list.
- Links in old articles to a product that has since moved.
- Image links with no alt text, which have no anchor at all.
- `nofollow` left on internal links by a plugin.
- Tracking parameters on internal links. They make copies and break analytics.
- Full addresses to `http://` or to the staging host.
- Articles that link to a rival or a marketplace where the shop has its own page.
- PDF files and help pages with links from other sites and no link onward.

## Judgement calls
| Situation | Do this |
|---|---|
| The strongest page has nothing to do with the target | Do not force it. Link it to the hub in between |
| A page has thirty links in its text | Cut to those a reader would use. Say which and why, and ask first |
| The owner wants a keyword block in the footer | Offer a good hub page and one footer link to it |
| Two pages both deserve the anchor | They may be one page. Compare their queries before you share anchors out |
| An orphan earns clicks | Link to it today. Then ask why the site forgot it |
| An orphan earns nothing | Ask who needs it. Link it, or send it to `topical-map` for a fate |
| Templates cannot be changed | Do the ten best links by hand, and list the template faults for later |
| A plugin suggests hundreds of links | Take it as a list of mentions. Pick by the reader's next step |

## Output
Tables, saved as `seo/internal-links-<date>.csv`, with a short bullet summary on top (score, orphans, the five links to add first).
1. Anchor list. Target URL, its anchor, its rank.
2. Link plan. The most useful first.

| Source | Section and sentence | Anchor | Target | Type | Why | Effort | Status |
|---|---|---|---|---|---|---|---|

3. Audit. Orphans, redirects and errors, depth, anchor conflicts.
4. Rules for templates, if any.

Where a sentence has to change, give the new sentence in full.

## Done means
- Every page that should rank has at least one body link from a related page, and money pages have several.
- Every supporting page links up, and each pillar links down to all of its pages.
- No target shares its anchor.
- Nothing links to a redirect, an error or a noindex page.
- Every new link was seen on the live page.
- The person approved each edit.
- Every line in `references/checks.md` that fits the site is ticked, or named as not checked with a reason.

Look again monthly on an active site, quarterly on a quiet one, and after every migration.

## Rules that matter
- Links must be plain `<a href>` elements that work without a click handler. Google's guide says other forms are mostly not read.
- External citations go to the original source, never to a rival's summary.
- Moving a link into the text usually beats adding another one to the footer.

## Script
`scripts/link_graph.py` reads an internal link export (source, target, anchor) and reports pages with no links, pages no path reaches from the home page, pages deeper than three clicks, pages with fewer than two linking pages, generic anchors and one anchor used for several pages. It needs Python 3 and nothing else. Pass the sitemap URLs with `--pages` so true orphans can be found.

```
python scripts/link_graph.py links.csv --home https://example.com/ --pages pages.txt
```

## Example
A twelve page solar site, in `examples/links.csv` and `examples/pages.txt`. This is part of the script output, unedited.

| Page | Problem |
|---|---|
| https://example.com/blog/is-a-solar-battery-worth-it/ | no internal link points to it |
| https://example.com/blog/old-draft/ | no internal link points to it |
| https://example.com/blog/hidden-guide/ | linked, but no path leads to it from the home page |

| Page | Clicks from home |
|---|---|
| https://example.com/blog/solar-panel-angle/ | 4 |

| Target | Problem | Anchor |
|---|---|---|
| https://example.com/solar-panels/ | generic or empty anchor | click here x1 |
| https://example.com/solar-batteries/, https://example.com/solar-panels/ | one anchor used for several pages | solar panels |

The link plan that follows from it.

| From | To | Anchor | Where | Why |
|---|---|---|---|---|
| /solar-batteries/ | /blog/is-a-solar-battery-worth-it/ | is a solar battery worth it | In the cost section | Orphan, and the next question a buyer asks |
| /blog/solar-panel-lifespan/ | /blog/solar-panel-angle/ | best angle for solar panels | In the section on output over time | Four clicks deep, only reachable through page 3 of the blog |
| /blog/cleaning-solar-panels/ | /solar-panels/ | solar panels | Replace "click here" | Generic anchor on a money page |
| /blog/cleaning-solar-panels/ | /solar-batteries/ | solar batteries | Replace "solar panels" | The anchor named the wrong page |

## Illustration
Open a long article in a good online encyclopaedia and look at its links. Three habits are worth copying. Links sit in the sentence where the subject comes up. The anchor is the name of the thing, so you know where you will land. A subject is normally linked once near its first mention, not every time. One habit is not worth copying for a business. An encyclopaedia sends readers anywhere they are curious, while a shop should send them towards the page that helps them decide.

## Practical notes
- When one page links to the same target twice, do not count on both anchors being used. Make the first one good.
- A sitewide link counts as thousands of links in a crawl and is still one decision. Judge it once.
- Do not use `nofollow` on internal links to steer strength to other pages. Remove the link or leave it alone.
- Search Console's links report shows internal link counts by target. It is a sample and not a full list, but a quick check that a money page is near the top.
- Results take a recrawl of the source pages, so strong pages that are crawled often show the effect first.

## Hand over to
`topical-map` first when pages have no parents. `technical-seo` for redirects, depth caused by pagination and scripted links. `content-brief` receives the anchor list for new pages. `ecommerce-seo` for shop templates. `link-building` when strong pages are missing altogether.

## Limits
Say whether the crawl rendered scripts, whether the sitemap was available, how strong pages were chosen, and which targets are still placeholders.
