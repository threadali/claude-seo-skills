# Staging comparison and timeline

## Compare old with new
Every A page by hand, every template by sample.

| Item | Same or better means | Fault |
|---|---|---|
| Status | 200 | 404, or login wall for crawlers after launch |
| Title, description | Kept on pages that rank | Pattern text, brand only |
| H1 and headings | Same subject and order | H1 lost in a banner |
| Main text | No less than before on what earned clicks | Sections cut "for design" |
| Questions and tables | Kept as text | Turned into images |
| Images | Present, alt text kept, sizes set | New names with no redirect |
| Links out of the page | Parent, siblings, money pages | Related block gone |
| Links into the page | About the same number | Dropped from the menu |
| Canonical | New address of itself | Staging, old domain, none |
| Robots tag and headers | None on launch | noindex |
| Structured data | Same types, new addresses, one Organization | Lost, or printed twice |
| hreflang | New addresses, returned | Old addresses |
| Raw HTML | Main text and links present | Empty until scripts run |
| Mobile | Same content | Hidden parts missing |
| Forms, basket, search | Work, tracked | Silent failure |
| Speed | No slower | Heavy theme |
| 404 page | Status 404, helpful | 200, or home |

A quick filter. Sort pages by the change in words of main text. Read every A page that lost more than about a fifth.

## Timeline back from launch
| When | Work |
|---|---|
| 8 weeks or more | Scope, risks, benchmark, platform limits |
| 6 weeks | Inventory, A, B and C marks |
| 4 weeks | Map, first check, staging crawl |
| 3 weeks | Fix templates, second crawl |
| 2 weeks | Redirect test, A pages approved, freeze on new content |
| 1 week | Backup test, tracking test, lower DNS time to live |
| 2 days | Go or no go |
| Launch | List in the skill |
| 2 weeks after | Daily checks |
| 12 weeks after | Final report, then lessons |

With less time, cut scope and not checks. Keep old URLs, keep old text, move the design only.

## Rollback plan
```
Trigger      <what must happen, for example orders stop, or A pages return errors for 60 minutes>
Who decides  <name, phone>
Who acts     <name, phone>
Restore      <backup, DNS, redirect file, where they are>
Time limit   <after this point we fix forward>
Data written since launch   <orders, forms, how they are kept>
```
