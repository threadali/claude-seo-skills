# What each indexing status means and what to do

Statuses as they appear in the Search Console page indexing report. Check three to ten example URLs before you act. Names change from time to time, so match by meaning.

## Usually correct as they are
| Status | Meaning | Check | Act only if |
|---|---|---|---|
| Page with redirect | The URL redirects, so it is not indexed | Target is right and one hop | It is in the sitemap or linked from the site. Then update those |
| Alternate page with proper canonical tag | A copy that names its main version | The main version is indexed | The page should rank alone. Then give it a self canonical and its own content |
| Excluded by noindex tag | You asked for it to stay out | The list holds only low value pages | A page that should rank is in the list. Find where the tag comes from (template, plugin, header) |
| Not found (404) | The URL is gone | Links in, backlinks, past clicks | It has any of them. Then 301 to the closest page, or restore it |
| Blocked by robots.txt | The crawl is refused | The rule blocks only waste | It should rank, or it needs its noindex read |

## Usually need work
| Status | Likely causes | Test | Fix |
|---|---|---|---|
| Crawled, currently not indexed | Adds nothing new, near copy, soft 404, few links in, or simply very new | Read ten side by side. Search a full sentence from the page in quotes. Count links in | Merge copies. Add real content to pages worth keeping. Link to them. Remove the rest from the sitemap |
| Discovered, currently not indexed | Google knows the URL and put off fetching it. Slow server, too many low value URLs, weak links | Crawl stats response time and errors. Share of parameter URLs in the crawl | Cut waste URLs, speed the server up, link from pages that get crawled often |
| Duplicate without user selected canonical | Copies with no canonical | Compare the URL with the one Google chose | Add a self canonical to the main one, point the copy to it or redirect |
| Duplicate, Google chose different canonical than user | Your canonical disagrees with links, sitemap, redirects or content | List every signal for both URLs. Links, sitemap, hreflang, redirect, text | Make all of them name the same URL. If the texts are the same, change one or accept Google's choice |
| Soft 404 | A 200 page that reads as empty or missing | Look at the rendered page. Empty list, "no results", error text, or a redirect to the home page | Return 404 or 410, or give the page real content |
| Server error (5xx) | Overload, timeouts, broken code on one template. Google treats a 429 as a server error too | Time of the errors against logs and releases | Fix the cause, then validate |
| Redirect error | Loop, too many hops, or an empty address | Follow each hop | One hop to a 200 page |
| Blocked due to unauthorized request (401) or access forbidden (403) | Login or firewall | Fetch as a crawler and check the firewall log | Allow verified search bots, or accept it for private pages |
| Blocked due to other 4xx issue | A 4xx code with no status of its own | Request the URL and read the exact code | Correct the rule or route that returns it |
| Indexed, though blocked by robots.txt | Others link to a blocked URL | Should it be in search | Should not. Allow the crawl and add noindex. Should. Remove the block |
| Page indexed without content | Google could not read the text | Rendered HTML in URL Inspection | Fix rendering, or remove cloaking by a firewall |

## Reading the pattern
| Pattern | First suspicion |
|---|---|
| One template makes up most of a reason | A template setting, or the content model of that template |
| All templates rise on one day | Release, host change, firewall or robots.txt |
| Indexed falls and "crawled, not indexed" rises over months | Quality of the set of pages, not a switch |
| "Discovered" keeps growing | URLs are being created faster than they earn a crawl |
| Submitted pages are fine, all the trouble is in "all known pages" | Mostly normal. Look for waste URLs only |

## After the fix
Press validate once per reason. Google says validation takes up to about two weeks, sometimes much longer, and it stops at the first URL that still fails. The indexed count for the template's own sitemap file is the clearer measure.
