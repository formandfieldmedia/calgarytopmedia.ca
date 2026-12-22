# Calgary Top Media website

This is the complete project for calgarytopmedia.ca: source code, photographs, fonts, build scripts, documentation and the finished website. It is the permanent source of truth for the site. A fresh clone can rebuild the website and deploy it without any preview service or working environment.

**This repository stays private.** The website will be public; this development repository is not. Only `docs/`, the production website, is ever deployed. The repository also holds the private photo source register (`library.json`), the private photography gap register (`PHOTO-GAPS.md`), the regression register (`REGRESSION-REGISTER.md`), internal notes and development tools. None of these are deployed.

## What is in the repository

| Folder or file | Contents |
| --- | --- |
| `docs/` | The finished website, ready to deploy: 238 indexable pages (119 English, 119 French), 241 HTML files and 286 photographs in AVIF and WebP. Framework 2027.3 with the Calgary signature design layer, release of 22 December 2026. Not yet published. |
| `cgy/` | Build script, English and French page content, styles and scripts, the commercial priority framework, the checker and the photo tools |
| `src/` | Shared design system (`assets/site.css`, `assets/site.js`, `assets/cloud.js`) and fonts (Inter subset, IBM Plex Mono 500) |
| `library/` | The 286 original photographs used by the site. English descriptions and the private source register are in `library.json`, French descriptions in `library-fr.json`. |
| `qa/` | The browser test scripts used for this release (see `qa/README.md`) |
| `package.json`, `package-lock.json` | Pinned dependencies: sharp 0.35.6 and esbuild 0.28.2 |
| `.env.example` | Build settings. No secret is needed. |
| `DEPLOY.md` | Hosting, DNS and mailbox steps (prepared, not applied) |
| `PHOTO-GAPS.md` | Private: photographs still missing before public launch, with their exact sources |
| `REGRESSION-REGISTER.md` | Private: every past fault and the check that now prevents it |

## Build

Requirements: Node 20 or later (this release used Node 22, see `.nvmrc`) and Python 3 for the checker.

```
npm ci
npm run build        # writes the finished website to dist-cgy/
npm run check        # page checks (0 faults expected)
```

The first build encodes every photograph (about ten minutes) and stores the results in `.cache/`; later builds take seconds. The build is deterministic: with the same source and the pinned dependencies it reproduces `docs/` byte for byte.

To publish a change, rebuild the deployable copy and commit it with the source change:

```
npm run build:docs   # rebuilds docs/
npm run check:docs
```

To connect a form service instead of direct-email enquiries, set its endpoint at build time (see `.env.example`):

```
CGY_FORM_ENDPOINT=https://<form service endpoint> npm run build:docs
```

## Where things live

| What | File |
| --- | --- |
| Site name, sales email, enquiry pathways, FAQ, districts | `cgy/content.mjs` (English), `cgy/content-fr.mjs` (French) |
| 43 services in eight pillars | `cgy/x-services-adv.mjs`, `x-services-adv2.mjs` (advertising and video), `x-services-new.mjs`, `x-services-energy.mjs` (oilfield, energy and industrial), `x-services-con.mjs`, `x-services-eng.mjs`, `x-services-corp.mjs`, `x-services-ind.mjs`, `x-services-design.mjs` |
| 39 industries in the 27-category Calgary order (fashion last) | `cgy/x-industries-a.mjs` to `x-industries-f.mjs` |
| 14 place pages (7 City of Calgary districts, 6 Calgary Region communities, Alberta) and the City permit summary | `cgy/x-markets-cgy.mjs` |
| Production programs and usage licensing | `cgy/x-company.mjs` |
| Commercial priority framework 2027.3, with the Calgary hierarchy (`useBrand('calgary')`) and the public wording bans | `cgy/commercial-priority.mjs` |
| Page templates, homepage order, coverage map, photo planning, sitemap, structured data, SEO metadata | `cgy/build.mjs` |
| Styles, animations and interactions | `src/assets/site.css`, `src/assets/site.js`, `src/assets/cloud.js`, `cgy/cgy.css`, `cgy/cgy.js` |
| Wordmark | `cgy/logo.json` |
| Checker | `cgy/check.py` |

## Commercial hierarchy (directive of 22 December 2026)

1 Advertising & Commercials, 2 Cinematic Video Production (a core service, so industry numbers skip 02), 3 Oilfield Services, 4 Oil & Gas, 5 Energy & Utilities, 6 Construction & Infrastructure, 7 Engineering, 8 Data Centres, AI & Digital Infrastructure, 9 Industrial & Manufacturing, 10 Mining & Natural Resources, 11 Corporate & Enterprise, 12 Banking, Finance & Investment, 13 Military, Defence & Aerospace, 14 Architecture & Commercial Real Estate, 15 Technology & Telecommunications, 16 Agriculture & Agribusiness, 17 Transportation & Logistics, 18 Forestry & Wood Products, 19 Government & Public Sector, 20 Healthcare & Pharmaceuticals, 21 Education & Research, 22 Consumer Products & Retail, 23 Automotive, 24 Professional Sports, 25 Entertainment & Hospitality, 26 Luxury, 27 Fashion.

The homepage runs in the same order: advertising, video production and formats, oilfield / oil and gas / energy, construction, engineering, data centres, industry, corporate and financial, then capabilities, industries, coverage, programs and process. Engineering is a standalone category. The site states that the company is a media production company, not an engineering firm, and makes no reference to engineering registration or licensing.

## Calgary signature design layer

Calgary shares the network's design DNA (black, white and #FF0000, Inter and IBM Plex Mono, monochrome photography, the red-dot cursor) but not its compositions. Its own components, in `cgy/build.mjs`, `cgy/cgy.css` and `cgy/cgy.js`:

- **Head office ↔ field hero** (`.cgh`): a film viewfinder over downtown Calgary and an Alberta field photograph, with a draggable divider (a range control, so it works by keyboard), live 24 fps timecode and a Mountain Time data rail.
- **Well to head office** (`.wj`): six stages from fabrication to head office; on large screens vertical scroll drives a horizontal journey with a red progress rail, elsewhere it is a swipe carousel. Focus moves the page to the stage that holds it.
- **Detail study** (`.dst`): a 2.5× viewfinder loupe over construction photography (pointer, touch drag or arrow keys), with three study photographs.
- **Data centre plate** (`.fsx`): full-screen photograph that scales in, with technical grid lines that draw in.
- **Layered industrial composition** (`.lyr`) with depth parallax.
- **Cinematic page hero** (`.dv-k`) on every service, industry, place and coverage page: full-bleed plate, viewfinder corners and a data rail (number, category, approximate coordinates for single places, Mountain Time).
- **Coverage map** with a schematic Alberta inset; cross-document page transitions where browsers support them.

All motion uses transforms, clip-path, opacity and custom properties, stops under `prefers-reduced-motion`, and keeps layout shift near zero (0.007 at most on the tested pages). Coordinates are rounded city or place centres marked "≈"; no site, permit or project data is invented.

## Photographs

The build renders the photographs in black and white, in AVIF and WebP at several widths, within the framework's byte ceilings. Each page draws its own set. A photograph is placed only on pages of its own subject (or a related subject the framework allows). The flagship oilfield and oil and gas pages always carry photographs; the checker fails if one has fewer than three.

**Licensing (private).** The site uses 286 photographs: Unsplash License 162 (one, `y15003`, recorded from a prior source register with a note to re-verify the current terms), CC0 90, Pexels License 25 and public domain 9. `library-excluded.json` lists photographs removed after review and why. None requires a credit, so the site shows no photo credits and no photography disclaimers. Every source is in `library.json`. Photographs with CC BY or other attribution licences are excluded. Faces without a release, brand marks, other cities' landmarks and aerial views were excluded during review.

**Still missing before public launch:** pumpjacks, drilling rigs and well sites. The Drive library has none, and the source register's hosts could not be reached from the build environment. The exact assets are listed in `PHOTO-GAPS.md`.

To add a photograph: put the file in `library/`, add an entry to `library.json` (id, file, width, height, orientation `l` or `p`, category, English description, source and licence) and its French description to `library-fr.json`, and rebuild. To pin a photograph to a page, add `'#<id>'` to that page's `photos` or `cats` list.

## Rules the build and checker enforce

The build stops if the hierarchy order breaks anywhere (industries, homepage showcases, footer), if Advertising Production and Video Production do not lead the services, if a required sector page is missing, if an enquiry type is duplicated or missing in either language, or if French copy uses a banned anglicism.

The checker (`cgy/check.py`) also rejects: other Top Media brand or city names anywhere in the deployed folder (scripts and data included); internal identifiers and development files in the deployed folder; any email address other than sales@calgarytopmedia.ca; photo credits and disclaimers ("illustrative", "not client work", "stock photography" and similar, in both languages); small-company language, drone, aerial or LiDAR wording, and engineering-registration references; wrong counts in the copy; broken links, missing images, bad structured data, duplicate titles, hreflang faults and orphan pages; and the hierarchy order of the industry hub and the homepage.

## Repository standard (every Top Media website)

1. Each website has one private repository in the formandfieldmedia account, named exactly as its domain. Development repositories are never made public.
2. The repository holds the complete editable source, every photograph and font the build uses (with the photo register), pinned dependencies, build settings without secrets, and the tested website in `docs/`. The commit history is kept in full and is never rewritten or deleted.
3. Only `docs/` is deployed, through a host that can serve a private repository. `docs/` never contains internal documentation, development tools, the photo register or references to other brands.
4. Every photograph whose licence requires a credit is credited on the site; this release uses none.
5. `README.md` covers structure, build and standards. `DEPLOY.md` covers hosting, DNS and the mailbox. `qa/` holds the release test scripts.
6. A release counts as complete only when a fresh clone rebuilds it and the output matches `docs/` exactly.
7. Before a release is replaced, the previous one is kept on a backup branch, and its hashed script and style files are copied into `cgy/previous-assets/` so that the next build carries them and cached pages keep working.
8. Secrets, `node_modules/`, caches and local build folders are never committed.
