# Fixes by platform, with a test for each

Copy the pattern, change the names, try it on a staging copy first, and keep the previous version. Replace `example.com` everywhere.

## Contents
1. robots.txt
2. noindex and canonical
3. One host and HTTPS
4. Redirects
5. WordPress settings
6. Shopify settings
7. JavaScript sites
8. Tests from the command line

## 1. robots.txt
A starting file for a shop. Keep only lines that match real URLs on the site.

```
User-agent: *
Disallow: /cart
Disallow: /checkout
Disallow: /account
Disallow: /*?*sessionid=

Sitemap: https://www.example.com/sitemap.xml
```

- Rules are case sensitive and match from the start of the path. `Disallow: /cart` also blocks `/cartoons/`. End with `$` or `/` when that matters.
- The longest matching rule wins for Google, and when two rules clash the less strict one is used. A longer `Allow` can open one path inside a blocked folder.
- Do not list secret folders. The file is public.

## 2. noindex and canonical
In the page head.

```html
<meta name="robots" content="noindex, follow">
<link rel="canonical" href="https://www.example.com/running-shoes/">
```

For files such as PDF, in the server.

```nginx
location ~* ^/downloads/.*\.pdf$ { add_header X-Robots-Tag "noindex"; }
```

```apache
<FilesMatch "\.pdf$">
  Header set X-Robots-Tag "noindex"
</FilesMatch>
```

In nginx an `add_header` inside a location block replaces the headers set above it, so repeat any security headers there. Version 1.29.3 added `add_header_inherit` to change that.

## 3. One host and HTTPS
nginx.

```nginx
server {
  listen 80;
  server_name example.com www.example.com;
  return 301 https://www.example.com$request_uri;
}
server {
  listen 443 ssl;
  server_name example.com;
  # certificate lines here
  return 301 https://www.example.com$request_uri;
}
```

Apache. Behind a proxy or CDN, `%{HTTPS}` can stay off and cause a loop, so test the forwarded protocol header there instead.

```apache
RewriteEngine On
RewriteCond %{HTTPS} off [OR]
RewriteCond %{HTTP_HOST} !^www\.example\.com$ [NC]
RewriteRule ^ https://www.example.com%{REQUEST_URI} [R=301,L]
```

## 4. Redirects
```nginx
location = /old-page/ { return 301 /new-page/; }
```

```apache
Redirect 301 /old-page/ https://www.example.com/new-page/
Redirect gone /retired-page/
```

Apache's `Redirect` matches whole path parts from the start and carries the rest over. `/old` also catches `/old/a/` and sends it to the target with `/a/` added, but it does not catch `/old-page/`. Use `RedirectMatch` with `^` and `$` for one exact URL. Test with 302 first, because browsers remember a 301.

## 5. WordPress settings
| Goal | Where |
|---|---|
| Let search engines in | Settings, Reading, clear the "Discourage search engines" box |
| Sitemap | Core makes `/wp-sitemap.xml`. An SEO plugin usually replaces it with its own. Submit only one |
| Tag, author and date archives | The SEO plugin's search appearance or titles screen, set to not show in results |
| Attachment pages | Redirect to the file or parent post in the SEO plugin |
| Sitemap returns 404 | Open Settings, Permalinks and save without changes, which rebuilds the rules |
| Two canonicals | Two SEO plugins, or a theme that prints its own. Turn one off |
| Change not visible | Clear the cache plugin, then the server cache, then the CDN |

## 6. Shopify settings
| Goal | Where |
|---|---|
| robots.txt | Add a `robots.txt.liquid` template in the theme code. Change only what you must |
| Redirects | Content, Menus, URL redirects. A redirect works only when the old URL no longer resolves |
| noindex one template | A condition in `theme.liquid` inside the head |
| Products reached through a collection path | Link to `/products/name` in the theme, not the longer `/collections/x/products/name` |
| Hide a page from search | The `seo.hidden` metafield set to 1 |
| Sitemap | Made by the platform at `/sitemap.xml` and cannot be edited |

Menu names move between versions, so confirm the path in the admin before you write it into instructions.

## 7. JavaScript sites
- Prefer server rendering or static generation for any template that must rank. Prerendering is a workaround.
- Use real URLs through the History API, not `#` fragments.
- Return a true 404 status for unknown routes. If the server cannot, add a noindex to the error view.
- Put title, canonical and robots in the server response for each route.
- Load lists with real pagination links behind the infinite scroll.

## 8. Tests from the command line
```
curl -sI https://www.example.com/page/                    # status and headers
curl -sIL http://example.com/page/ | grep -i -E "^(HTTP|location)"   # every hop
curl -s https://www.example.com/page/ | grep -i -E "canonical|robots"  # tags in raw HTML
curl -s -o /dev/null -w "%{http_code}\n" https://www.example.com/no-such-page-123/   # must be 404
```

Some servers answer a HEAD request in a different way from a normal one. If `-I` looks odd, repeat with `-s -D - -o /dev/null`.
