---
name: image-seo
description: Make the images on a page or site findable in image search and light enough to load fast, with an image sheet that gives each one a file name, alt text, format, size and loading rule. Use when asked about image SEO, image optimisation for search, how to write alt text or alt tags, missing alt text from an audit, image file names, WebP or AVIF, image sitemaps, why images do not show in Google Images, product photo SEO, or lazy loading and images that slow a page down.
metadata:
  version: 2.0.0
---

# Image SEO

Images earn traffic in two ways. They rank in image search, and they decide how fast the page loads and how it looks in results. Both come from the same handful of settings, and they go wrong on every upload when nobody owns them.

**Source.** Built from the working method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)) on client sites.

## Ground rules
- **Never describe an image you have not seen.** Mark it "needs a look" and leave the alt text open.
- **Never invent** a colour, a size, a place or a person's name for alt text.
- **Do not name or guess who a person is,** or describe their race, health or religion, unless the page itself says it and it matters.
- **Do not rename or move** live image files without a redirect. Image search has to learn the new address.
- **Keep the originals.** Compress copies.
- **Check the right to use** each image. A photo from a search result is not free.

## Where the facts come from
The image itself, opened large. Then the page text around it, the product data, and the person who took it. A file name or an old alt text is a hint, not proof. If the photo shows a different model from the page, that is a finding for the owner, not something to smooth over.

## Start with the case
| Site | Goal | First job |
|---|---|---|
| Shop | Found by eye, correct product, fast lists | Template for product and gallery images |
| Recipes, travel, design, property | Image search traffic | Original photos, large preview, stable URLs |
| Local trade | Proof of work | Own job photos with place and task in the text |
| Publisher | Large image in results and Discover | Main image at least 1,200 pixels wide, right metadata |
| Software or B2B | Clarity and speed | Readable screenshots, diagrams with text beside them |
| One page | That page | Steps 1 to 6 |

## Before you start (restate in four lines)
1. The page, template or site in scope.
2. What the images are for.
3. Whether image search matters for this business.
4. What you can see. The rendered HTML, a crawl export of images, or only the page in a browser.

## Questions worth asking
1. Can you send the image files or let me open the page? Default. Tags only, alt text marked "needs a look".
2. Who uploads images, and through which system? Default. Rules written for any CMS.
3. Do you own or license these photos? Default. Listed as "not checked".

## Checks along the way
`references/checks.md` holds the lines to tick in twelve groups, each with the fault and the fix, and a table of which groups fit which job. It also shows how to look at 500 images in an afternoon, how to write alt text for charts, maps and screenshots, how to find the image that loads last, how to spot a made or borrowed picture, what to photograph next, and an upload rule to hand to the team.

## The method

### Step 1. List the images
Save the loaded page and run the script, or use the image tab of a crawl export.

```
python scripts/check_images.py page.html
```

One row per image with its zone (first screen, body, gallery, menu, footer). Images set as CSS backgrounds are not in the list, so look for those by eye.

### Step 2. Look at every image
Open each one large and answer five questions.
1. What does it show, in one sentence to someone on the phone?
2. Does it match the page? Right model, colour, place, year.
3. Is there text in it? Does that text agree with the page (price, size, date)?
4. Does it carry another company's logo, watermark or file name?
5. Was it made by a generator? Fine as decoration, not as proof of a product, place or team.

On a big site do this for templates, best sellers and the 50 most seen pages.

### Step 3. Give each a role and write the alt text
| Role | Alt text |
|---|---|
| Content image | What the image shows, as you would say it to someone on the phone. Name the product, the place or the action |
| Chart or diagram | The finding the chart shows, not "bar chart". Put the numbers in the text nearby |
| Functional image (logo link, icon button) | Where it goes or what it does, such as "Home" or "Search" |
| Decoration | Empty, written as `alt=""`, so screen readers skip it |
| Image of text | The text itself. Better still, use real text |

- One sentence, usually. As long as the picture needs and no longer.
- No "image of" or "picture of". The tag already says it is an image.
- Use the search phrase only when it is a true description of the image. One phrase, once.
- Two different images never share the same alt text. Product angles differ ("side view", "sole", "on foot").
- Alt text is for people who cannot see the image first. Text that fails them also fails search.

| Before | After | Why |
|---|---|---|
| `alt="IMG_4471"` | `alt="Brown leather tote bag, front view with brass clasp"` | Says what is there |
| `alt="bag, leather bag, buy leather bags"` | `alt="Leather tote bag held by the handles, about knee length"` | One true description |
| `alt="chart"` | `alt="Battery capacity falls from 100 to 82 percent over six years"` | The finding |
| `alt="arrow icon"` on a link | `alt="Next photo"` | What it does |
| `alt="blue abstract background"` | `alt=""` | Decoration |

For thousands of products build a pattern from data. Name, colour, view, such as `{product} in {colour}, {view}`. It works only if each photo's view is stored, so fix that field first. Check twenty by eye.

### Step 4. Fix the file
| Setting | Rule |
|---|---|
| File name | Plain words with hyphens that describe the image, such as `trail-runner-2-sole.avif`. Never the camera's name. Rename before upload, because a later rename changes the URL |
| Format | AVIF or WebP for photos with a JPEG fallback, SVG for logos and icons, PNG only when you need sharp edges or see through areas |
| Dimensions | No wider than the largest size it is shown at, times two for sharp screens. Serve smaller versions to small screens with `srcset` and `sizes` |
| Weight | As light as it can be before you can see the loss. Most photos on a page should be well under 200 KB. Treat that as a starting value |
| Largest first screen image | Not lazy loaded. Add `fetchpriority="high"` |
| Images below the first screen | `loading="lazy"` |
| Width and height | Always set, on every image |
| Stability | One URL per image for good. Google asks for the same address wherever an image is used, so it can reuse its copy |

A simple responsive pattern, with sizes to adapt.

```html
<img src="/img/trail-shoe-side-800.jpg"
     srcset="/img/trail-shoe-side-400.webp 400w, /img/trail-shoe-side-800.webp 800w, /img/trail-shoe-side-1600.webp 1600w"
     sizes="(max-width: 600px) 100vw, 50vw"
     width="800" height="800" alt="Trail running shoe in grey, side view" fetchpriority="high">
```

### Step 5. Fix the loading
- The largest image on the first screen loads at once, is in the HTML, and has high priority. Never lazy, never added by a script.
- The next few on the first screen load normally.
- Everything below is lazy.
- Every image has width and height, or a set aspect ratio.
- A slider loads the first slide only.

### Step 6. Make sure it can be found
| Check | Fault | Fix |
|---|---|---|
| `<img>` element with a `src` | CSS background, or address only in `data-src` | Use a real `src` |
| robots.txt on the image host | Blocks the folder or CDN | Allow image crawlers |
| Page indexable | noindex page | Open the page, or show the image on one that is open |
| Stable address | New hash at every release | Keep old addresses alive |
| Preview size | No `max-image-preview:large` | Add it to the robots meta tag |
| Main image named | Missing in structured data and `og:image` | Add the same image to both |
| Sitemap | Large catalogue, scripted galleries | Add image entries |

### Step 7. Give it context
Put the image beside the text it illustrates, under a heading on the same subject. Add a caption when it tells the reader something. People read captions. Repeat a chart's key numbers in the text.

### Step 8. Decide what to replace
| Image | Do |
|---|---|
| Stock photo in a key place | Replace with your own |
| Same supplier photo as every rival | Add your own angles, scale and use |
| Wrong product or old packaging | Replace today |
| Text or table as an image | Rebuild as HTML |
| Heavy decoration | Remove |
| Good photo, bad file | Fix the file |

### Step 9. Hand over the sheet and the template
Fix the template before single images. One change to the image component can fix ten thousand photos. Then write a short upload rule for the people who add images. Name, size, alt, view.

## Judgement calls
| Situation | Do this |
|---|---|
| Thousands of images with no alt text | Template pattern first, then best sellers by hand. Say how many were looked at |
| Good old files with bad names | Leave the names. Fix alt text, size and loading |
| The designer wants the main picture as a background | Ask for an `<img>` styled to fill the space, so it keeps an address, an alt text and priority |
| A lighter file looks slightly worse | Show both at real size on a phone. If nobody can point at the difference, take the lighter one |
| Only the supplier's photo exists | Use it, and add one photo of your own that shows scale or use |
| A nice photo shows the wrong model | Out today, even if the page has none for a week |
| The page is slow and the images are fine | Say so and hand over. Do not squeeze them further |
| An image might need a longer description | Put the content in the page, keep the alt short |

## Judge the images
Say how each part stands, with the count behind it.
1. Alt text is true, useful and unique on every content image.
2. The first screen image is in the HTML, not lazy, with high priority.
3. No image is wider than needed or heavy.
4. Width and height are set.
5. Images match the page, and the right to use them is known.
6. Images can be found, keep their address and are named in the data.

Then name the one fix that helps most people. A picture of the wrong product comes first, then a slow main image, then missing alt text. If images were not seen, say that alt text was not judged.

## Places a quick pass misses
- The `alt` that differs between the list, the product page and the zoom view.
- Logos that link home with an empty alt.
- Icon buttons with no name.
- Images shown only on phones or only on desktop.
- Animated GIFs that weigh more than the rest of the page. Use a short video.
- SVG files with a photo hidden inside.
- Photos with location data in the file. Strip it for private homes.
- The sharing image, which may still show an old brand.
- Alt text in the wrong language on translated pages.
- Images on a CDN host with its own robots.txt.

## Output
Save as `seo/images-<slug>-<date>.csv`. The sheet is a table. The summary and template notes are short bullets.
1. Summary in three sentences. How many images, the share with a problem, the one template change that fixes most.
2. Image sheet.

| Page | Current file | Role | New file name | Alt text | Format | Shown size | Loading | Problems | Priority | Effort |
|---|---|---|---|---|---|---|---|---|---|---|

3. Template changes, in order of images fixed, each with a test and expected effect.
4. Images to replace, with the reason and what to shoot.
5. Upload rule for the team.
6. What was not checked.
7. Limits.

## Done means
- Every content image has true alt text, or is marked "needs a look" with a name beside it.
- No two different images share alt text.
- The main image was tested on a phone, loads first and does not make the page jump.
- No image shows a wrong product, an old price or another company's mark.
- The template was fixed and a new upload was checked.
- Groups in `references/checks.md` that fit the job and were not checked are named.
- Renamed files have redirects.

## Rules that matter
- Alt text is for people who cannot see the image first. Text that fails them also fails search.
- Do not add keywords to alt text. It reads as spam to people and to search engines.
- Full Core Web Vitals work belongs with a performance specialist. This skill covers the image part.

## Example
A product page saved as `examples/product-page.html`. This is part of the script output, unedited.

```
python scripts/check_images.py examples/product-page.html
```

| # | File | Alt text | Problems |
|---|---|---|---|
| 1 | IMG_4471.jpg | (none) | no alt attribute. file name says nothing about the image. no width and height, the page can jump as it loads. first image is lazy loaded, it may be the largest element on screen. jpg with no WebP or AVIF version offered. one size for every screen, no srcset |
| 3 | trail-runner-2-sole.jpg | running shoes best running shoes trail running shoes cheap running shoes | alt repeats the same words. jpg with no WebP or AVIF version offered. one size for every screen, no srcset |
| 4 | trail-runner-2-on-wet-rock-800.jpg | Runner wearing the Trail Runner 2 crossing a wet rock slab | none |
| 6 | size-chart.png | Image of size chart | alt starts with filler words. png with no WebP or AVIF version offered. one size for every screen, no srcset |

The image sheet rows that follow from it.

| Current file | Role | New file name | Alt text | Loading |
|---|---|---|---|---|
| IMG_4471.jpg | Content, main product photo | trail-runner-2-side-view.avif | Trail Runner 2 trail running shoe in grey, side view | At once, `fetchpriority="high"`, width and height set |
| trail-runner-2-sole.jpg | Content | keep | Sole of the Trail Runner 2 with 5 mm lugs | Lazy |
| size-chart.png | Image of text | keep | Better as a real HTML table. Until then, "Trail Runner 2 size chart, US 6 to 13 with foot length in centimetres" | Lazy |

Alt text for image 1 is marked "needs a look" until someone confirms the colour and the angle, because the script reads tags and not pixels.

## Illustration
Alt text depends on the page, not only on the picture. Take one photo of the Eiffel Tower at night.

| Page | Alt text | Why |
|---|---|---|
| Travel guide on evening visits | "Eiffel Tower lit up at night, seen from across the Seine" | The view is the point |
| Camera shop, low light lens | "Night photo of the Eiffel Tower with sharp lights and little grain" | The quality is the point |
| Decoration behind a newsletter form | Empty | It adds nothing |

Permission is a separate question. Buildings, artworks and light displays can be protected, so check the rules for the place before commercial use.

## Practical notes
- Automated alt text is a fair first draft for simple photos and poor on products. It will not know the model name.
- Compare AVIF and WebP on five of your own photos before you choose. Look at weight, at the picture at full size, and at how long the files take to make.
- Quality around 75 to 85 is a sensible place to start for photos. Judge by eye at full size.
- Many CMS tools already create sizes. Check what is served before you build another system.
- Image results change slowly, so allow weeks.

## Hand over to
`ecommerce-seo` for product templates and feeds. `schema-markup` for the image property. `on-page-seo` for the text around images. `technical-seo` for blocked hosts and image sitemaps. `content-brief` for pictures to shoot.

## Limits
Say whether you saw the images themselves or only their tags, whether the page was rendered, and that file weight and the largest image on screen were or were not measured.
