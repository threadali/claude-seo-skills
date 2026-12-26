# Internal link checks and techniques

Tick a line after looking at real pages and the link export. Mark each pass, fail, not needed or not checked. A fail carries the source address, the target, the anchor and the sentence around it.

## Contents
- A Data, B Reach, C Broken and wasted links
- D Anchors, E Links inside text, F Hubs and groups
- G Menu, header and footer, H Template blocks, I Images, files and buttons
- J Lines by type of site, K After the edit
- How to choose source pages
- How to write the sentence
- How to fix at the right level
- How to link a new page on its first day
- How to repair links after a merge
- What a good row looks like

## A. Data
- [ ] **A1 The crawl started at home and rendered scripts.** Fault. Started from the sitemap, so every page looks linked. Fix. Crawl from home, then compare with the sitemap.
- [ ] **A2 The export has source, target, anchor and place.** Fault. Only counts. Fix. Export all links in, with position where the crawler gives it.
- [ ] **A3 Body links are told apart from template links.** Fault. 900 links to a page, all from the footer. Fix. Count links that appear on more than about half of pages as template.
- [ ] **A4 The sitemap is current.** Fault. It holds dead pages, so false orphans appear. Fix. Clean it, or test each address first.
- [ ] **A5 Addresses are in one form.** Fault. One page counted as three because of slashes, letters or parameters. Fix. Normalise before counting.
- [ ] **A6 The list of pages that matter was confirmed.** Fault. Assumed. Fix. Ask, or mark "suggested, not confirmed".

## B. Reach
- [ ] **B1 No page that should rank is an orphan.** Fault. In the sitemap, no link in. Fix. Its parent and one sibling link to it.
- [ ] **B2 No closed islands.** Fault. Ten pages link to each other and nothing links to them. Fix. One link from a hub to the main page of the group.
- [ ] **B3 Money pages within three clicks.** Fault. Four or more. Fix. Home, menu or hub.
- [ ] **B4 Money pages have body links.** Count sources outside the template. Fault. Under five, on a site with enough related pages. Fix. See how to choose sources.
- [ ] **B5 Links work with scripts off.** Fault. The list or menu is empty. Fix. Real addresses in the HTML.
- [ ] **B6 Page two of lists can be reached.** Fault. Only by scrolling. Fix. Numbered links.
- [ ] **B7 Old pages can still be found.** Pick five from the oldest year. Fault. Only through page 60 of an archive. Fix. A hub by subject.
- [ ] **B8 No dead ends.** List pages with no body link out. Fault. The reader can only go back. Fix. One link forward, one to the parent.

## C. Broken and wasted links
- [ ] **C1 No link to an error.** Fault. 404, 410 or 5xx. Fix. The closest live page, or remove the link and keep the words.
- [ ] **C2 No link to a redirect.** Fault. Any hop. Fix. Final address. Template links first.
- [ ] **C3 No link to a page kept out of search, unless people need it.** Fault. Body links to noindex tag pages. Fix. Link to the page that should rank.
- [ ] **C4 Links use the canonical address.** Fault. Links to `?variant=`, `http://` or a filtered form. Fix. The clean address.
- [ ] **C5 No staging or old host.** Search the export for both. Fault. Any. Fix. Replace in the database after a backup.
- [ ] **C6 No tracking tags.** Search for `utm_`. Fault. On internal links. Fix. Remove, measure clicks with events.
- [ ] **C7 No nofollow inside.** Fault. On pages you want found. Fix. Remove it, and look for the plugin that adds it.
- [ ] **C8 Jump links land.** Click each `#section`. Fault. The section was renamed. Fix. Correct the id.
- [ ] **C9 Links out are chosen.** Fault. The word for your own product links to a marketplace. Fix. Your page.

## D. Anchors
- [ ] **D1 Each target has one main anchor.** Fault. Six unrelated ones. Fix. Settle one and note the natural forms.
- [ ] **D2 No anchor has two targets.** Fault. "Pricing" goes to two pages. Fix. Decide the owner, rename the other.
- [ ] **D3 The anchor tells where you land.** Read it alone. Fault. "here", "this post", "read more". Fix. The subject in two to six words.
- [ ] **D4 It is true.** Open the target. Fault. "Free template" lands on a form or a price page. Fix. Say what is there.
- [ ] **D5 It is not forced.** Read the sentence aloud. Fault. "Our cheap boiler repair London team can help". Fix. A natural form.
- [ ] **D6 Not the same exact words everywhere.** Fault. Forty links with one sales phrase, added in a day. Fix. Close forms that suit each sentence.
- [ ] **D7 Not empty.** Fault. An icon or picture link with no text. Fix. Alt text or a hidden label.
- [ ] **D8 It does not compete with this page.** Fault. The page links away with its own main query as anchor. Fix. Change the anchor, or ask why two pages want one query.

## E. Links inside text
- [ ] **E1 The sentence is about the target.** Fault. A link dropped into a passing word. Fix. Move it to the paragraph that raises the subject.
- [ ] **E2 The first useful link comes early.** Fault. All links sit in the last lines. Fix. Move the most important into the first third.
- [ ] **E3 One link per target in the text, two on a long page.** Fault. Five to one page. Fix. Keep the best.
- [ ] **E4 No crowding.** Fault. Three links in one sentence. Fix. One, and spread the rest.
- [ ] **E5 Not in headings.** Fault. A heading that is a link. Fix. The sentence below it.
- [ ] **E6 Links look like links.** Fault. Same colour as the text, or a colour alone that some people cannot tell apart. Fix. Underline in body text.
- [ ] **E7 The step before a decision links to the page that helps to decide.** Fault. A guide on cost with no way to the price page. Fix. Add it where the need comes up.
- [ ] **E8 Old articles know the newer pages.** Search old text for the names of newer pages. Fault. Mentioned, not linked. Fix. Link the mention. This is the quickest win on most blogs.

## F. Hubs and groups
- [ ] **F1 Each child links to its parent in the text.** Fault. Only through breadcrumbs. Fix. One line near the top.
- [ ] **F2 The hub links to every live child.** Compare with the map. Fault. Missing ones. Fix. From the section that fits.
- [ ] **F3 The hub says why to go there.** Fault. A bare list of titles. Fix. Half a line for each.
- [ ] **F4 Siblings link where the reader would go next.** Fault. Every sibling to every sibling. Fix. One, the next step.
- [ ] **F5 No links to drafts or planned pages.** Fault. Any. Fix. Add them the day they go live.
- [ ] **F6 A retired child was taken off the hub.** Fault. Still listed. Fix. Remove or replace.

## G. Menu, header and footer
- [ ] **G1 Every money page or its hub is in the menu.** Fault. One is not. Fix. Add under the right parent.
- [ ] **G2 Labels are plain.** Fault. "Discover". Fix. The word people use.
- [ ] **G3 The menu can be taken in at a glance.** Fault. A panel of 200 links. Fix. Hubs on top, the rest on the hub page.
- [ ] **G4 The phone menu holds the same pages.** Fault. Fewer. Fix. One source.
- [ ] **G5 The footer is for people.** Fault. Forty town or keyword links. Fix. Contact, policies, main sections, and one link to a locations page.
- [ ] **G6 The logo goes to the canonical home address.** Fault. `/index.php` or `/home`. Fix. The root.

## H. Template blocks
- [ ] **H1 Breadcrumbs show the parent from the map.** Fault. "Home, Blog, Title". Fix. The hub as the middle step.
- [ ] **H2 Related items fit.** Read them on ten pages. Fault. Newest or random. Fix. Same subject or hand picked.
- [ ] **H3 Related items hold still.** Reload. Fault. Different each time. Fix. A fixed choice, renewed on a schedule.
- [ ] **H4 The block is in the HTML.** Fault. Loaded late by a service. Fix. Print on the server.
- [ ] **H5 Previous and next.** Fault. By date, between unrelated posts. Fix. The next step in the group, or remove.
- [ ] **H6 Author boxes go to a real page.** Fault. An empty archive. Fix. A true author page, or no link.
- [ ] **H7 Automatic link plugins.** Fault. A word turned into a link hundreds of times. Fix. Propose switching it off, and place the best ten by hand.

## I. Images, files and buttons
- [ ] **I1 Picture links have alt text that names the target.** Fault. Empty. Fix. Add.
- [ ] **I2 Cards have one link, not three.** Fault. Picture, title and "read more" as three links to one page. Fix. One link round the card with the title as anchor.
- [ ] **I3 Buttons that lead somewhere are links.** Fault. A button with a script and no address. Fix. `<a href>`.
- [ ] **I4 PDF files link back.** Fault. A file that earns links and has none to the site. Fix. Add the page address, and offer the content as a page.

## J. Lines by type of site
- [ ] **J1 Shop. Products link to their main category.** Fault. A chain that changes with the visit. Fix. One main category.
- [ ] **J2 Shop. Sold out items lead on.** Fault. No way to a live item. Fix. Closest item and category.
- [ ] **J3 Shop. Guides link to categories, not to single items that sell out.** Fault. Ten links to dead products. Fix. Category first, items that stay second.
- [ ] **J4 Local. Services and places link both ways.** Fault. A town page with no services. Fix. The services truly offered there.
- [ ] **J5 Software. Docs and features know each other.** Fault. Help pages rank and lead nowhere. Fix. One link to the feature, one back.
- [ ] **J6 Publisher. News leads to the lasting guide.** Fault. The guide has no links while news on it runs weekly. Fix. A standing line in each news item on that subject.
- [ ] **J7 Several languages. Links stay in the language.** Fault. A French page links to English ones. Fix. The French version, or mark the change of language.

## K. After the edit
- [ ] **K1 Seen on the live page.** Fault. Saved as a draft. Fix. Publish after a yes.
- [ ] **K2 The anchor is exact.** Fault. A space or a full stop inside the link. Fix. Trim.
- [ ] **K3 The page still reads well.** Read the paragraph aloud. Fault. It halts at the link. Fix. Rewrite the sentence.
- [ ] **K4 Same tab.** Fault. Internal links open new windows. Fix. Remove the setting.
- [ ] **K5 Counts moved.** Run the script again. Fault. No change for a page you worked on. Fix. Look for a cache or a template that prints an older copy.
- [ ] **K6 The date is written down.** Fault. Nobody can compare later. Fix. Add it to the row.

## How to choose source pages
1. Search your own pages for the target's subject. Take every page that already mentions it. These need one edit and no new text.
2. Sort them by clicks and by links from other sites. Take the top ten.
3. Open each. Keep those where the reader at that sentence would want the target.
4. If fewer than three are left, look one level up. Which pages speak of the problem that the target solves?
5. If there are still none, the target has no home on the site. That is a matter for `topical-map`, not for links.

## How to write the sentence
| Situation | Before | After |
|---|---|---|
| The words are there | "Check the tyre pressure before a long trip." | Link "tyre pressure" |
| The subject is there, not the words | "Cold also changes how the car grips." | "Cold also changes grip, so see which **winter tyre pressure** suits your car." |
| A reason to click is missing | "Read more here." | "The **size chart** shows which rim fits." |
| Nothing fits | none | Do not add a link |

Add one short sentence at most. If it takes a paragraph, it is a content job.

## How to fix at the right level
| Fault found on | Repair | Because |
|---|---|---|
| Every page | Menu, header or footer | One edit, whole site |
| All pages of one kind | That template or the block's setting | One edit, one kind |
| Many old articles, same old address | Search and replace in the database, after a backup and a test on ten rows | Quick and even |
| A few pages | By hand | The sentence matters |
| Links typed in a page builder | The builder's own field | The database may hold a second copy |

## How to link a new page on its first day
1. Before publishing choose three to five sources with the steps above, and write the sentences.
2. Publish, open the address, check it is 200 and indexable.
3. Add the links in, the parent first.
4. Add it to the hub's section and to the sitemap if that is not automatic.
5. Check its own links out. Parent, one sibling, one step towards a sale.

## How to repair links after a merge
List every link to the old address from the crawl. Group by template and by hand. Change the template, then replace in text. Read each anchor, because the words that named the old page may not suit the new one. Then crawl and search for the old address once more. Zero is the pass mark.

## What a good row looks like
```
Source    /guides/first-winter-with-a-new-car/
Place     section "Before the first frost", second sentence
Now       Check your tyres as well.
New       Check your tyres as well. Cold air lowers the reading, so use the winter tyre pressure for your car.
Anchor    winter tyre pressure
Target    /tyres/winter-pressure/   200, canonical to itself
Why       page has the most clicks in the group, target has two body links
Status    waiting for a yes
```
