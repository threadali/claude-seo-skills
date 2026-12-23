---
name: eeat-audit
description: Audit a site or a page for experience, expertise, authority and trust (E-E-A-T) and return a scorecard of signals that are present, weak or missing, each with evidence and the fix. Covers author bylines and author pages, first hand proof, sources and fact checking, dates, the about and contact pages, editorial and review policies, reviews and outside mentions, and the stricter bar for health, money, legal and safety topics (YMYL). Use when asked for an E-E-A-T audit or checklist, how to show expertise or build trust, whether content is helpful or trustworthy, how to set up author pages, a content quality review after a core update, or why a health, finance or legal site does not rank.
metadata:
  version: 1.0.0
---

# E-E-A-T audit

Experience, expertise, authority and trust are not a score a search engine prints. They are what a careful person looks for before believing a page, and search systems are built to reward pages those people would believe. So the audit asks one question of every page. Would a doubtful reader find, on the page and around the web, enough reason to trust this?

**Source.** Built from the working method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)) on client sites.

## Before you start (restate in four lines)
1. The site, and the pages in scope (the whole site, one section, or one page).
2. The subject and how much harm bad advice could do. Health, money, legal, safety and major life decisions get the strict bar. Say which bar you are using and why.
3. Who really writes and checks the content. Named people, their real credentials, and what they are allowed to claim.
4. What you can see. Live pages, the about and author pages, reviews on outside sites, a backlink or mentions export.

## The method
1. **Pick the sample.** The five to ten pages that matter most (money pages and top articles) plus the home, about, contact and policy pages. A whole site verdict from one page is a guess.
2. **Check the page signals** on each sampled page with the scorecard in `references/scorecard.md`. Mark each signal present, weak or missing, and paste the evidence.
3. **Check the site signals** once. Who is behind the site, how to reach them, what the policies are.
4. **Check the outside signals.** What others say. Reviews on independent sites, mentions and links from known sources in the field, the people's profiles elsewhere. Search the brand name and each author's name and read the first two pages.
5. **Look for trust breakers.** One of these outweighs many good signals. The list is below.
6. **Compare with the top three results** for the main search of each sampled page. Note what they show that this site does not. This turns general advice into a gap list.
7. **Grade and order.** Trust first, because nothing else counts without it. Then experience, then expertise, then authority, which is the slowest to change.
8. **Write the fixes** as things to add or change, each with an owner. Never as claims to invent.

## The four parts
| Part | The reader's question | Strongest proof |
|---|---|---|
| Experience | Has this person actually done or used it? | Original photos and video, own test results, dated first hand detail, real customer cases |
| Expertise | Do they know the subject? | Named author with relevant training or track record, accurate depth, correct terms, cited sources |
| Authority | Do others in the field treat them as a source? | Mentions and links from known sites in the field, citations, awards, speaking, independent reviews |
| Trust | Is the site honest, safe and accountable? | Clear ownership, real contact details, accurate claims, dated and corrected content, secure checkout, fair policies |

## Trust breakers
- No way to tell who owns the site or how to reach them.
- Advice on health, money or law with no named, qualified author or reviewer.
- Claims that are wrong, out of date or contradicted by the site's own other pages.
- Invented authors, stock photo staff, credentials that cannot be found anywhere else.
- Fake or gated reviews, or only five star reviews on the site and poor ones everywhere else.
- Ads, pop ups or affiliate links that crowd out the content, or affiliate links with no disclosure.
- Dates changed to look fresh with no change to the content.
- Pages written to rank that tell the reader nothing they could use.

## Rules that matter
- Show what is true. Never invent an author, a credential, a review or a test. If the business has no expert, the fix is to get a real one to write or review, not to write a better bio.
- An author box is not expertise. The content has to show it in what it knows.
- The strict bar applies to the topic, not the site. A recipe blog that gives dosing advice for a supplement is held to the health bar on that page.
- Structured data for people and the organisation must match what the page shows. See `schema-markup`.
- These signals help a page deserve to rank. They do not replace matching the search, which `on-page-seo` checks.
- Say plainly that this is not a ranking score. It is a list of reasons a reader, and so a search system, would or would not trust the page.

## Output format
1. Verdict in three sentences. The bar used, the weakest of the four parts, the one fix that matters most.
2. Scorecard. Signal, part, present or weak or missing, evidence (URL and what was seen), fix, owner, effort.
3. Trust breakers found, each with the page.
4. Gap against the top three results.
5. Plan in order. This week, this month, this quarter.
6. The "Limits" line.

## Example
A personal finance blog, one article sampled, strict bar because the subject is money. Illustrative data.

| Signal | Part | State | Evidence | Fix |
|---|---|---|---|---|
| Named author | Expertise | Weak | Byline reads "Team Finance". No person | Name the writer. Link the byline to an author page |
| Reviewed by a qualified person | Expertise | Missing | No reviewer on any of the eight sampled articles | Have a qualified adviser review money advice. Show "Reviewed by", the name, the qualification and the date |
| First hand detail | Experience | Missing | The article on index funds has no account screenshots, no numbers of its own, no worked case | Add one worked example with real figures and the date |
| Sources | Expertise | Weak | Three statistics with no source. One links to a page that returns 404 | Link each number to its first source. Fix the dead link |
| Last updated | Trust | Weak | Shows "Updated 2026". The tax limits quoted are from two years earlier | Correct the limits. Show the full date and a line on what changed |
| Who owns the site | Trust | Missing | The about page has no company name, no address and no people | Add the legal name, the address, the team with photos and a contact route |
| Affiliate disclosure | Trust | Missing | Six links to brokers earn commission with no notice | Add a disclosure above the first link and on a policy page |
| Outside mentions | Authority | Weak | A search for the brand returns its own profiles only | Not a page fix. Plan original data that others in the field would cite. See `link-building` |

Verdict. Strict bar, and trust is the weakest part. The reader cannot tell who is behind the advice, the numbers are out of date and the commission is hidden. Fix ownership, disclosure and the wrong tax limits this week, before any work on authority.

## Related skills
`content-qa` (a draft before it goes live), `on-page-seo` (one page against its search), `site-audit` (the whole site), `schema-markup` (Person and Organization markup), `link-building` (earning mentions).

## Limits
Say how many pages were sampled, which outside sources you could read, that credentials were or were not verified, and that this is a judgement and not a score from a search engine.
