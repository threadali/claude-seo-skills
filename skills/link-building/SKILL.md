---
name: link-building
description: Plan link building that earns editorial links and vet every link prospect before outreach, with an anchor text plan, linkable asset ideas, outreach drafts and a link tracker. Use when asked how to get or build backlinks, to plan a link building campaign, whether to buy backlinks, how to reply when someone offers a paid link, a sponsored post or a guest post for a fee, whether a site is worth a link, to review a backlink profile or anchor text, spot link farms or private blog networks, decide on a disavow, write outreach emails for links, or plan digital PR for links.
metadata:
  version: 2.0.0
---

# Link building

Earn links, do not rent them. One link from a real, read, on topic site beats many links from high score sites nobody visits. Every prospect is checked before anyone writes to it.

**Source.** Built from the field method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)), refined on real client work.

## Ground rules
- **Drafts only.** The person sends every message, from their own name and address. No fake personas, no fake "I was reading your blog".
- **Never invent** data, quotes, clients, awards or a personal story to win a link.
- **Paid means marked.** A link paid for with money, goods or favours carries `rel="sponsored"` (the one Google prefers) or `nofollow`. A paid followed link breaks search engine policy for both sites. Say it once, plainly, and let the client decide.
- **Automatic fails are final.** A site that fails one is out, whatever else is good about it.
- **Ask first before** any spend, any disavow file, any removal request sent in the client's name, and any campaign over about 50 messages.
- **Respect a no.** One follow up, two at most, then stop. Follow the law on unsolicited email in the recipient's country.

## Where the facts come from
The live page and the live search results for whether a site is real. A named link tool for numbers. The Internet Archive for history. Search Console's links report for your own profile. Tool scores are estimates and not ranking factors. When a high score and a dead looking site disagree, believe the site.

## Start with the case
| Case | Go to |
|---|---|
| "A site offered us a link" | Step 5, then the reply |
| "We need more links" | The full method |
| "Is our profile safe" | Step 2 and the disavow table |
| "Someone sold us links before" | Step 2, then stop buying, then the disavow table |
| New site | Links you are owed, profiles, partners. Outreach later |
| Local business | Local clubs, suppliers, press. See `local-seo` |
| Shop | Makers' "where to buy" pages, product reviews, buying guides |
| Software | Integration partners, templates, tools, original data |

## Questions worth asking
1. Which pages need links? Default. Pages that match the winners and still sit below them.
2. What do you have that others would cite (data, tool, expert, story)? Default. Propose the assets you can see proof for.
3. Is paid placement allowed? Default. No.

## Data and what it adds
| Source | What it adds | If missing, write |
|---|---|---|
| Backlink export, you and three rivals | The gap, anchors, lost links | skipped: no link tool, gap not counted |
| Search Console links report | Your links as Google shows them | skipped |
| List of partners, suppliers, members, events | Links you are nearly owed | Ask the owner |
| Mentions of the brand without a link | Easy requests | skipped: searched by hand, first three pages |

## Checks along the way
`references/checks.md` holds 75 lines in eleven groups, each with the fault and the fix, and a table of which groups fit which job. It also shows how to find mentions without a link, how to test an asset idea before building it, how to make a small data study that holds up, how to answer a journalist, and how to clean up bought links.

## The method

### Step 1. Set targets and the gap
For each target page note its referring domains and those of the top three pages for the same search. Compare page with page, not site with site. If your page already has as many, links are not the problem, so go to `on-page-seo`. The goal is a range for a quarter, such as 8 to 15 new domains, and not a monthly quota that forces bad ones.

### Step 2. Read your own profile
```
python scripts/anchor_mix.py backlinks.csv --brand "Acme" --domain acme.example --keywords "main phrase,second phrase"
```

| Anchor type | Starting range for the whole profile |
|---|---|
| Brand name or domain | 30 to 50 percent |
| Plain URL | 10 to 20 percent |
| Generic (this guide, here) | 10 to 20 percent |
| Partial match (keyword inside a phrase) | 10 to 15 percent |
| Exact match keyword | 5 percent or less |

These are working ranges from practice, not limits any search engine has published. Look at rivals in your field too. Act when one sales phrase comes from more than about 20 percent of domains. Then ask new sites for the brand or a natural phrase.

Also list lost links, links to pages that return 404, and links to redirected pages. Winning these back is the cheapest work here.

### Step 3. Collect links you are nearly owed
In this order, because each is easier than the next.
1. Pages with links that return 404. Restore or redirect.
2. Mentions with no link. Ask politely for one.
3. Partners, suppliers, customers, trade bodies, event pages, former employers of the founder.
4. Profiles that real people use in your trade.
5. Your photos or charts used elsewhere without credit.

### Step 4. Make something worth linking to
| Asset | Works when | Fails when |
|---|---|---|
| Original data | You hold it or can count it, and it answers a question people argue about | It only flatters you |
| Free tool or calculator | People do the sum by hand today | A better one ranks already |
| Reference page kept up to date | Facts change and are hard to find in one place | Nobody updates it |
| Clear explanation with a drawing | Others explain it badly | It is one more guide |
| Expert comment | You have a named person who answers fast | It is a sales line |
| Local or human story | It really happened | It is staged |

Test before you build. Name ten sites that would link, and the sentence in which they would do it. If you cannot, choose another asset.

### Step 5. Find and check prospects
Find three to five times the goal, because checking removes many. Sources. Sites linking to two or more rivals, pages that rank for "statistics" or "resources" searches on the subject, authors who wrote about it in the last year, and pages that cite something out of date.

Check each with `references/vetting.md`. Automatic fails first, then a judgement in words. Accept, accept if one named thing is fixed, or refuse.

| What you are offered | Answer |
|---|---|
| Editorial link, no conditions | Say thank you |
| Guest article on a site you would read | Yes, if your name and quality are on it. Brand or plain anchor |
| Fee for a followed link | No, or marked as sponsored |
| "Swap links" | Only when both links help readers. Never as a scheme |
| Package of links with a price list | No |
| Exact match anchor | Ask for the brand or a partial phrase |
| Private network, "guaranteed DA" | No |

### Step 6. Choose the approach and the person
Match the asset to the person who needs it. A journalist needs a new fact today. A blogger needs something that improves an existing article. A librarian or teacher needs a stable page for a list. Find the name of the author or editor. Never write to a general inbox first.

### Step 7. Write one to one
Four parts, short enough to read on a phone without scrolling much. Why this person (one true detail about the exact page). What you have, in one line, with the link. Why their readers would care. A small ask. A plain subject line that says what is inside. Templates to adapt for seven situations are in `references/outreach.md`. Mark every one "draft, not sent".

### Step 8. Check the live link
In the text of the page, the agreed address, natural anchor, right attribute, page indexable, and not one of forty links on it. Look again after three months. Thank the person.

### Step 9. Track and review
Each quarter compare new domains, lost domains, positions of target pages and visits from the links themselves. Links that send readers are worth more of the same.

## Disavow or leave
| Situation | Do |
|---|---|
| Odd links you did not make | Leave. Note the date and the count, and look again next quarter |
| A tool calls links "toxic" | Read ten. Normally leave |
| Manual action for unnatural links | Remove what you can, record it, disavow the rest, ask for a review |
| You bought links for years, no action yet | Stop. Remove what you can. Consider a disavow of the clear ones |
| A sudden flood of spam | Note the date and watch. Normally leave |

A wrong disavow file can hurt, so it needs a clear yes from the owner and a saved copy.

## Judgement calls
| Situation | Do this |
|---|---|
| A good site asks for a small editing fee | It is payment. Marked as sponsored, or no |
| The client insists on buying | The warning once, in writing. Then help them choose well, marked, and keep it apart from earned links |
| A respected site offers only nofollow | Take it if their readers are your buyers |
| A rival has far more links | Compare the pages that rank, not the totals. Start where the gap is small |
| A tool score is low and the site is clearly alive | Accept it, and write down why |
| Nobody answers | Change the asset or the people, not the number of reminders |
| An agency reports 40 links | Open ten at random and go through groups F and J |
| The best contact is a friend of the owner | Fine, if the link helps the reader and is told as it is |

## Places a quick pass misses
- The site is real and only its guest post folder is for sale. Look at the last ten guest posts.
- "Write for us" pages with a hidden price in the reply.
- A link that is followed today and turned to nofollow next month.
- Links to a PDF or an old domain you still own.
- One owner behind many sites. Same layout, same address, same authors.
- Good links to the wrong page. Send some strength on with `internal-linking`.
- Sites whose traffic comes from one odd page or from another country.

## Output
Save tables as `seo/links-<date>.csv` and drafts as `seo/outreach-<date>.md`. The summary is short bullets.
1. Summary. The goal, the gap, the first ten actions, what is refused and why.
2. Targets and gap. Page, search, domains now, top three, goal, why links and not content.
3. Anchor mix and the anchor plan for each target.
4. Asset ideas with ten named prospects each, effort and expected effect in words.
5. Prospects. Site, verdict, reasons, approach, person's role, status.
6. Drafts.
7. Tracker. Target, source, anchor, placement, attribute, live date, checked, visits.
8. Not checked, then limits.

## Done means
- Every prospect on the list passed the checks, with the evidence written down.
- No single sales phrase is planned for more than one or two links.
- Every draft has a true, specific first line and was not sent.
- Any paid placement is marked and approved.
- Groups in `references/checks.md` that fit the job and were not checked are named.
- The person knows to expect results over a quarter or more.

## Rules that matter
- Never accept a site on a tool's score alone.
- Value by placement. In the body text, then an author line, then a curated list. Give sidebar, footer and sitewide links little value in your count, and comment links none.
- Some nofollow links are natural. Do not chase a perfect profile.
- A burst of links is fine when there is news behind it, and odd when there is none.

## Script
`scripts/anchor_mix.py` needs Python 3 and nothing else. It counts each domain once for each anchor, sorts anchors into types, lists the most used ones and flags sitewide links. Try it on `examples/backlinks.csv`.

## Example
One prospect checked, then the reply. A site offers a guest post for 150 dollars with a followed link. Illustrative data.

| Check | Found | Result |
|---|---|---|
| Domain score against age | Score of 62 on a domain five months old | Automatic fail. Not believable |
| Score against traffic | 300 visits a month with a score above 50 | Flag |
| Who they link to | Recent posts link to casino, crypto and CBD sites | Automatic fail. Link farm pattern |
| Content | No named authors, four or more unrelated links in each post | Guest post farm |
| Placement offered | In the body, followed, exact match anchor "best accounting software" | Paid followed link with an exact match anchor |

Verdict. Refuse. Two automatic fails, so the rest is not weighed.

The warning, said once. A paid link that passes ranking credit breaks search engine policy for both sites. If you still want a paid placement on any site, it must carry `rel="sponsored"`, and then it is advertising, not link building. The decision is yours.

What to do with the 150 dollars instead. Put it toward one asset worth linking to. For accounting software, a table of filing deadlines by state that is kept up to date earns links from the small business sites this prospect only pretends to be.

Draft reply, not sent.

```
Thanks for the offer. We do not pay for followed links, so we will pass.
If you ever cover filing deadlines, we keep a state by state table you are welcome to cite.
```

## Illustration
A made up tyre shop, Fellbridge Tyres, shows what a linkable asset can be. It keeps a list of mountain roads in its county, with gradient, surface and the days each was closed for snow, updated every winter. Cycling clubs, holiday lets and the local paper link to the list and not to the tyres. The lesson is the match. People who drive those roads need good tyres. Any small firm can use the same test. What would our customers use every month, even if they never bought from us, that also leads towards what we sell?

## Practical notes
- Expect few replies, even to good pitches. Judge a campaign by links from sites you respect, not by messages sent.
- The strongest first line names a fault or gap in their page that you can prove, kindly put.
- Send data stories early in the week and ahead of the date that makes them timely.
- Editors remember a sender who wastes their time. Ten careful messages beat two hundred.
- Old links to a renamed page often sit in newsletters and PDFs nobody will edit, so keep redirects for good.

## Hand over to
`competitor-analysis` supplies the link gap. `content-brief` for the asset. `technical-seo` for dead pages with links. `internal-linking` to pass strength on. `local-seo` for local groups. `seo-reporting` with the tracker.

## Limits
Say which link tool was used or that none was, which checks could not be run, and that scores are estimates.
