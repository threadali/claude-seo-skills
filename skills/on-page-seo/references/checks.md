# On-page checks, one line each

Work through these with the live page open beside three ranking pages. Mark each line pass, fail, not needed or not checked. A fail goes into the change sheet with the current text copied word for word. The title, opening and heading tests with formulas are in `references/elements.md`. The lines here cover what those tests leave out.

## Contents
- A Can it rank, B Search and page type, C Title and snippet
- D First screen, E Headings and structure, F Coverage and body
- G Facts and trust, H Images, video and tables, I Links
- J Structured data and sharing, K Phone, use and next step
- L Checks by page type
- How to read a page properly, and fix recipes

## A. Can it rank at all
- [ ] **A1 Status and index state.** 200, no noindex in tag or header, not blocked. Fault. Any of these. Fix. Stop here and send it to `technical-seo`.
- [ ] **A2 It is in the index.** Check URL Inspection, or search the exact title in quotes with `site:`. Fault. Not found after several weeks. Fix. Read the reason in the index report before touching the copy.
- [ ] **A3 Canonical names this page.** Fault. It names a parent, a filter or an old address. Fix. Self canonical.
- [ ] **A4 No sister page on the same search.** Filter Search Console by the query and look at pages. Fault. Two of your URLs share the impressions. Fix. Choose the winner, move the best parts into it and 301, or give the other a different question.
- [ ] **A5 The text is in the HTML.** Search the raw source for a sentence from the middle. Fault. Missing. Fix. Rendering first, wording later.
- [ ] **A6 At least two related pages link here.** Fault. Only the menu or nothing. Fix. See group I.

## B. Search and page type
- [ ] **B1 One main search is written down.** Fault. The owner names three with different intents. Fix. Pick the one with the best fit to what is sold and list the others as pages of their own.
- [ ] **B2 Same type as the winners.** Count types in the top ten. Fault. Yours is a type that fewer than three of them use. Fix. Rebuild as the right type, or change the target search.
- [ ] **B3 Same format.** Look at list, steps, table, tool, video. Fault. The winners give a table of prices and you give paragraphs. Fix. Lead with that format, keep the prose under it.
- [ ] **B4 Same reader level.** Compare the first paragraph of each. Fault. You define what the searcher already knows, or assume what a beginner does not. Fix. Move the level to match the wording of the search.
- [ ] **B5 Same moment.** Is the reader learning, comparing or buying. Fault. A buying page for a learning search, or the reverse. Fix. Change the next step, and link to the page for the other moment.
- [ ] **B6 Freshness expected.** Read the dates in the top five. Fault. All are from this year and yours is three years old. Fix. Update the facts first, the date after.
- [ ] **B7 Place expected.** Look for a map or town names. Fault. A national page for a local result. Fix. A true service area page, see `local-seo`.
- [ ] **B8 Page owns the related questions.** Read the "people also ask" list for the search. Fault. A question that belongs to this page is answered nowhere on the site. Fix. Add it as a section, or as a short answer in the questions block.

## C. Title and snippet
- [ ] **C1 Shown title equals written title.** Search the page and compare. Fault. The result shows other words. Fix. Bring title, H1 and main anchor closer together, and remove repeats and brand padding.
- [ ] **C2 It stands out in the list.** Paste your title among the ten. Fault. Nobody could say which is yours. Fix. Put the one thing only your page has into it.
- [ ] **C3 Every promise is kept.** Take each claim in the title and find it on the page. Fault. "With prices" and no prices. Fix. Add the content, or drop the words.
- [ ] **C4 Count matches.** For "9 ways" count the ways. Fault. Eight. Fix. Correct the number.
- [ ] **C5 Description matches the page today.** Fault. An old price, an ended offer, last year. Fix. Rewrite it.
- [ ] **C6 Description is not the first line of the page.** Fault. A CMS copied it and cut it mid sentence. Fix. Write one, or set a better pattern.
- [ ] **C7 Address is readable.** Fault. Ids, dates, or words for a different subject. Fix. Leave it if the page earns visits. Use the right form on the next new page.
- [ ] **C8 Visible date is the true one.** Compare the page date, the date in the data and the date in the result. Fault. Three different ones. Fix. Show one "updated" date and feed the data from it.

## D. First screen
- [ ] **D1 Answer or offer is visible without scrolling, on a phone.** Fault. A banner, a large picture and a breadcrumb take the space. Fix. Shrink the picture, move the answer above it.
- [ ] **D2 The reader knows they are in the right place.** Cover everything but the first screen. Fault. A stranger could not say what the page gives. Fix. H1 in the reader's words, then one line of promise.
- [ ] **D3 Nothing covers it.** Load it in a private window. Fault. A sign up box, chat bubble or cookie wall over the first paragraph. Fix. Delay, shrink or move it to the end.
- [ ] **D4 No warm up.** Delete the first paragraph in your head. Fault. Nothing is lost. Fix. Delete it on the page.
- [ ] **D5 Who wrote it or who sells it.** Fault. No name near the top on an advice page, no business name on an offer page. Fix. Add a true one.
- [ ] **D6 Quick route for long pages.** Fault. Over about 1,500 words and no way to jump. Fix. A short linked list of sections, after the answer and not in place of it.

## E. Headings and structure
- [ ] **E1 One visible H1.** Check the rendered page, the logo and any pop-up. Fault. None, two, or one hidden by a style. Fix. Set it in the template.
- [ ] **E2 The outline tells the story.** Read headings only. Fault. Someone could not guess the answer or the order. Fix. Turn labels into statements or questions.
- [ ] **E3 Each heading is answered at once.** Read the first sentence under each. Fault. It introduces instead of answering. Fix. Move the answer up.
- [ ] **E4 Order follows the reader.** Fault. History and background come before cost, steps or the pick. Fix. Reorder by what the search asks first.
- [ ] **E5 No level is chosen for its size.** Fault. H4 straight after H2, or a heading tag on a quote or button. Fix. Correct the level, style it in CSS.
- [ ] **E6 No heading twice.** Fault. The same words above two sections, often from a reused block. Fix. Name what differs, or merge them.
- [ ] **E7 Sections have a fair size.** Fault. One section of 900 words next to three of 40. Fix. Split the long one by question, merge or cut the short ones.
- [ ] **E8 Lists and steps are real lists.** Fault. Numbers typed by hand or line breaks with dots. Fix. Use `<ol>` and `<ul>`.

## F. Coverage and body
- [ ] **F1 Must add rows are answered, not mentioned.** Fault. The word is there and the answer is not. Fix. Give the number, step or rule.
- [ ] **F2 Subject words are natural.** Read three paragraphs aloud. Fault. The search phrase is repeated where "it" would do. Fix. Remove repeats. Never add the phrase to reach a count.
- [ ] **F3 Close terms are there.** Compare with the script's list of words rivals share. Fault. A whole side of the subject is absent. Fix. Add that side, not the word.
- [ ] **F4 Vague words are backed.** Search the page for "many", "fast", "affordable", "high quality", "leading". Fault. No fact in the same sentence. Fix. Give the fact or cut.
- [ ] **F5 One idea is said once.** Fault. The same point in the intro, a section and the close. Fix. Keep the best one.
- [ ] **F6 Exceptions are given.** Fault. Advice with no "unless". Fix. Say when it does not apply.
- [ ] **F7 Something only this page has.** Fault. You cannot point at it in five seconds. Fix. Own photos, own numbers, a tool, a worked case, a named expert's view. If the business has none, that is the finding.
- [ ] **F8 Nothing off the subject.** Fault. A company news block or a second subject in the middle. Fix. Move or remove, after checking which queries it holds.
- [ ] **F9 Copied passages.** Search two polished sentences in quotes. Fault. They exist on the maker's or a rival's site. Fix. Rewrite from your own knowledge.
- [ ] **F10 Leftovers.** Search for "lorem", "[", "TBD", "insert", "H2", "client to confirm". Fault. Any. Fix. Replace or delete.
- [ ] **F11 Spelling, units and money fit the country.** Fault. Dollars and inches for readers in Leeds. Fix. Change them, and check that the advice itself is valid there.

## G. Facts and trust
- [ ] **G1 Every figure has a source and a year.** Fault. A bare number. Fix. Link the first publisher, or remove it.
- [ ] **G2 One fact, one value.** Compare price, time, size and phone across the text, table, questions block, description and data. Fault. Two values. Fix. Ask which is right, then change all of them.
- [ ] **G3 Sources open and still say it.** Click each. Fault. Dead, or the figure has gone. Fix. Find the original again, or cut the claim.
- [ ] **G4 Author is real.** Fault. "Admin", "Team", or a face with no history. Fix. A named person with a page about their work.
- [ ] **G5 Claims of first and best.** Fault. No proof beside them. Fix. Prove, soften or delete.
- [ ] **G6 Reviews and logos are true.** Fault. No source, no date, or the customer never agreed. Fix. Ask the owner for the origin. Remove until answered.
- [ ] **G7 Paid links and own interest are stated.** Fault. A "best" list that hides who pays. Fix. A plain note near the top.
- [ ] **G8 Health, money, law and safety.** Fault. No qualified reviewer. Fix. Name one, or narrow the page to what may be said without one.

## H. Images, video and tables
- [ ] **H1 Each picture does a job.** Fault. A handshake or a smiling headset. Fix. Replace with the thing itself, or remove.
- [ ] **H2 Words inside pictures are also in the text.** Fault. A price list or steps only in an image. Fix. Put them in the page.
- [ ] **H3 Words inside pictures are right.** Zoom in and read. Fault. An old price, another model, a different brand. Fix. Replace the picture.
- [ ] **H4 Alt text says what is shown.** Fault. A file name, the search phrase repeated, or empty on a picture that informs. Fix. One plain sentence.
- [ ] **H5 Tables are HTML and have headers.** Fault. A picture of a table, or no `<th>`. Fix. Rebuild it, with units in the header.
- [ ] **H6 Tables work on a phone.** Fault. Columns cut off. Fix. Fewer columns, or a scroll inside the table.
- [ ] **H7 Video has text beside it.** Fault. A clip that holds the answer alone. Fix. A summary under it, and a transcript for long ones.

## I. Links
- [ ] **I1 Links in come from the right pages.** List pages on your site that mention the subject. Fault. The strongest does not link here. Fix. Give the page, the sentence and the anchor.
- [ ] **I2 Anchors name this page's subject.** Fault. "Read more", or five links with one stiff phrase. Fix. Natural wording that differs from page to page.
- [ ] **I3 No anchor thief.** Search your site for the main phrase used as a link. Fault. It points to another page. Fix. Repoint it here.
- [ ] **I4 Up, across and on.** Fault. No link to the parent, a sibling or the next step. Fix. One of each, where the text raises the question.
- [ ] **I5 Links work.** Click all. Fault. 404, redirect, `#`, or a test address. Fix. Use the final address.
- [ ] **I6 Links out support facts.** Fault. None on a page full of figures, or a rival given the best anchor. Fix. Link the original source.
- [ ] **I7 Links do not leak buyers.** On a page meant to sell, count exits above the main button. Fault. More ways out than in. Fix. Move them below.

## J. Structured data and sharing
- [ ] **J1 Type fits the page and parses.** Fault. Article on a product, or an error. Fix. `schema-markup`.
- [ ] **J2 Values equal the page.** Fault. Price, date, rating or name differ. Fix. Feed both from one field.
- [ ] **J3 One of each main type.** Fault. The theme and a plugin both print it. Fix. Turn one off.
- [ ] **J4 Questions block in data is visible on the page.** Fault. Marked up and not shown. Fix. Show it or remove the markup.
- [ ] **J5 Shared link looks right.** Check the sharing title, text and picture. Fault. Missing, a logo, or another page's picture. Fix. Set them for this page.

## K. Phone, use and next step
- [ ] **K1 The answer is found in ten seconds on a phone.** Ask someone new to try. Fault. They scroll past it. Fix. Move it, or make it look like an answer.
- [ ] **K2 Text is readable.** Fault. Pale grey, tiny, or lines that run edge to edge. Fix. Template change.
- [ ] **K3 One main action, and it works.** Click it. Fault. Two rival buttons, a dead link, or a form error. Fix. One action, tested. Ask before sending any real form.
- [ ] **K4 The button says what happens.** Fault. "Submit". Fix. "Get a price by email".
- [ ] **K5 The action fits the moment.** Fault. "Buy now" to someone who asked what it is. Fix. The next question's page first.
- [ ] **K6 Nothing jumps.** Watch it load. Fault. Text moves when an ad or picture arrives. Fix. Give it a fixed size.

## L. Checks by page type
### Article or guide
- [ ] **L1** The one line answer could be quoted alone. Fault. It leans on the title for its subject. Fix. Name the subject in the sentence.
- [ ] **L2** The page ends when the question is answered. Fault. A recap and a sales block. Fix. Cut to one next step.

### How to
- [ ] **L3** Tools, time and skill come before step one. Fault. A tool first appears in step six. Fix. List it at the top.
- [ ] **L4** Each step has one action and what the reader should see. Fault. Three actions in one step. Fix. Split.
- [ ] **L5** Warnings sit before the step. Fault. After it. Fix. Move them up.

### Comparison or best list
- [ ] **L6** The pick is on the first screen, per kind of reader. Fault. "It depends". Fix. Two or three clear picks.
- [ ] **L7** Every option has a weakness, yours too. Fault. Only praise. Fix. Add the true limit.
- [ ] **L8** The test is described. Fault. "We reviewed" with no who, when or how many. Fix. Say it, or say it is a comparison of public facts.
- [ ] **L9** Prices carry a check date. Fault. None. Fix. Add it and a reminder to recheck.

### Category page
- [ ] **L10** Products start on the first screen. Fault. 300 words on top. Fix. Two lines above, the rest below the grid.
- [ ] **L11** Help text helps to choose. Fault. It praises the category. Fix. Size, use, material, with links to filters that exist.
- [ ] **L12** The name is what buyers say. Fault. An internal range name. Fix. Common name first.

### Product page
- [ ] **L13** Own description. Fault. The supplier's text. Fix. Start with best sellers. See `ecommerce-seo`.
- [ ] **L14** Facts a buyer needs to decide are in text. Size, fit, material, what is in the box, delivery, returns. Fault. Any missing or only in a picture. Fix. Add from the maker's sheet.
- [ ] **L15** Model number and exact name are on the page. Fault. Missing, though people search it. Fix. Add them near the title.

### Service or landing page
- [ ] **L16** What, for whom, where and how to start are on the first screen. Fault. A slogan. Fix. Say the four.
- [ ] **L17** Price, or how the price is set. Fault. Silence, when ranking pages give a range. Fix. Ask the owner for an approved range.
- [ ] **L18** Proof from this service. Fault. General company praise. Fix. A real job with a place and a date.
- [ ] **L19** It could not belong to a rival. Swap the name. Fault. It still reads true. Fix. Add what only you do, with proof.

### Service in one town
- [ ] **L20** True local detail. Fault. Only the town name changes between pages. Fix. Jobs done there, travel time, local rules, or keep one area page.

### Home page
- [ ] **L21** It says what the business is in one sentence. Fault. A mood line. Fix. What, for whom, where.
- [ ] **L22** It targets the brand and the broad subject, not a sub page's search. Fault. It outranks the right page. Fix. Link clearly to that page and drop the phrase from the home title.

### Software feature page
- [ ] **L23** The job is named before the feature. Fault. A product term nobody searches. Fix. Problem first, feature name second.
- [ ] **L24** A real screen is shown and explained. Fault. An abstract drawing. Fix. A true screenshot with a caption.

## How to read a page properly
1. Load it on a phone sized window, in private mode, with no login. Write down what the first screen gives.
2. Open every tab, accordion, "read more" and carousel slide. Read the text inside. Hidden text holds the oldest facts.
3. Read all of it once without notes. Then again with this list.
4. Read what is not on screen. Title, description, alt text, data, sharing tags.
5. Do the same for three ranking pages before writing any proposal. Skimming their headings is not reading them.

## Fix recipes, smallest first
**Minutes**
- **Title rewrite.** Write down the search, the promise, and the one thing only this page has. Draft three. Drop any that a rival could use. Check the length. Keep the old title in the sheet.
- **Opening rewrite.** Find the sentence on the page that answers the search. It is often in the fourth paragraph. Move it to the top, add the number, cut what stood before it.
- **Heading repair.** For each heading ask "what does this section tell me", and write that answer as the heading.
- **Links in.** Search your own site for the subject, open the best three pages, find the sentence, write the link. Do not add a new sentence if one already fits.

**Hours**
- **Add a missing section.** Take the must add row. Get the fact from the owner or an original source. Write the answer first, then proof, then what to do. Place it by reader order, not at the end.
- **Table from prose.** List the options as rows, the deciding facts as columns, units in the header, a source and date under it. Delete the prose it replaces.
- **Merge two pages.** Keep the address with the most clicks and links. List what each has that the other lacks. Move it over, rewrite as one piece, 301 the other, then change internal links to the kept address.

**Days**
- **Change the page type.** Brief it as new with `content-brief`, keep the address if the subject is the same, and carry over the sections that earn clicks.
- **Create the missing proof.** A small test, photos of real work, or numbers from the business. Plan it with the owner.

**Needs a yes first**
- Any address change, any merge, any removal of a section with clicks, any price or guarantee, and any change to a page in the top three.
