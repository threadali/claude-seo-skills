# Migration checks, one line each

`references/staging-and-launch.md` has the page comparison and the timeline, `references/after-launch.md` the fault list for a move that went wrong. This file is the tick list for the whole project. Mark each line pass, fail, not needed or not checked, with a name and a date. A fail in a line marked **stop** holds the launch. The stop lines are a starting set. The owner may turn one into a warning, in writing.

## Contents
- Which groups by kind of move
- A Scope and people, B Benchmark, C Inventory, D Redirect map
- E Staging, F Templates that rank, G Redirect tests, H Tracking
- I Launch day, J First two weeks, K Closing
- L Lines by kind of move
- How to join the lists
- How to match old and new addresses
- How to write pattern rules safely
- How to test redirects before the switch
- How to talk about a cut that design wants
- How to run the launch call
- Where the search engine facts come from

## Which groups by kind of move
| Move | Full | Light |
|---|---|---|
| http to https | A, D by one rule, G, I | B, C, F |
| New domain | All | F if nothing else changes |
| New platform, same addresses | A, B, E, F, H, I, J | C, D |
| New platform, new addresses | All | none |
| Redesign only | A, B, E, F, I, J | C, D |
| Two sites into one | All | none |

## A. Scope and people
- [ ] **A1 What changes is one written list.** Fault. Three teams, three lists. Fix. One, agreed by all.
- [ ] **A2 What does not change is written too.** Fault. Someone rewrites texts "while we are at it". Fix. Freeze them in writing.
- [ ] **A3 The date avoids the season.** Fault. Two weeks before the peak. Fix. Move it, or have the owner accept the risk in writing.
- [ ] **A4 Each system has a person with access.** DNS, hosting, CDN, CMS, tags, search properties, registrar. Fault. "The old agency has it". Fix. Get access before anything else.
- [ ] **A5 The new platform's limits are known.** Number of redirects, patterns, address forms, robots.txt, headers. Fault. Found out in launch week. Fix. Ten odd cases tried on a trial account.
- [ ] **A6 Search has a seat in the project.** Fault. Asked two days before. Fix. In the plan from the design stage.
- [ ] **A7 The contract covers it.** Fault. Redirects are "extra". Fix. Settle it now.

## B. Benchmark
- [ ] **B1 Clicks by page and by query are saved as files.** Fault. A screenshot. Fix. Export, 16 months.
- [ ] **B2 A full crawl of the old site is saved.** **Stop.** Fault. None. Fix. Do it today, with text and links.
- [ ] **B3 Raw HTML of A pages is saved.** Fault. Only titles. Fix. Save the pages.
- [ ] **B4 Leads or sales by landing page.** Fault. Only visits. Fix. Export.
- [ ] **B5 Speed and response time.** Fault. No number to compare. Fix. Field data and server time.
- [ ] **B6 It is stored where all can reach it.** Fault. One laptop. Fix. Shared, dated.

## C. Inventory
- [ ] **C1 All eight lists were asked for.** Fault. Crawl only. Fix. See the method below.
- [ ] **C2 The count from lists 3 to 8 is stated.** Fault. Unknown. Fix. It shows what would have been lost.
- [ ] **C3 Every address form.** Slash, no slash, `www`, capital letters, `index`. Fault. Only the neat form. Fix. Rules for the others.
- [ ] **C4 Files.** PDF, images with visits, feeds, downloads. Fault. Left out. Fix. Add rows.
- [ ] **C5 Subdomains.** Fault. A shop or help host was forgotten. Fix. List each with "moves" or "stays".
- [ ] **C6 A, B and C marks come from numbers.** Fault. From opinion. Fix. Clicks, leads, links.
- [ ] **C7 Existing redirects were exported.** **Stop.** Fault. They live in the old server and vanish with it. Fix. Export, flatten, add.

## D. Redirect map
- [ ] **D1 Every A and B page has a row.** **Stop.** Fault. Any missing. Fix. Add.
- [ ] **D2 The target is the same subject.** Read the two titles side by side. Fault. The nearest folder. Fix. The nearest page, or 410.
- [ ] **D3 Home page rows.** Fault. More than a handful. Fix. Real matches.
- [ ] **D4 One hop.** Fault. Old to older to new. Fix. Flatten.
- [ ] **D5 Targets exist on staging.** Fault. A page nobody built. Fix. Build it or choose again.
- [ ] **D6 No double rows.** Fault. Two targets for one address. Fix. One.
- [ ] **D7 Patterns do not swallow single rows.** Fault. A rule above catches an A page. Fix. Single rows first.
- [ ] **D8 410 rows have a reason.** Fault. Blank. Fix. "No clicks, no links, no match".
- [ ] **D9 A person approved each A row.** Fault. No name. Fix. Get it.

## E. Staging
- [ ] **E1 Closed by a login.** Fault. Only robots.txt. Fix. Password.
- [ ] **E2 It can be crawled by you.** Fault. The firewall stops the crawler. Fix. Allow your address.
- [ ] **E3 It holds real content.** Fault. Sample texts, so nothing can be compared. Fix. Load before the check.
- [ ] **E4 No page links to the old or live site by mistake.** Fault. Full addresses to the live host. Fix. Replace.
- [ ] **E5 No internal link hits a redirect or error.** Fault. Any from a template. Fix. Correct.
- [ ] **E6 404 is a 404.** Fault. 200, or a jump home. Fix. Before launch.
- [ ] **E7 robots.txt and sitemap for the new site are ready.** Fault. "Later". Fix. Files prepared and read.

## F. Templates that rank
- [ ] **F1 Main text is there without scripts.** **Stop.** Fault. An empty shell. Fix. Server render.
- [ ] **F2 A pages have the same words on what earns clicks.** **Stop.** Fault. Sections cut. Fix. Put them back.
- [ ] **F3 Titles and headings were carried over.** **Stop** on A pages. Fault. Pattern titles. Fix. Import the old ones.
- [ ] **F4 Links in to A pages.** Fault. Half are gone with the old menu. Fix. Rebuild the blocks.
- [ ] **F5 Canonical is right in the live setting.** **Stop.** Fault. Staging host fixed in the code. Fix. From the site address setting.
- [ ] **F6 Pictures.** Names, alt text, sizes. Fault. New names, no redirect. Fix. Keep names, or add rows.
- [ ] **F7 Structured data.** Same types, right values. Fault. Lost or doubled. Fix. `schema-markup`.
- [ ] **F8 Lists.** Page two, filters, sorting. Fault. Endless scroll, or every filter open. Fix. Rules from `technical-seo`.
- [ ] **F9 Phone version.** Fault. Parts left out. Fix. Same content.
- [ ] **F10 Languages.** hreflang uses new addresses, both ways. Fault. Old ones. Fix. From the same table as the map.

## G. Redirect tests
- [ ] **G1 All A pages on the real server.** **Stop.** Fault. Tested only in a file. Fix. See the method below.
- [ ] **G2 A hundred others, drawn blind.** Fault. Only neat ones. Fix. Include odd ones.
- [ ] **G3 Status is 301 or 308.** Fault. 302. Fix. Change the rule.
- [ ] **G4 With parameters.** Add `?utm_source=test`. Fault. It fails or loses the tag. Fix. Keep the query part.
- [ ] **G5 Encoded and capital letters.** Fault. 404. Fix. A rule.
- [ ] **G6 Twenty opened and read.** Fault. Only codes were checked. Fix. Read them.
- [ ] **G7 Speed with all rules loaded.** Fault. Each page is slower. Fix. A map file in place of thousands of patterns.

## H. Tracking
- [ ] **H1 The tag fires once on every template.** Fault. None on the basket. Fix. Add.
- [ ] **H2 Main events arrive.** Fault. Untested form. Fix. One test each, agreed with the owner.
- [ ] **H3 Consent works.** Fault. Everything blocked, or nothing. Fix. Test both choices.
- [ ] **H4 Own domain is not counted as a referrer.** Fault. Visits break between hosts. Fix. Settings.
- [ ] **H5 Search properties for all new hosts are verified.** Fault. After launch. Fix. Before.
- [ ] **H6 A mark on the chart.** Fault. Nobody remembers the hour. Fix. Write it down.

## I. Launch day
- [ ] **I1 Password, noindex and blocks are off.** **Stop and go back** if they cannot be removed at once. Look at source, headers and robots.txt.
- [ ] **I2 Redirects are live.** Fault. Any A page fails. Fix. Within the hour.
- [ ] **I3 https on every host.** Fault. A warning on `www` or the old domain. Fix. The old domain needs a certificate as well.
- [ ] **I4 New crawl.** Fault. Links to old or staging hosts. Fix. Replace.
- [ ] **I5 New sitemap sent.** Fault. Only the old one is known. Fix. Submit the new one. The old one may stay for some weeks as a counter, but Google does not need it.
- [ ] **I6 Buy, book, send.** Fault. Any fails. Fix. The owner decides on the way back.
- [ ] **I7 Caches were cleared.** Fault. Old pages at some visitors. Fix. CDN too.
- [ ] **I8 Links under your control.** Profile, social pages, adverts, mail footers. Fault. Old address. Fix. That day.

## J. First two weeks
- [ ] **J1 404 log each day.** Fault. Nobody reads it. Fix. A name. Add rows for anything with visits.
- [ ] **J2 A pages each day.** Fault. Only totals. Fix. A table.
- [ ] **J3 Old and new added together.** Fault. A false fall. Fix. One chart.
- [ ] **J4 Bots get through.** Fault. The new firewall blocks them. Fix. Crawl stats and log.
- [ ] **J5 Nobody edits A pages.** Fault. Two causes at once. Fix. Freeze them, four weeks as a starting value.
- [ ] **J6 The trigger is known.** Fault. "We keep an eye on it". Fix. Number, date, person.

## K. Closing
- [ ] **K1 Old domain is renewed for years.** Fault. On a card that expires. Fix. Long term, owner's account.
- [ ] **K2 Redirects live somewhere that stays.** Fault. On the old server that will be cancelled. Fix. Move them, then test again.
- [ ] **K3 Strong links were updated.** Fault. None. Fix. Ask the best thirty.
- [ ] **K4 Report at week 12.** Fault. It fades out. Fix. Benchmark against now, by template.
- [ ] **K5 Lessons.** Fault. None written. Fix. Five lines for the next move.

## L. Lines by kind of move
- [ ] **L1 https.** Pictures, scripts and forms with `http://`. Fault. Mixed content. Fix. In the database and theme.
- [ ] **L2 New domain.** What the domain was before. Look at the Internet Archive. Fault. Spam or another firm. Fix. Another name, or know the risk.
- [ ] **L3 New name.** "Formerly" on home, about and contact. Fault. Customers think it is another firm. Fix. A line for at least a year.
- [ ] **L4 Shop platform.** Product addresses, variants, reviews, old orders. Fault. Reviews lost. Fix. Export and import them, test on ten.
- [ ] **L5 Site builder.** Forced address forms such as a fixed folder. Fault. Found late. Fix. Put them in the map from the start.
- [ ] **L6 Two into one.** For each pair, one survivor with a reason. Fault. Both texts pasted together. Fix. The merge steps in `topical-map`.
- [ ] **L7 Subdomain to folder.** Two systems, one host. Fault. Two robots.txt, two sitemaps, one lost. Fix. One file, and an index of sitemaps.
- [ ] **L8 Part sold.** Who redirects, how long, who pays. Fault. Only spoken. Fix. In the contract.

## How to join the lists
1. Bring all addresses into one form. Lower case host, no `#`, tracking tags off, one slash rule. Keep the first form in a second column.
2. Add a column for each source with yes or no.
3. Remove doubles by the clean form.
4. Add clicks, leads and linking domains.
5. Request each address once and note today's status.
6. Sort by linking domains, then by clicks. Read the top two hundred by eye.

## How to match old and new addresses
| Pass | Match by | Trust |
|---|---|---|
| 1 | Same path | High. Sample ten |
| 2 | Same product or article number | High. Sample ten |
| 3 | Same title or H1 | Middle. Read all A pages |
| 4 | Same words in the main text | Middle. Read all |
| 5 | By hand | For what is left, best first |

A script may suggest. A person approves every A page, since a match on words can still be the wrong year, size or town.

## How to write pattern rules safely
- One rule for one folder. Name three addresses it should catch and three it should not, and test all six.
- Anchor the start and the end, so a rule for `/blog/` does not catch `/blog-tools/`.
- Order. Single rows, then narrow patterns, then wide ones. Nothing after a catch all.
- No catch all to the home page. The last rule is a 404.
- Keep the query part unless you have a reason.
- Write beside each rule what it is for and who added it.

## How to test redirects before the switch
Point the old host name to the new server on your own machine only, through the hosts file, or ask the host for a test name with the same rules. Request the list of old addresses by script. Note status, number of hops, final address and final status. Compare the final address with the map, not only with "200". Do the same again an hour after launch on the public server and compare the two files. Lines that differ show what the CDN or DNS changed.

## How to talk about a cut that design wants
Bring three things. The section, the queries it earns, and the clicks. Then offer a way to keep the text and the look. Fold it, move it lower, or set it in two columns. If they still want it gone, let the owner decide with the number in front of them, and write the decision in the plan. Never settle it by saying "SEO needs text".

## How to run the launch call
One person reads the list aloud, one does, one checks. Each line gets a time. Faults go in one table with "now", "today" or "this week". Nobody mends anything that is not in the table. After an hour decide in one sentence. We stay, or we go back. Then meet again at the end of the day and on the next morning.

## Where the search engine facts come from
Read on 26 December 2026.

| Fact | Source |
|---|---|
| Redirects for a year or more, sitemap, chains, all at once or in sections, a few weeks of movement | [Google, site move with URL changes](https://developers.google.com/search/docs/crawling-indexing/site-move-with-url-changes) |
| What the change of address tool covers, 180 days | [Search Console Help, change of address](https://support.google.com/webmasters/answer/9370220) |
| Many old URLs sent to the home page | the same site move guide, under irrelevant redirects |
