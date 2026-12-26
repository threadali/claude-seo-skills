# Image checks and techniques

SKILL.md holds the method, the file rules and the score. This file holds the lines to tick with the image open in front of you, and the techniques for large sites. A line about what an image shows can be ticked only by someone who has looked at it. A fail carries the page, the file name and what was seen.

## Contents
- Which groups to run
- A Does it belong, B Truth of the picture, C Words and numbers inside it
- D Alt text, E The file, F Loading, G Sizes and screens
- H Being found, I Around the image, J Rights and people
- K Lines by type of site, L The upload habit
- How to look at 500 images in an afternoon
- How to write alt text for a hard image
- How to find the image that loads last
- How to turn a picture of a table into a table
- How to spot a made or borrowed picture
- What to photograph next
- An upload rule to hand over
- Where the search facts come from

## Which groups to run
| Job | Groups |
|---|---|
| "Write alt text" | A, D, then J for people |
| "The page is slow" | E, F, G |
| "Not in image search" | H, I, then B |
| Product photos | B, C, D, K |
| Whole site | A to J on templates and best pages, then L |

## A. Does it belong
- [ ] **A1 It has a job.** Cover it with your hand. Fault. Nothing is lost. Fix. Remove it, or treat it as decoration with an empty alt.
- [ ] **A2 It stands beside its words.** Fault. The photo of step 4 sits under step 2. Fix. Move it.
- [ ] **A3 It is not a repeat.** Fault. The same team photo on nine pages. Fix. One place, and a picture for each page that needs one.
- [ ] **A4 It is not a mood.** Fault. Handshakes, light bulbs, a woman with a headset. Fix. A real thing the firm does, or none.
- [ ] **A5 The number fits.** Fault. One picture on a page where the buyer chooses by eye, or thirty on a page about prices. Fix. Look at what the ranking pages show and at what buyers ask.

## B. Truth of the picture
- [ ] **B1 Right product.** Compare shape, colour, buttons and ports with the maker's sheet. Fault. A sister model. Fix. Replace today.
- [ ] **B2 Same product through the gallery.** Fault. The handle changes between photo 2 and 5. Fix. One set from one item.
- [ ] **B3 Variant and picture agree.** Choose each colour. Fault. Blue is picked and black is shown. Fix. Tie the photo to the variant.
- [ ] **B4 What is in the box.** Fault. A stand or cable in the photo that is not included. Fix. Say so in the caption, or retake.
- [ ] **B5 Before and after.** Fault. Other light, other angle, or another place. Fix. Same spot, same light, dated.
- [ ] **B6 Place.** Fault. A foreign street on a local page. Fix. A photo taken there.
- [ ] **B7 Year.** Fault. Old packaging, old logo, an old screen. Fix. New photo.
- [ ] **B8 Another firm's mark.** Zoom into labels, vans, screens and backgrounds. Fault. Any not meant. Fix. Replace, and ask where the photo came from.

## C. Words and numbers inside it
- [ ] **C1 Each number matches the page.** Read every label, size and date aloud beside the text. Fault. 45 cm in the picture, 48 in the table. Fix. Ask which is right, then correct both.
- [ ] **C2 Prices and offers.** Fault. An ended sale in a banner. Fix. Take prices out of pictures for good.
- [ ] **C3 Sums.** Work them out again. Fault. A saving that does not add up. Fix. Correct or remove.
- [ ] **C4 It can be read on a phone.** Fault. Text the size of a pinhead. Fix. Real text on the page, and a simpler picture.
- [ ] **C5 Language.** Fault. A foreign panel or caption. Fix. Local version, or explain in the caption.
- [ ] **C6 The key fact is also in the text.** Fault. Only in the picture. Fix. One sentence beside it.
- [ ] **C7 Claims.** Fault. "Best", "tested" or a seal that nobody can show. Fix. Proof, or a new picture.

## D. Alt text
- [ ] **D1 Read aloud without the picture.** Fault. You cannot tell what is there. Fix. Name the thing, then the detail that matters here.
- [ ] **D2 It fits this page.** Fault. The right description of the wrong point. Fix. See the illustration in SKILL.md.
- [ ] **D3 Not the caption again.** Fault. Both say the same, so a listener hears it twice. Fix. Alt says what is seen, caption says what it means.
- [ ] **D4 Not the title of the page on every image.** Fault. A plugin fills it in. Fix. Turn that off, or make a pattern from real fields.
- [ ] **D5 Linked images say where they lead.** Fault. "Photo of a building" on the link to Contact. Fix. "Contact us".
- [ ] **D6 A link with picture and text.** Fault. The same words twice. Fix. Empty alt when the text beside it says it all.
- [ ] **D7 Buttons made of a picture.** Fault. No name for the basket or the menu. Fix. The action as a word.
- [ ] **D8 Decoration is empty, not missing.** Fault. No `alt` at all. Fix. `alt=""`.
- [ ] **D9 No guess about people.** Fault. Age, origin or feelings. Fix. What they do, and the name only if the page gives it.
- [ ] **D10 Spelling and language.** Fault. Mistakes no eye has seen. Fix. Read the list once as text.

## E. The file
- [ ] **E1 The name says what it is.** Fault. `DSC0042`, `final-final2`. Fix. For new files. Rename old ones only when they are replaced anyway, with a redirect.
- [ ] **E2 No other firm's name in it.** Fault. A supplier's or a rival's shop name. Fix. Ask about rights, then replace.
- [ ] **E3 Format suits the content.** Fault. A photo saved as PNG, or a logo saved as JPEG with grey dust round it. Fix. The table in step 4.
- [ ] **E4 Weight as delivered.** Look in the network tab, not at the original. Fault. Well over the starting value in step 4 with no visible gain. Fix. Lower quality in steps and compare.
- [ ] **E5 Not squeezed twice.** Fault. Blocks and smears, because a compressed copy was compressed again. Fix. Go back to the original.
- [ ] **E6 SVG is really a drawing.** Open it in a text editor. Fault. A photo packed inside. Fix. Save as a photo.
- [ ] **E7 Moving pictures.** Fault. A GIF of several megabytes. Fix. A short silent video with a still picture first.
- [ ] **E8 Originals are kept.** Ask where. Fault. Only the small copies exist. Fix. One folder, named by product or job.

## F. Loading
- [ ] **F1 Which image is the large one.** Use the method below, on a phone. Fault. A guess. Fix. Measure.
- [ ] **F2 It is in the source.** Search the delivered code for its file name. Fault. A script or a style sheet brings it. Fix. A plain `<img>`.
- [ ] **F3 It is not lazy.** Fault. The template puts `loading="lazy"` on all. Fix. Leave it out for the first screen.
- [ ] **F4 Only one has high priority.** Fault. Six do, so none does. Fix. The large one.
- [ ] **F5 The rest wait.** Scroll slowly with the network tab open. Fault. All forty load at once. Fix. Lazy below the first screen.
- [ ] **F6 Nothing jumps.** Reload on a slow connection and watch the text. Fault. It moves down when the picture arrives. Fix. Width and height, or a set shape.
- [ ] **F7 No empty boxes.** Scroll fast. Fault. Grey fields stay grey. Fix. Start loading earlier.
- [ ] **F8 Works with scripts off.** Fault. No product photo at all. Fix. A real `src`.

## G. Sizes and screens
- [ ] **G1 Delivered against shown.** Read both sizes in the inspector. Fault. 3,000 wide, shown at 300. Fix. A smaller copy in `srcset`.
- [ ] **G2 `sizes` tells the truth.** Fault. It says full width and the picture fills a third. Fix. Match the layout, or the browser picks a file that is too large.
- [ ] **G3 Not blurred.** Look on a sharp phone screen. Fault. Too small. Fix. A copy at twice the shown width.
- [ ] **G4 The subject survives the crop.** Look at phone and list view. Fault. Heads cut, product half out. Fix. Another crop for small screens.
- [ ] **G5 Lists have one shape.** Fault. Tall and wide mixed, so rows are ragged. Fix. One ratio, same background.
- [ ] **G6 Zoom shows more.** Fault. The same small file, larger. Fix. A large copy, loaded only on zoom.

## H. Being found
- [ ] **H1 The address opens by itself.** Copy it into a private window. Fault. An error or a login. Fix. Free access.
- [ ] **H2 robots.txt of the host that serves it.** Often another host than the page. Fault. The folder is closed. Fix. Open it.
- [ ] **H3 The address stays.** Compare with last month's crawl. Fault. New addresses with the same picture. Fix. Keep the old ones, stop the renaming.
- [ ] **H4 The page can be indexed and is linked.** Fault. A gallery reached only by script. Fix. Links to it.
- [ ] **H5 The main picture is named the same everywhere.** Page, `og:image`, structured data. Fault. Three different ones, or a logo. Fix. One.
- [ ] **H6 Search your own site for it.** Image search with `site:` and the product name. Fault. Old or wrong pictures come first. Fix. Find where they are still in use.
- [ ] **H7 It is not the picture everyone has.** Search by image. Fault. Fifty shops show the same maker's photo. Fix. Own photos for the best sellers.

## I. Around the image
- [ ] **I1 The heading above is on the same subject.** Fault. "Our philosophy" above a photo of a boiler. Fix. Move or rename.
- [ ] **I2 A caption where it helps.** Fault. A chart with no word on what it shows. Fix. The finding in one line, with source and year.
- [ ] **I3 One page for one picture.** Fault. Each photo has an empty page of its own, made by the CMS. Fix. Switch that off and redirect those pages to the parent.
- [ ] **I4 Charts have their numbers in text.** Fault. None. Fix. A small table or three sentences.

## J. Rights and people
- [ ] **J1 Who made it.** Ask for every key picture. Fault. "From the internet". Fix. Take it out until it is settled.
- [ ] **J2 The licence covers this use.** Fault. Bought for a flyer, used on a shop. Fix. The owner checks the terms.
- [ ] **J3 Credit where it was promised.** Fault. Missing. Fix. Name beside the picture.
- [ ] **J4 People agreed.** Staff, clients, children. Fault. Nobody asked. Fix. Written consent, or another photo.
- [ ] **J5 Private things.** Number plates, house numbers, screens, papers on a desk. Fault. Can be read. Fix. Retake or blur.
- [ ] **J6 Place in the file.** Fault. A customer's home can be found from the photo. Fix. Remove the location before upload.

## K. Lines by type of site
- [ ] **K1 Shop. The photo that answers the question.** Fault. Six angles, and none shows the size. Fix. One in use, one with a scale, one of the detail buyers ask about.
- [ ] **K2 Shop. Clean main photo.** Fault. Text or badges on it. Fix. Badges as page elements, and check the picture rules of each shopping feed you use.
- [ ] **K3 Local. Own work.** Fault. Stock photos of other people's jobs. Fix. Ten jobs, each with task, area and month.
- [ ] **K4 Food and travel. The finished thing first.** Fault. Six screens of story before the dish. Fix. The best photo at the top.
- [ ] **K5 Software. Screens are current and clean.** Fault. Test data, real customer names or an old version. Fix. A prepared demo account.
- [ ] **K6 Publisher. The main picture tells the story.** Fault. The same stock photo on every article on the subject. Fix. Own photo, chart or map.
- [ ] **K7 Property and hotels. Truth in the angle.** Fault. A lens that doubles the room. Fix. A true one, and a floor plan.
- [ ] **K8 Health.** Fault. Results shown with no date, consent or note that results differ. Fix. Send to `eeat-audit` before it goes live.

## L. The upload habit
- [ ] **L1 One person answers for it.** Fault. Nobody. Fix. A name.
- [ ] **L2 The field for alt text cannot be skipped.** Fault. Empty by default. Fix. The CMS asks, with a box for "decoration".
- [ ] **L3 The system makes the small copies.** Fault. Editors do it by hand. Fix. A setting.
- [ ] **L4 Ten new uploads, a month later.** Fault. The old habits. Fix. Show two good and two bad ones to the team.

## How to look at 500 images in an afternoon
1. Export the image list from a crawl and take out icons, tracking pixels and repeats of one file.
2. Sort by the number of pages and by visits to those pages. The first 50 get a full look.
3. For the rest, make a sheet of small pictures with a number and the file name under each, about 30 to a screen.
4. Go through three times with one question each time. Wrong thing? Words or numbers in it? Looks borrowed or made?
5. Open only the marked ones large.
6. Write the numbers down as you go. "14, 22, 87 other brand".

Do not write alt text from the small sheet. It is for finding faults.

## How to write alt text for a hard image
| Image | Do | Example |
|---|---|---|
| Chart | Say the finding, and put the data in the text | "Sales rise each spring and fall by half in winter" |
| Map | Say what it tells, not every road | "The shop is two streets north of the station" |
| Screenshot | The screen and what is marked | "Settings page with the export button at the top right" |
| Step in a guide | The action | "Turning the valve a quarter turn to the left" |
| Collage | The group, not each part | "Four kitchen fronts in oak, white, grey and green" |
| Group of people | What they do | "Two fitters lifting a panel onto a flat roof" |
| Painting or design | Kind, subject, maker if the page says so | "Pencil sketch of the first chair design" |
| Diagram with parts | The idea in a line, and the parts as a list in the text | "How warm air moves through the unit" |

If one sentence will not do, the content belongs in the page, where everyone can read it.

## How to find the image that loads last
1. Open the page in a private window at phone size, with the connection set to slow in the developer tools.
2. Record a performance trace and reload. Look for the mark called LCP and click it. The tool names the element.
3. If it is a picture, look at its line in the network tab. When did the request start? A late start is a loading fault (F2, F3). An early start and a long bar is a weight fault (E4).
4. If it is text, the picture is not your problem. Tell a performance specialist.
5. Repeat on two more pages of the template. Then change the template, not the page.

## How to turn a picture of a table into a table
Copy the values by reading, not by a tool alone. Have a second person compare all numbers with the picture. Put the units in the column heads. Mark cells you cannot read as open and ask. Then remove the picture. If it is a drawing people like, keep it below the table with a short alt text.

## How to spot a made or borrowed picture
These are hints. Report "may be", and ask.
- The file name holds a generator's name, a stock site's number or another shop's name.
- Letters on signs, screens and labels are not real words.
- The product changes shape from one picture to the next.
- Pipes, cables or fingers lead nowhere.
- Search by image shows it on older pages that belong to somebody else.
- The light on the object does not match the room.

A made picture can serve as decoration. It cannot serve as proof of a product, a place, a team or a result.

## What to photograph next
Rank by use, not by beauty.
1. The best sellers that still show a maker's photo.
2. The question support hears most. "How big is it?" "Where does the cable go?"
3. The step in a guide where readers get stuck.
4. The jobs of this month, before and after, from one spot.
5. The people named on the site.

For each, write one line for the person with the camera. What must be in the frame, from where, and what must not be seen.

## An upload rule to hand over
Give the team this, with their own names in it.
1. Name the file for what it shows, in small letters with hyphens.
2. Upload the good original. The system makes the small ones.
3. Write one sentence that would make sense on the phone. If the picture is only decoration, tick the box.
4. No prices, dates or offers inside a picture.
5. Only pictures we made or have a licence for. People have said yes.
6. Look at the page on your phone before you leave it.

## Where the search facts come from
Read on 26 December 2026.

| Fact | Source |
|---|---|
| CSS images are not indexed, sitemap entries, file names, formats including AVIF and WebP, one address per image | [Google, images](https://developers.google.com/search/docs/appearance/google-images) |
| `max-image-preview:large` | [Google, robots meta tag](https://developers.google.com/search/docs/crawling-indexing/robots-meta-tag) |
| Discover asks for images at least 1,200 pixels wide | [Google, Discover](https://developers.google.com/search/docs/appearance/google-discover) |
| `fetchpriority` for the largest image | [web.dev, fetch priority](https://web.dev/articles/fetch-priority) |
| Empty alt for decoration | [W3C, decorative images](https://www.w3.org/WAI/tutorials/images/decorative/) |
