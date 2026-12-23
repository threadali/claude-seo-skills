# Page One · Claude SEO Skills and Agents

Claude SEO skills for Claude Code that take a site from first audit to page one. You get 21 skills and 8 agents for technical SEO audits, keyword research, topical maps, content briefs, article writing, schema markup, local SEO, link building and reporting. Install once and ask in plain words.

[![License MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Claude Code plugin](https://img.shields.io/badge/Claude%20Code-plugin-orange.svg)](#install-in-60-seconds)
[![Skills 21](https://img.shields.io/badge/skills-21-brightgreen.svg)](#the-21-seo-skills)
[![Agents 8](https://img.shields.io/badge/agents-8-brightgreen.svg)](#the-seo-agent-team)

**Who it is for.** Site owners, in house marketers, freelancers and SEO agencies who want Claude to do SEO work the way a careful agency does it.

**What you get.**

- A full SEO site audit with every fix ranked by impact and effort
- A keyword map and a topical map that give every search exactly one page
- Content briefs, SEO articles and a pass or fail check before anything goes live
- Technical SEO fixes for crawling, indexing, redirects, hreflang and site migrations
- Playbooks for local SEO, ecommerce SEO, programmatic SEO and link building
- A monthly SEO report that explains every rise and drop
- No paid SEO tools needed to start, and nothing published without your yes

## Install in 60 seconds

In Claude Code run

```
/plugin marketplace add threadali/page-one-seo-claude-skills
/plugin install page-one-seo@page-one-seo
```

Then just ask. "Audit example.com", "Build a topical map for home solar in Texas" or "Write a brief for how long do solar panels last". Claude picks the right SEO skill by itself.

Prefer plain files? Copy the skills and agents into your Claude folder instead.

```
git clone https://github.com/threadali/page-one-seo-claude-skills
mkdir -p ~/.claude/skills ~/.claude/agents
cp -r page-one-seo-claude-skills/skills/* ~/.claude/skills/
cp page-one-seo-claude-skills/agents/*.md ~/.claude/agents/
```

## The 21 SEO skills

The skills follow one method from research to reporting, so the output of one is the input of the next.

```mermaid
flowchart LR
  A[Audit] --> B[Plan]
  B --> C[Write]
  C --> D[Measure]
  D --> C
```

### SEO audit and technical SEO skills

| Skill | Ask it to |
|---|---|
| `site-audit` | Audit a whole site and rank every fix by impact and effort |
| `technical-seo` | Fix crawling, indexing, canonicals, sitemaps, redirects and rendering |
| `on-page-seo` | Optimise one live page for its search with a change sheet for title, meta, headings and gaps |
| `schema-markup` | Write and check JSON-LD structured data that matches the page |
| `site-migration` | Move domain, platform or URLs with a redirect map and a launch day list |
| `international-seo` | Set up hreflang and the right structure for several countries or languages |

### Keyword research and content strategy skills

| Skill | Ask it to |
|---|---|
| `keyword-research` | Map searches by intent so every group gets exactly one page |
| `competitor-analysis` | Find who really ranks for your searches and the keyword, content and link gaps |
| `topical-map` | Plan pillar and supporting pages with parents, links and a publish order |
| `topic-research` | Find and score topics worth writing about now, with a reason for each |
| `topic-sources` | Read free sources for ideas without paid APIs or breaking site rules |
| `programmatic-seo` | Plan pages at scale from a dataset with a quality bar and batch release |

### SEO content writing skills

| Skill | Ask it to |
|---|---|
| `content-brief` | Write a brief a writer can follow without guessing |
| `seo-article-writing` | Turn a brief into an article that answers first and reads like a person |
| `content-qa` | Check a draft against its brief, pass or fail, before it goes live |
| `internal-linking` | Plan links and anchors so authority reaches the pages that matter |

### Local SEO, ecommerce SEO and link building skills

| Skill | Ask it to |
|---|---|
| `local-seo` | Get a local business into the map pack with its Google Business Profile, reviews and pages |
| `ecommerce-seo` | Fix category pages, product pages, filters and out of stock pages on an online store |
| `link-building` | Earn backlinks and check every prospect before outreach |

### SEO reporting and content refresh skills

| Skill | Ask it to |
|---|---|
| `seo-reporting` | Report outcomes, explain every rise and drop, set next steps |
| `content-refresh` | Find decaying pages and quick wins in Search Console and plan the fix |

## The SEO agent team

Talk to `seo-account-lead`. It plans the job and hands parts to the strategist, technical auditor, content strategist, writer, link builder, local specialist and reporting analyst, then checks their work and gives you one answer. More in [docs/agent-team.md](docs/agent-team.md).

## A worked example

One request to the `seo-account-lead` agent on a public open source site, with no Search Console and no keyword tool. It asked for the top fixes, a first draft topical map starting from the pages that exist, and one content brief, in under 1,800 words.

Three of the nine fixes it returned, unedited.

| # | Fix | Evidence | Impact | Effort |
|---|---|---|---|---|
| 1 | **Rebuild `quickstart.html` as a real getting-started page.** Add a sample command-line session, `CREATE TABLE` / `INSERT` / `SELECT`, how to install on each operating system, and one short example in a popular language. | It is about 400 words. The only examples are Tcl and C, with no SQL basics and no Python. Compiling the C example is sent to another page, which breaks the "5 minutes" promise. | High | Medium |
| 3 | **Publish an XML sitemap with `lastmod` dates and add a `Sitemap:` line to `robots.txt`.** | `/sitemap.xml` returns 404 and `robots.txt` has no Sitemap line. The site has hundreds of deep reference pages (for example `c3ref/`), and pages already carry "last updated" stamps that could feed `lastmod`. | Medium | Low (the docs are generated, so a script can build it) |
| 7 | **Name the common alternatives in `whentouse.html`**, with one fair section covering PostgreSQL, MySQL and plain files. | The page compares SQLite with client/server databases only as a category, plus the "competes with fopen()" line. People probably search by name (my guess). | Medium | Low |

It also listed what it could not check and marked every search phrase as a guess. The full output with the topical map and the brief is in [docs/examples/first-seo-review.md](docs/examples/first-seo-review.md). The site is a neutral public example, not a client.

## How it behaves

Every skill restates your brief, works from your data, and marks anything it could not check as not checked instead of guessing. Suggestions stay suggestions until you confirm them. Nothing is published, posted or sent for you.

## FAQ

### Can Claude do SEO?

Yes, when it follows a method. Without one it gives general advice. These skills give Claude the steps, the pass marks and the output format an agency uses, so an audit comes back as a ranked findings table and a brief comes back ready for a writer.

### What are Claude skills and how do I install them?

A skill is a folder with a `SKILL.md` file that tells Claude how to do one job. Claude reads the short description of each skill and loads the full method only when your request needs it. Install this set with the two plugin commands above or copy the folders into `~/.claude/skills`.

### Do I need Ahrefs, Semrush or another paid SEO tool?

No. The skills work from live pages, a crawl export, Search Console and GA4 exports when you have them. If you paste data from a keyword or backlink tool the skills use it. When a number is missing it is marked "not counted" and never made up.

### Does it work outside Claude Code?

The plugin install is for Claude Code. Each skill is a standard `SKILL.md` folder, so the same folders work anywhere Claude skills are supported. The agents need Claude Code.

### Which skill should I start with?

Start with `site-audit` on a site that already exists, or `keyword-research` on a new one. If you are not sure, ask the `seo-account-lead` agent and it will plan the order.

### Will it change or publish anything on my site?

No. Every skill returns a plan, a draft or a file for you to review. You apply it.

### Is it free?

Yes. The skills are MIT licensed. You only need your own Claude plan.

### Does it cover AI search and answer engines?

The audit and writing skills check that pages can be quoted by AI answers. The deep work on AI visibility lives in the sibling set [Answerable](https://github.com/threadali/answerable-aeo-claude-skills).

## More Claude skills from Rank Arrow

All sets install the same way and work together. The hub that lists them all is [Rank Arrow · Claude Skills](https://github.com/threadali/rankarrow-claude-skills).

| Skill set | What it helps with |
|---|---|
| [Answerable](https://github.com/threadali/answerable-aeo-claude-skills) | AEO and getting named in AI answers |
| [SEO Agency Autopilot](https://github.com/threadali/seo-agency-autopilot-claude-skills) | Running an SEO agency day to day |
| [Human Touch](https://github.com/threadali/human-touch-copywriting-claude-skills) | Copywriting that reads like a person |
| [Press Worthy](https://github.com/threadali/press-worthy-pr-claude-skills) | Digital PR and earned coverage |
| [Converted](https://github.com/threadali/converted-cro-claude-skills) | Conversion rate optimisation |
| [Measured](https://github.com/threadali/measured-analytics-claude-skills) | Analytics and tracking |
| [Fast Lane](https://github.com/threadali/fast-lane-performance-claude-skills) | Web performance and Core Web Vitals |
| [Click Magnet](https://github.com/threadali/click-magnet-ads-claude-skills) | Paid ads |
| [Feed Worthy](https://github.com/threadali/feed-worthy-social-claude-skills) | Social media content |
| [Inbox Ready](https://github.com/threadali/inbox-ready-email-claude-skills) | Email marketing |
| [Pipeline Full](https://github.com/threadali/pipeline-full-sales-claude-skills) | Sales |
| [Scroll Stopper](https://github.com/threadali/scroll-stopper-video-claude-skills) | Short video |
| [Pixel Perfect](https://github.com/threadali/pixel-perfect-design-claude-skills) | Design |
| [Ship It](https://github.com/threadali/ship-it-webdev-claude-skills) | Web development |
| [Locked Down](https://github.com/threadali/locked-down-security-claude-skills) | Security |

## Why I built this

I run an SEO agency and these are the methods my team uses on client sites every week. I wanted Claude to work the same way we do, with the same checks, so the output is something you can ship.

## Contributing

Ideas and fixes are welcome as issues or pull requests. Please follow the [Contributor Covenant](https://www.contributor-covenant.org/). Report security problems privately through GitHub security advisories.

## Credits

Made by Ali Sheikh. [Rank Arrow](https://rankarrow.com) · [LinkedIn](https://www.linkedin.com/in/thread-ali/) · [YouTube](https://www.youtube.com/@AliSheikhSEO) · [Facebook](https://www.facebook.com/AliSheikhSEO/)

**License** [MIT](LICENSE)
