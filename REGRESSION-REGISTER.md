# Top Media regression register (private)

Every fault found in a Top Media release, and what now prevents it. Applies to every brand. Not deployed. Updated 22 December 2026 (Calgary release).

| # | Fault (where first seen) | Prevention | Enforced by |
| --- | --- | --- | --- |
| 1 | Another city's or brand's name left in shared code (Vancouver strings in `site.js`, internal `ctm-` prefixes in Toronto) | Deployed folder scanned for other brand and city names and internal prefixes, scripts and data included | `check.py` (OTHER, intern) |
| 2 | Photography disclaimers or credits on public pages ("illustrative", "not client work") | Disclaimer and credit phrases rejected in both languages; only licences that need no credit are used | `check.py` (disc), library review |
| 3 | Small-company or unsupported scale language ("small", "boutique", "freelancers", "10,000+") | Banned wording in public copy | `check.py` (ban), `commercial-priority.mjs` PUBLIC_BANNED |
| 4 | Drone, aerial or LiDAR services implied | Words rejected; FAQs explain scale without them | `check.py` (ban) |
| 5 | Implied engineering registration or licensing | No regulator named; copy states media production only, not an engineering firm | `check.py` (APEGA), content review |
| 6 | Wrong or misspelled sales address | Only sales@calgarytopmedia.ca may appear; "calagary" rejected | `check.py` (email scan, ban) |
| 7 | Commercial hierarchy drift (advertising or video not leading, sports or fashion out of place) | Hierarchy asserted on industries, homepage showcases, footer and services; industry hub and homepage order checked | `build.mjs` (CPF.assertOrder, assertShowcase, assertServiceLead), `check.py` |
| 8 | Flagship oilfield pages with typographic panels instead of photographs | At least three photographs on each flagship oilfield page; oilfield subjects fall back to oil and gas, then industrial | `check.py`, `commercial-priority.mjs` PHOTO_SUBJECTS |
| 9 | Hosting served the repository root, showing the README (Toronto) | Deploy `docs/` only; README and source never inside `docs/`; development files rejected there | `DEPLOY.md`, `check.py` |
| 10 | Live site broke briefly after a release because cached pages pointed at removed hashed files (Toronto) | Previous release's hashed scripts and styles carried in `cgy/previous-assets/` | `build.mjs` |
| 11 | Time estimates or completion claims that could not be stood behind | Status reported only as completed, verified, remaining, blocked or decision needed | Working rule |
| 12 | Development files or the photo register in the deployed folder | Rejected by name and extension | `check.py` |
| 13 | French anglicisms and spacing faults | Terminology list and typography applied to every French page | `build.mjs` (CPF.assertFrench, frenchTypography) |
| 14 | Titles or descriptions too long or duplicated | Length 25–70 / 70–165 and uniqueness checked | `check.py` |
| 15 | Same photograph twice on one page | Checked on every page | `check.py`, photo planner |
| 16 | Telephone number published | Rejected | `check.py` |
| 17 | Counts in the copy not matching the pages that exist | Counts written from data; checker compares | `build.mjs` (nw), `check.py` |
| 18 | Enquiry type missing or out of step between languages | Every service's enquiry type must exist in both languages at the same position | `build.mjs` |
| 19 | Development repository made public to enable hosting | Repositories stay private; hosting from private repositories only | `DEPLOY.md`, working rule |
| 20 | Release not reproducible | Fresh clone must rebuild `docs/` byte for byte before a release is reported complete | Release procedure |
| 21 | A brand mark visible on a neighbouring building slipped through photo review (Calgary `y15004`) | Photo removed and recorded in `library-excluded.json`; every photograph is checked at full size for signage and logos before use | Library review |
| 22 | Layout shift from showcase emphasis that changed font sizes (CLS 0.107 on the Calgary homepage) | Emphasis by opacity, colour and transform only; CLS measured on every template page while scrolling, limit 0.1 | `qa/templates.mjs`, `cgy.css` |
| 23 | A new city site that reads as a copy of another (Calgary built on Vancouver's compositions) | Each brand gets its own signature layer (hero, journey and page compositions); the checker requires Calgary's hero composition | `check.py`, design review |
| 24 | Low-contrast secondary text on light sections | axe colour-contrast check at 390 and 1440 px on every template page | `qa/templates.mjs` |
