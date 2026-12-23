---
name: image-seo
description: Make the images on a page or site findable in image search and light enough to load fast, with an image sheet that gives each one a file name, alt text, format, size and loading rule. Use when asked about image SEO, image optimisation for search, how to write alt text or alt tags, missing alt text from an audit, image file names, WebP or AVIF, image sitemaps, why images do not show in Google Images, product photo SEO, or lazy loading and images that slow a page down.
metadata:
  version: 1.0.0
---

# Image SEO

Images earn traffic in two ways. They rank in image search, and they decide how fast the page loads and how it looks in results. Both come from the same handful of settings, and most sites get them wrong on every upload because nobody owns them.

**Source.** Built from the working method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)) on client sites.

## Before you start (restate in four lines)
1. The page, template or site in scope.
2. What the images are for. Products, how to steps, charts, photos of work, decoration.
3. Whether image search matters for this business. It does for shops, recipes, travel, design, property and anything people choose by eye. For a software blog the goal is speed and clean results, not image traffic.
4. What you can see. The rendered HTML, a crawl export of images, or only the page in a browser.

## The method
1. **List the images.** Run `scripts/check_images.py` on a saved copy of the page, or use the image tab of a crawl export. One row per image.
2. **Sort each image into a role.** Content (shows the thing the page is about), functional (a link or a button), or decoration. The role decides the alt text.
3. **Write the alt text** with the rules below.
4. **Fix the file.** Name, format, dimensions and weight, with the table below.
5. **Fix the loading.** The largest image on the first screen loads at once with high priority. Everything below the first screen is lazy loaded. Every image has a width and a height so the page does not jump.
6. **Check search engines can reach it.** The image is an `<img>` element in the HTML and not a CSS background, the file is not blocked in robots.txt, the URL does not change on every deploy, and the page that holds it is indexable.
7. **Give it context.** The image sits next to the text it illustrates, with a caption where one helps. The page title and the nearest heading describe the same thing as the image.
8. **Tell search engines about it** where it pays. The main image in the page's structured data (`schema-markup`), an image sitemap for large catalogues, and `max-image-preview:large` in the robots meta tag so results may show a large preview.
9. **Hand over the image sheet** and the template changes, which fix every future upload at once.

## Alt text rules
| Role | Alt text |
|---|---|
| Content image | What the image shows, as you would say it to someone on the phone. Name the product, the place or the action |
| Chart or diagram | The finding the chart shows, not "bar chart". Put the numbers in the text nearby |
| Functional image (logo link, icon button) | Where it goes or what it does, such as "Home" or "Search" |
| Decoration | Empty, written as `alt=""`, so screen readers skip it |
| Image of text | The text itself. Better still, use real text |

- Under about 125 characters. One sentence.
- No "image of" or "picture of". The tag already says it is an image.
- Use the search phrase only when it is a true description of the image. One phrase, once.
- Two different images never share the same alt text. Product angles differ ("side view", "sole", "on foot").
- Alt text is for people who cannot see the image first. Text that fails them also fails search.

## File rules
| Setting | Rule |
|---|---|
| File name | Plain words with hyphens that describe the image, such as `trail-runner-2-sole.avif`. Never the camera's name. Rename before upload, because a later rename changes the URL |
| Format | AVIF or WebP for photos with a JPEG fallback, SVG for logos and icons, PNG only when you need sharp edges or see through areas |
| Dimensions | No wider than the largest size it is shown at, times two for sharp screens. Serve smaller versions to small screens with `srcset` and `sizes` |
| Weight | As light as it can be before you can see the loss. Most photos on a page should be well under 200 KB. Treat that as a starting value |
| Largest first screen image | Not lazy loaded. Add `fetchpriority="high"` |
| Images below the first screen | `loading="lazy"` |
| Width and height | Always set, on every image |
| Stability | One URL per image for good. Image search drops images whose URLs keep changing |

## Rules that matter
- Fix the template, not the page. One change to the image component fixes ten thousand product photos.
- Original images beat stock. A stock photo that appears on a thousand sites will not rank for you and adds nothing a reader can use.
- Never stuff keywords into alt text. It reads as spam to people and to search engines.
- Do not write alt text for an image you have not seen. Mark it "needs a look" and leave it empty.
- Page speed detail (the full Core Web Vitals work) belongs with a performance specialist. This skill covers the image part.
- Check that you have the right to use each image. Licence metadata can be shown in image results, which helps only when it is correct.

## Output format
1. Summary in three sentences. How many images, the share with a problem, the one template change that fixes most of them.
2. Image sheet, one row per image. Current file, role, new file name, alt text, format, shown size, loading rule, problems.
3. Template changes, in order of images fixed.
4. What was not checked.
5. The "Limits" line.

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

## Related skills
`on-page-seo` (the rest of the page), `ecommerce-seo` (product pages and feeds), `schema-markup` (the image property), `technical-seo` (blocked files and sitemaps).

## Limits
Say whether you saw the images themselves or only their tags, whether the page was rendered, and that file weight and the largest image on screen were or were not measured.
