# Calgary Top Media: deployment, DNS and mailbox (prepared, not applied)

None of these steps has been run. No hosting has been set up, no subscription has been bought and DNS has not been changed. The owner will choose hosting for the whole Top Media network separately. Deploy, publish and change DNS only after the owner authorizes it.

## 1. Build for launch

```
npm ci
npm run build:docs   # rebuilds docs/, the deployable copy
npm run check:docs   # must report 0 faults
```

`docs/` already holds the tested release of 22 December 2026. It contains `CNAME` (calgarytopmedia.ca), `.nojekyll`, `404.html`, `_headers` (for hosts that read it), `sitemap.xml`, `robots.txt` and `llms.txt`.

Without `CGY_FORM_ENDPOINT`, every enquiry form works in direct-email mode. The visitor reviews their answers, then their own email app opens a ready-to-send message to sales@calgarytopmedia.ca. No form service is contacted and nothing is shown as sent. To connect a form service, rebuild with its endpoint:

```
CGY_FORM_ENDPOINT=https://<form service endpoint> npm run build:docs
```

## 2. Hosting: deploy docs/ only, from this private repository (decision pending)

This repository stays private. Only `docs/`, the production website, is deployed. The source, the photo registers, the documentation and the development tools never are. The host must be able to serve from a private repository. GitHub Free offers Pages only for public repositories, so it cannot serve this repository while it is private.

Options for the network-wide decision:

- **GitHub Pages from private repositories** (needs a paid GitHub plan on formandfieldmedia). In the repository settings, under Pages, choose "Deploy from a branch", then `main` and `/docs`. Verify the domain first under the account's Settings, Pages, Verified domains.
- **Another host that connects to private GitHub repositories.** Set the publish directory to `docs` and leave the build command empty, since `docs/` is already built. That host's DNS records replace the ones in section 3.

Do not make the repository public to enable hosting.

## 3. Porkbun DNS records (for GitHub Pages; another host gives its own)

Keep Porkbun's nameservers. Do not change them without the owner's authorization. Remove Porkbun's default parking records for the root and the wildcard first. Do not touch any mail records.

| Type | Host | Answer | TTL |
| --- | --- | --- | --- |
| A | (blank, the root) | 185.199.108.153 | 600 |
| A | (blank, the root) | 185.199.109.153 | 600 |
| A | (blank, the root) | 185.199.110.153 | 600 |
| A | (blank, the root) | 185.199.111.153 | 600 |
| AAAA | (blank, the root) | 2606:50c0:8000::153 | 600 |
| AAAA | (blank, the root) | 2606:50c0:8001::153 | 600 |
| AAAA | (blank, the root) | 2606:50c0:8002::153 | 600 |
| AAAA | (blank, the root) | 2606:50c0:8003::153 | 600 |
| CNAME | www | formandfieldmedia.github.io | 600 |
| TXT | _github-pages-challenge-formandfieldmedia | (value shown by GitHub when verifying the domain) | 600 |

These addresses come from GitHub's documentation for custom domains. Check them again on launch day.

## 4. Sales mailbox and enquiry routing (must be done before launch)

The site shows one address: **sales@calgarytopmedia.ca** (spelling checked by the build checker). Every enquiry form addresses its email there.

Routing standard (zero-regression directive): city-brand enquiries are handled at sales@canadatopmedia.ca. Set up sales@calgarytopmedia.ca as a forward to that inbox. The Canada Top Media address never appears on the Calgary site.

- **Porkbun email forwarding** (Email, Email Forwarding): forward `sales@calgarytopmedia.ca` to `sales@canadatopmedia.ca`. Porkbun adds:

| Type | Host | Answer | Priority | TTL |
| --- | --- | --- | --- | --- |
| MX | (blank, the root) | fwd1.porkbun.com | 10 | 600 |
| MX | (blank, the root) | fwd2.porkbun.com | 20 | 600 |
| TXT | (blank, the root) | v=spf1 include:_spf.porkbun.com ~all | | 600 |

- Or a hosted mailbox with its own MX, SPF and DKIM records, forwarding to sales@canadatopmedia.ca.

Delivery counts as verified only when test enquiries, sent from another address through both the English and the French contact pages, arrive at sales@canadatopmedia.ca.

## 5. After DNS resolves

1. Open https://calgarytopmedia.ca and https://www.calgarytopmedia.ca. Both should load over HTTPS, and `www` should redirect to the root.
2. Send the two test enquiries in section 4 and confirm delivery.
3. Submit `https://calgarytopmedia.ca/sitemap.xml` to Google Search Console and Bing Webmaster Tools.
