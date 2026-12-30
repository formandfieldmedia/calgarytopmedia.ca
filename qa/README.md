# Browser tests for the Calgary Top Media website

These tests open the finished website in Chrome or Chromium. They are not needed to build or publish it.

Set up once, then serve a build on port 8240:

```
cd qa && npm install && cd ..
export CHROME=/path/to/chrome     # default /usr/bin/google-chrome
mkdir -p qa/out
node qa/serve.mjs docs 8240 8241 qa/out/endpoint.jsonl &
```

| Script | What it checks | Run |
| --- | --- | --- |
| `serve.mjs` | Serves a folder the way a static host does: files, trailing slashes, `404.html`, and no posting. A second port stands in for a delivery service. | `node qa/serve.mjs <folder> <port> <service port> <log file>` |
| `enquiry-core.mjs` | The enquiry on the contact page, the five service pages and the four industry pages with a film, in both languages: right service and industry, fields, message, address, nothing posted | `node qa/enquiry-core.mjs http://localhost:8240` |
| `enquiry-email.mjs` | The detailed forms: fill, review, then open an email to the sales address | `node qa/enquiry-email.mjs http://localhost:8240 qa/enquiry-cases.json qa/out/enquiry.json` |
| `enquiry-from-pages.mjs` | Links from a page to its detailed form choose the right type of project | `node qa/enquiry-from-pages.mjs http://localhost:8240` |
| `layout.mjs` | Pages at 390, 768 and 1440 px: script errors, failed files, sideways scrolling, cut or overlapping text, layout shift | `PORT=8240 PAGES=qa/pages-all.json OUT=qa/out/layout.json node qa/layout.mjs` |
| `templates.mjs` | Accessibility (axe, WCAG 2.2 AA), keyboard and focus, reduced motion, layout shift, forms, search, language switch | `PORT=8240 PAGES=qa/pages-templates.json OUT=qa/out/templates.json node qa/templates.mjs` |
| `headings.mjs` | Every heading stays inside its box and the window | `BASE=http://localhost:8240 node qa/headings.mjs qa/pages-key.json '[390,1024,1440]' qa/out/headings.json` |
| `french-scan.mjs` | Lists every match of the French wording rules, with its context | `node qa/french-scan.mjs docs ../cgy/order.mjs` |
| `image-compare.mjs` | Full-size crops of two encodings of one photograph, side by side | `node qa/image-compare.mjs <a> <b> <out.png>` |

Page lists: `pages-all.json` (every page), `pages-templates.json` (one page of each kind), `pages-key.json` (main pages).
