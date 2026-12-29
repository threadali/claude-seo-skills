---
name: local-seo
description: Get a local business into the map pack and local results with a Google Business Profile, consistent name, address and phone, location and service pages, reviews, citations and local links. Use when asked about local SEO, Google Business Profile or Google Maps rankings, the local pack, "near me" searches, a service area business, multi location SEO, NAP consistency, citations and directories, getting more reviews, replying to reviews, or local landing pages for a dentist, plumber, lawyer, restaurant, clinic or other local business.
metadata:
  version: 2.0.0
---

# Local SEO

Three things decide the map pack. Relevance (the profile and site match the search), distance (from the searcher to the business) and prominence (reviews, links, mentions, activity). You cannot move distance, so you win on relevance and prominence.

**Source.** Built from the field method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)), refined on real client work.

## Ground rules
- **The real name only.** No services or towns added to the business name. It breaks the profile guidelines and risks suspension.
- **Never** buy reviews, write them, offer a reward for them, or ask only happy customers. The last one is called gating and is against the rules too. So is giving staff a number of reviews to collect.
- **Never invent** an address, a virtual office, a phone line, staff, awards or "years in business".
- **Ask first before** changing the name, address, primary category or phone on a live profile, before merging or closing a profile, and before removing a location page. The first four can trigger a new verification.
- **Drafts only.** Posts, replies and listings go to the owner to approve. The owner signs in. Never handle passwords.
- **Say the truth about distance.** One address will not rank across a whole metro area.

## Where the facts come from
The owner and official papers for name, address, phone and hours. The live profile and live map results for what searchers see. The site. Then directories. When two places show different details, ask the owner which is right. Never pick the one that appears most often.

## Start with the case
| Case | What changes |
|---|---|
| Shop, clinic, restaurant (customers visit) | Address shown. Photos, hours and directions carry weight |
| Service area business (goes to customers) | Hide the address, list only areas truly served, twenty at most and normally within about two hours' drive. No location pages for places with no staff |
| Both | Show the address and set the service area |
| Several branches | One profile, one page and its own reviews for each |
| Practitioners in one office (dentists, lawyers) | The practice has a profile. A public facing practitioner who can be reached there may have their own, under their own name only. Support staff may not |
| Online only | Not eligible for a profile. Use the other skills |
| New business | Verification and first reviews before anything else |
| Suspended profile | Stop. Fix what breaks the rules, gather papers, then appeal once |

## Before you start (restate in five lines)
1. Business name, type and the services that matter most.
2. Which case above.
3. Number of locations.
4. The towns or areas it really serves.
5. Data you have. Profile performance, a grid rank check, review count and dates, the top three in the pack.

## Questions worth asking
1. What is the exact name on the sign and on invoices? Default. The one on the site footer, marked "to confirm".
2. Which three services bring the best work? Default. The first three in the menu.
3. Who can ask for reviews, and at what moment? Default. The person who finishes the job, the same day.

## Data and what it adds
| Source | What it adds | If missing, write |
|---|---|---|
| Profile access (as manager) | Categories, services, performance, edits | skipped: public view only |
| Grid rank check | Where you fade with distance | skipped: five searches checked by hand from the town centre |
| Listing export or search by phone number | Old and duplicate listings | skipped: main directories checked by hand |
| Search Console filtered to town and service words | What the site already earns | skipped |
| Call tracking or a diary of calls | Real leads | skipped: profile calls only |

## Checks along the way
`references/checks.md` holds 75 lines in eleven groups, each with the fault and the fix, and a table of what weighs most for this kind of business. It also shows how to check rankings by hand from fixed points, how to find old listings, which five questions fill a place page, and how to compare with the top three.

## The method

### Step 1. Baseline
Write down pack positions for five to ten service searches across a grid or from three named points, profile calls, direction requests and site clicks for three months, review count, average and dates of the last ten, and the same public facts for the top three rivals.

### Step 2. Fix one exact name, address and phone
Choose one string and use it everywhere, down to "St" or "Street". Then compare.

```
python scripts/check_nap.py listings.csv --name "Example Dental Care" --address "14 Market Street, Springfield, IL 62701" --phone "(217) 555-0142"
```

| Finding | Do this |
|---|---|
| Different phone | Fix first. It loses calls today |
| Old address | Fix, starting with maps and the largest directories |
| Different name | Fix |
| Only the format differs | Leave unless you are editing anyway |
| Two listings on one site | Ask to merge or remove the weaker one |

Google asks for a number that connects to this location, local where possible, and lets you add more numbers. If you use a tracking number, keep the real one on the profile as well, and make sure the business owns both.

### Step 3. Complete the profile
Work through every field in `references/profile.md`. The ones that matter most, in order.
1. **Primary category.** The most specific one that is true of the main work. Look at the primary category of the top three for your main search.
2. **Secondary categories.** Every one that is true, none that is hoped for.
3. **Services** with short plain descriptions, and products where they fit.
4. **Hours,** with holidays set ahead. Open 24 hours only if someone answers at 3 am.
5. **Link** to the right page. The branch page for a branch, not the home page of a chain.
6. **Photos.** Outside from the street, inside, team at work, finished jobs. Real ones, added monthly.
7. **Attributes,** booking link and description.

### Step 4. Read the map results
For the main search open the top three profiles and compare.

| Compare | If they are ahead |
|---|---|
| Category | Copy only if it is true for you |
| Name with keywords | Report through "suggest an edit" if false. Do not copy it |
| Reviews, count and dates | Ask every customer from now on. Count your asks, never set staff a number of reviews |
| Words in reviews | Note the services and places customers mention |
| Photos | Replace stock pictures |
| Page the profile links to | Improve yours |
| Distance from the search point | Nothing. Aim nearer home |

### Step 5. Build the site pages
| Business | Pages |
|---|---|
| One location | Home names the town and main service. One page per main service. Contact page with map |
| Several locations | One page per branch. Service pages once, plus service by branch only where the service really differs |
| Service area | One page per main service. Area pages only for places with real jobs to show |

Every location page needs the exact name, address and phone in text, hours, a map, how to get there and park, who works there, services at that branch, its own photos and true reviews, a clear call to action, and matching LocalBusiness data from `schema-markup`.

**The area page test.** Cover the place name. If the page could be about any town, do not publish it. Real content is jobs done there with photos, local rules, local problems (hard water, old buildings), travel time and named staff.

### Step 6. Clean the listings
Order. The map services people use (Google, Apple, Bing), the big general directories of the country, then trade bodies, then town and industry sites that real customers read. Fix wrong details before adding new listings. A few dozen good ones are usually plenty for a small business. Hundreds of unread directories add nothing.

### Step 7. Set up reviews that keep coming
1. Pick the moment. The job is done and the customer is pleased with it.
2. One person mentions it to everyone, without pressure, then sends the direct review link the same day.
3. One reminder after about three days. Then stop.
4. Never say what to write or how many stars. Google also bars asking for specific content, a staff member's name included, and pressing people to review while they are on the premises.
5. Reply to every review, ideally within two days, in the owner's voice.

| Review | Reply |
|---|---|
| Good | Thank by name, mention the job in a natural way, short |
| Bad and true | Say sorry, say what happens next, move it to the phone. Never argue |
| Bad and unknown | Say you cannot find the visit and ask them to call. Then report if it breaks the rules |
| Health or legal | Never confirm they were a patient or client |

Pace matters more than a burst. A steady few a week looks like a real business because it is one.

### Step 8. Earn local links and mentions
Suppliers, trade bodies, sponsored teams, schools, charities, local press, neighbours in related trades. Start with what the business already does and has no link for. Local relevance beats volume. Send larger plans to `link-building`.

### Step 9. Keep it alive and track it
Each month. Posts when there is a real offer, event or news, new photos, services checked, holiday hours set, and the baseline measured again from the same points.

## Judge the local presence
Say how each part stands against the top three in the pack, with the evidence.

| Part | Strong when |
|---|---|
| Profile rules, name, category, verified | All correct |
| Profile complete | Every field that applies is filled |
| Reviews and replies | Level or ahead in count and pace, recent, all answered |
| Same details everywhere | No wrong phone or address |
| Location and service pages | Unique and useful |
| Local links and mentions | Real ones from places customers know |
| Structured data and tracking | Valid, calls counted |

Then name the one gap that costs the most calls. A false name or address comes before everything else, because the profile may be suspended.

## Judgement calls
| Situation | Do this |
|---|---|
| The owner wants pages for twenty towns | Ask for a real job in each. Publish those with one, list the rest on the service page |
| A rival has a false name and ranks | Suggest the edit with a photo of the sign. Do not follow. Tell the owner why |
| The profile sits at the owner's home | Hide the address and set the area, even if it costs positions near home |
| Two practitioners, one address, one category | The practice leads. The others use their own closest true category |
| The firm moved | Change the profile first, then maps, then the rest. Keep the old place page for a while with the new address on it |
| A bad review is false | Reply calmly once, report it with proof, and go on asking everyone |
| The agency before used a tracking number everywhere | Find out who owns the number before you change anything. Losing it loses calls |
| The owner wants to rank in the next city | Honest pages, links there and adverts, or a real staffed place. No rented desk |

## Places a quick pass misses
- Duplicate profiles from a former owner, address or practitioner.
- Edits made by the public or by Google and accepted without anyone noticing. Check the profile monthly.
- The old phone number in the site's header image, PDF price list or structured data.
- Holiday hours, and hours that differ between the profile, the door and the site.
- Photos added by customers, which often show first.
- The booking or menu link, which can point to a third party.
- Reviews on other sites that rank for the business name.
- The service area drawn far wider than the vans go.

## Output
Save as `seo/local-<business>-<date>.md`. Findings are short bullets. The tables are the action list, the listing check and the plan.
1. Summary with the case, the gap that costs most, what is realistic at this address, and the first jobs.
2. The exact name, address and phone string.
3. Findings by area, each with evidence and fix.
4. Action list.

| Area | Issue | Evidence | Fix | Priority | Effort | Expected effect | Owner |
|---|---|---|---|---|---|---|---|

5. A 30, 60 and 90 day plan.
6. Drafts. Review request, replies to open reviews, posts where there is news, all marked "for approval".
7. What to track monthly, what was not checked, limits.

## Done means
- The name matches the sign, and the owner confirmed the string.
- The primary category is true and compared with the top three.
- No listing on the main sites shows a wrong phone or address.
- Every page for a place passes the area page test.
- A named person asks for reviews and a named person replies.
- The baseline has fixed points and a date to repeat.
- Groups in `references/checks.md` that fit the business and were not checked are named.
- The owner heard what the address can and cannot win.

## Script
`scripts/check_nap.py` needs Python 3 and nothing else. It compares a list of listings with the right string, separates real differences from format differences, and finds two listings on one site. Try it on `examples/listings.csv`.

## Example
A dental practice with one location that wants more calls from map results. Illustrative data.

| Area | Issue | Evidence | Fix | Priority |
|---|---|---|---|---|
| Business profile | Primary category is "Dentist" while the practice earns most from implants and the three practices above it use "Dental implants provider" as a secondary category | Profile categories compared on the live listings | Keep "Dentist" as primary. Add the true secondary categories | High |
| Name, address, phone | Three versions of the name in use, and an old phone number on two directories | Site footer, profile and six directory listings compared | Use one string everywhere. Correct the two listings | High |
| Reviews | 38 reviews, the last one five months ago. The nearest rivals have 120 to 300 and get new ones weekly | Review dates on the live listings | Ask every patient at checkout with a short link. Reply to every review inside two days | High |
| Service pages | One "Services" page lists twelve treatments in a line each | Site crawl | One page per treatment people search for, starting with implants, whitening and emergency | Medium |
| Local links | No links from local sites | Backlink export | Sponsor the school sports day already supported, and ask for a link from its page | Low |

The exact string to use everywhere.

```
Example Dental Care
14 Market Street, Springfield, IL 62701
(217) 555-0142
```

| Days | Work |
|---|---|
| 1 to 30 | Categories, one name and number everywhere, review request at checkout, replies to all old reviews |
| 31 to 60 | Implants, whitening and emergency pages with LocalBusiness and FAQ content that matches the page |
| 61 to 90 | Remaining treatment pages, the school link, monthly photos |

Track monthly. Calls and direction requests from the profile, review count and average, position in the map results for five searches checked from the town centre.

## Illustration
A made up chain, Copper Kettle Coffee, has six branches in one city. Every branch is a place of its own on the map, with its own hours, photos and reviews, because someone searching for coffee wants the one nearby. And the name on the map is simply Copper Kettle Coffee in all six, not "Copper Kettle Best Latte Open Late". A corner café beside it needs no extra words either. Its advantage is what a chain cannot say, such as who bakes, where the beans come from and which school fair it supports.

## Practical notes
- Rankings can change from street to street. A single check from your own desk proves nothing.
- Be ready to verify by video. Have the sign, the inside, the tools or van and a paper with the address ready to film in one go.
- Space out important edits. Several in one day may bring a review of the profile.
- Older guides name profile features that may be gone or limited. Chat, for one, is offered in some regions only. Look in the live profile before you plan around one.
- Google checks reviews first, so a new one may take a few days to show, and one that breaks the rules never will. Do not ask the customer to post it again.
- Add campaign tags to the profile's site link, or its visits are mixed with other organic traffic. Point it at a page whose canonical is clean.

## Hand over to
`schema-markup` for LocalBusiness data. `on-page-seo` for the main service page. `link-building` for local links. `content-brief` for service and area pages. `seo-reporting` for monthly numbers. `international-seo` if branches are in several countries.

## Limits
Say from where and when rankings were checked, whether you had profile access or only the public view, and which listings were not looked at.
