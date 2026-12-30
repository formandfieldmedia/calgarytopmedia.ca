# Calgary Top Media website

Source and finished pages of [calgarytopmedia.ca](https://calgarytopmedia.ca), in English and Canadian French.

Calgary Top Media produces commercial video in Calgary, the Calgary Region and Alberta. Four more services carry the same work: web development, full-stack development, photography and printing.

This repository is public. Only `docs/` is the website; everything else is what builds and checks it.

## What the site holds

| Part | Addresses |
| --- | --- |
| Homepage: the opening, one campaign in every length and frame, the five services, films for local industries, a production brief, then Calgary's own sections | `/`, `/fr/` |
| The five services, each ending on the enquiry with its own service chosen | `/services/video-production/`, `/services/enterprise-web-development/`, `/services/full-stack-development/`, `/services/commercial-photography/`, `/services/commercial-print-production/` |
| 39 specialist services, in eight groups | `/services/…` |
| 39 industries; oil and gas, engineering, financial services and commercial real estate also show the film we would make | `/industries/…` |
| Calgary and Alberta: seven districts, six communities of the Calgary Region, and the province | `/calgary/…` |
| Production brief, programs, approach, usage licensing, agency partnerships, enterprise, questions, company | `/production-brief/` and others |
| Shooting calendar: sunrise, sunset and golden hour for every month of 2027 | `/shooting-calendar/` |
| Enquiry, and nine detailed forms by type of project | `/contact/`, `/contact/…` |

Every English page has a French twin under `/fr/`. Page addresses do not change once published.

## Build

Node 20 or later (`.nvmrc` names the version used) and Python 3 for the checks.

```
npm ci
npm run build:docs   # writes the finished website to docs/
npm run check:docs   # 0 faults expected
```

`npm run build` and `npm run check` do the same in `dist-cgy/`, which is not committed. The first build encodes every photograph, which takes about ten minutes, and keeps the results in `.cache/`; later builds take less than a minute. The same source gives the same `docs/`, byte for byte.

To publish, commit the source and `docs/` together. The website is served from `docs/`.

## Where things live

| What | File |
| --- | --- |
| Pages, homepage order, navigation, menu, footer, photograph planning, sitemap, structured data | `cgy/build.mjs` |
| The five services: names, addresses, what each one answers, includes, delivers, depends on and leaves out | `cgy/x-core.mjs` |
| Page text of the services | `cgy/x-services-*.mjs` (video production in `x-services-adv.mjs`, photography in `x-services-adv2.mjs`, web development and printing in `x-services-ind.mjs`, full-stack development in `x-services-full.mjs`) |
| Industries, in their published order | `cgy/x-industries-a.mjs` to `x-industries-f.mjs`, order in `cgy/order.mjs` |
| Places, filming permissions | `cgy/x-markets-cgy.mjs` |
| Site name, address for enquiries, detailed forms, questions | `cgy/content.mjs` (English), `cgy/content-fr.mjs` (French) |
| Programs and usage licensing | `cgy/x-company.mjs` |
| Shooting calendar | `cgy/light/` |
| Rules the build enforces: order, wording of the forms, French terms and typography, image weight | `cgy/order.mjs` |
| Sections shared by the main pages: the five services, films, production brief, drawings, enquiry | `offer/` (`kit.mjs`, `x.css`, `x.js`; Calgary's brief is `offer/briefs/calgary.json`) |
| Styles and scripts | `src/assets/` (base), `cgy/cgy.css` and `cgy/cgy.js` (Calgary) |
| Photographs, with a description in each language | `library/`, `library.json`, `library-fr.json` |
| Fonts: Inter and IBM Plex Mono | `src/*.woff2` |
| Scripts and styles of the version now online, carried into the next one so that a cached page keeps working | `cgy/previous-assets/` |
| Checks: every built page, then in a real browser | `cgy/check.py`, `qa/` (see `qa/README.md`) |

`offer/` is replaced as one piece, so Calgary's own adjustments to those sections belong in `cgy/cgy.css`, not in that folder.

## Enquiries

Every enquiry is addressed to sales@calgarytopmedia.ca. The site is a set of files with no server, so the page writes the message and the visitor sends it from their own email. The message names the website, the city, the province and the language, and the industry when the visitor came from an industry page. Nothing is shown as sent unless a delivery service confirms it.

To deliver enquiries without the visitor's email, set `CGY_ENQUIRY_ENDPOINT` (the enquiry) and `CGY_FORM_ENDPOINT` (the detailed forms) when building; see `.env.example`.

## Photographs

The build renders them in black and white, in AVIF and WebP, at several widths. A page only shows photographs of its own subject, and never the same one twice. When a subject has none left, a typographic panel takes the place.

To add one: put the file in `library/`, add its id, file name, width, height, orientation (`l` or `p`), subject and English description to `library.json`, add the French description to `library-fr.json`, and build. To choose a photograph for a page, put `'#<id>'` in that page's `photos` or `cats` list.

## What the checks refuse

`cgy/check.py` reads every page of the build: one main heading, title and description lengths, working links and pictures, unique ids, structured data, both languages pointing to each other, the sitemap, the five services in order under their exact names in the navigation, menu, opening, services page and footer, the enquiry with the right service chosen, the homepage order, counts in the text, one email address, no telephone number, no picture credits and no source files in `docs/`.

## What is not in this repository

- Working notes and records, and the private word list the checker can read (`CGY_WORDS`).
- Passwords, keys and `.env` files. The build needs none.
- `node_modules/`, `.cache/`, `dist-cgy/` and test output, which the commands above recreate.
