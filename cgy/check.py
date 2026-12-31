"""Checks a finished build of calgarytopmedia.ca.

    python3 cgy/check.py docs

Prints the number of pages and faults, then each fault. The exit code is 1 when there is a fault.
Optional: CGY_WORDS=<file> names a private list, one expression per line, of words that must not appear on the site."""
import html
import json
import os
import re
import sys

D = sys.argv[1]; HOST = 'https://calgarytopmedia.ca'; MAIL = 'sales@calgarytopmedia.ca'
F = []; pages = {}
for r, _, fs in os.walk(D):
    for f in fs:
        if f.endswith('.html'): p = os.path.join(r, f); pages['/' + os.path.relpath(p, D).replace('index.html', '')] = open(p, encoding='utf8').read()
files = set('/' + os.path.relpath(os.path.join(r, f), D) for r, _, fs in os.walk(D) for f in fs)
words_file = os.environ.get('CGY_WORDS', '')
PRIVATE = [w.strip() for w in open(words_file, encoding='utf8') if w.strip() and not w.startswith('#')] if words_file else []

plain = lambda h: re.sub(r'<[^>]+>', ' ', re.sub(r'<script.*?</script>|<style.*?</style>', '', h, flags=re.S))
main_of = lambda h: (re.search(r'<main id="main">(.*)</main>', h, re.S) or [None, ''])[1]
photo_ids = lambda h: list(dict.fromkeys(re.findall(r'/media/calgary/([a-z]\d{3,5})-\d+\.webp', h)))

# ── the five core services: order, addresses and names in both languages ─────────────────────────────────────────────
CORE = [
    ('video', '/services/video-production/', 'Video production', '/fr/services/production-video/', 'Production vidéo'),
    ('web', '/services/enterprise-web-development/', 'Web development', '/fr/services/developpement-web-entreprise/', 'Développement Web'),
    ('fullstack', '/services/full-stack-development/', 'Full-stack development', '/fr/services/developpement-web-full-stack/', 'Développement Web full stack'),
    ('photo', '/services/commercial-photography/', 'Photography', '/fr/services/photographie-commerciale/', 'Photographie'),
    ('print', '/services/commercial-print-production/', 'Printing services', '/fr/services/production-imprimes-commerciaux/', 'Services d’impression'),
]
ADDR = {'en': [c[1] for c in CORE], 'fr': [c[3] for c in CORE]}; NAME = {'en': [c[2] for c in CORE], 'fr': [c[4] for c in CORE]}


def five(u, where, block, lang, names=True):
    """The first service links of a block are the five core services, in order, under their exact names."""
    links = re.findall(r'<a [^>]*?href="((?:/fr)?/services/[^"#?]+/)"([^>]*)>(.*?)</a>', block or '', re.S)[:5]
    got = [a for a, _, _ in links]
    if got != ADDR[lang]: F.append(f'{u}: {where} does not open with the five services in order: {got}'); return
    if names:
        for (_, attr, inner), want in zip(links, NAME[lang]):
            label = re.search(r'aria-label="([^"]*)"', attr); inner = re.sub(r'<svg.*?</svg>', '', inner, flags=re.S)
            text = html.unescape(label[1] if label else re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', inner))).strip()
            if want not in text: F.append(f'{u}: {where} names a service "{text}", not "{want}"')


# ── every page: head, headings, links, pictures, ids, words ──────────────────────────────────────────────────────────
credit = re.compile(r'(illustrative|not our photography|stock photo\w*|photo credits?|crédits? photo|photographe :|photo by|photo:|courtesy of|avec l’aimable autorisation|photographie illustrative|not client work|not our (?:work|photography)|pas de mandats? clients?|visual reference|référence visuelle|concept imagery|imagerie conceptuelle|concept visuali[sz]ation|visualisation conceptuelle|sample project|projet type|mock campaign|placeholder|not taken at this location|library photograph\w*)', re.I)
ban = re.compile(r'\b(small\w*|petite?s?|1,000\+|10,000\+|lorem|drone|aerial|LiDAR|headquartered|based in|TODO|TBD|boutique|freelanc\w*|calagary|APEGA' + ''.join('|' + w for w in PRIVATE) + r')\b', re.I)
GUIDE = ('/filming-in-calgary/', '/fr/tourner-a-calgary/')
titles = {}; descs = {}
for u, h in pages.items():
    t = re.search(r'<title>(.*?)</title>', h).group(1); d = re.search(r'name="description" content="([^"]*)"', h).group(1)
    idx = 'noindex' not in h; lang = 'fr' if u.startswith('/fr/') else 'en'
    if idx: titles.setdefault(t, []).append(u); descs.setdefault(d, []).append(u)
    if idx and not re.search(r'rel="canonical" href="' + re.escape(HOST + u) + '"', h): F.append(f'{u}: canonical')
    if len(re.findall(r'<h1[ >]', h)) != 1: F.append(f'{u}: h1 count')
    if idx and not (25 <= len(html.unescape(t)) <= 70): F.append(f'{u}: title length {len(html.unescape(t))}')
    if idx and not (70 <= len(html.unescape(d)) <= 165): F.append(f'{u}: description length {len(html.unescape(d))}')
    for m in re.findall(r'<script type="application/ld\+json">(.*?)</script>', h, re.S):
        try: json.loads(m)
        except Exception as e: F.append(f'{u}: bad JSON-LD {e}')
    txt = plain(h)
    for m in ban.finditer(txt):
        if u in GUIDE and m.group(0).lower() in ('drone', 'drones'): continue  # the guide explains the City's own drone permit; no page offers the service
        F.append(f'{u}: word not used on this site "{m.group(0)}"')
    for m in credit.finditer(txt): F.append(f'{u}: picture credit or disclaimer "{m.group(0)}"')
    if re.search(r'(?<!\d)(?:\+?1[ .-]?)?\(?\b\d{3}\)?[ .-]\d{3}[ .-]\d{4}\b', html.unescape(txt)): F.append(f'{u}: telephone number published')
    if lang == 'fr' and 'lang="fr-CA"' not in h[:200]: F.append(f'{u}: French page without lang fr-CA')
    for a in re.findall(r'(?:href|src)="(/[^"#?]*)', h):
        if a.endswith('/') and a not in pages: F.append(f'{u}: broken link {a}')
        elif not a.endswith('/') and a not in files: F.append(f'{u}: missing file {a}')
    for s in re.findall(r'srcset="([^"]*)"', h):
        for a in re.findall(r'(/[^ ,]+)', s):
            if a not in files: F.append(f'{u}: missing image {a}')
    for a in re.findall(r'<img [^>]*>', h):
        if 'alt=' not in a: F.append(f'{u}: img without alt')
    # Ids are unique, and every id a label, control or form field points to exists. A link to a section of a page finds it.
    hid = re.findall(r'\sid="([^"]+)"', h)
    for i in sorted(set(i for i in hid if hid.count(i) > 1)): F.append(f'{u}: duplicate id "{i}"')
    for r2 in re.findall(r'\s(?:aria-labelledby|aria-describedby|aria-controls|for)="([^"]+)"', h):
        for i in r2.split():
            if i not in hid: F.append(f'{u}: reference to missing id "{i}"')
    for a, q, i in re.findall(r'href="(/[^"#?]*)?(\?[^"#]*)?#([^"]+)"', h):
        if f' id="{i}"' not in pages.get(a or u, ''): F.append(f'{u}: link to a missing section {a or u}#{i}')
    # The five services lead the navigation, the menu and the footer of every page.
    if idx:
        five(u, 'the navigation', (re.search(r'<nav class="hd-n".*?</nav>', h, re.S) or [''])[0], lang)
        five(u, 'the menu', (re.search(r'<div class="mn" id="mn".*?<main', h, re.S) or [''])[0], lang)
        five(u, 'the footer', (re.search(r'<footer class="ft".*?</footer>', h, re.S) or [''])[0], lang)
    # No photograph twice on a page. Two lists carry a second copy of a picture for another screen width; only one of the two shows.
    ids = re.findall(r'<img src="/media/calgary/([a-z0-9]+)-\d+\.webp', re.sub(r'<div class="(?:tx-s|x-tx-v)" aria-hidden="true">.*?</div>', '', main_of(h), flags=re.S))
    dup = sorted(set(i for i in ids if ids.count(i) > 1))
    if dup: F.append(f'{u}: photograph repeated on the page {dup}')

# ── counts written in the copy match what the site holds ─────────────────────────────────────────────────────────────
NUM = {w: i for i, w in enumerate('zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen twenty'.split())}
NUM.update({w: i for i, w in enumerate('zéro un deux trois quatre cinq six sept huit neuf dix onze douze treize quatorze quinze seize dix-sept dix-huit dix-neuf vingt'.split())})
nsvc = len([u for u in pages if re.fullmatch(r'/services/[^/]+/', u)]); nind = len([u for u in pages if re.fullmatch(r'/industries/[^/]+/', u)])
HOLDS = {'services': (nsvc, len(CORE)), 'industries': (nind,), 'secteurs': (nind,), 'sectors': (nind,), 'pillars': (8,), 'piliers': (8,)}
for u, h in pages.items():
    txt = html.unescape(plain(h))
    for m in re.finditer(r'(?i)(?<![\d.])\b([1-9]\d*|[a-zé]+(?:-[a-z]+)?)\s+(?:(?:primary|production|commercial)\s+)?(services|industries|sectors|secteurs|pillars|piliers)\b', txt):
        w = m.group(1).lower(); n = int(w) if w.isdigit() else NUM.get(w); what = m.group(2).lower()
        if n is None or (what == 'services' and re.match(r' ?(?:within|en) ', txt[m.end():m.end() + 8])): continue
        if n not in HOLDS[what]: F.append(f'{u}: count "{m.group(0)}" but the site holds {" or ".join(map(str, HOLDS[what]))}')

# ── both languages: every page has its twin, and each points back ────────────────────────────────────────────────────
alt = {}
for u, h in pages.items():
    for l, href in re.findall(r'<link rel="alternate" hreflang="([a-zA-Z-]+)" href="' + re.escape(HOST) + r'([^"]*)"', h): alt.setdefault(u, {})[l] = href
    if 'noindex' not in h and u not in alt: F.append(f'{u}: no version in the other language')
for u, a in alt.items():
    for l in ('en-CA', 'fr-CA'):
        v = a.get(l)
        if not v or v not in pages: F.append(f'{u}: hreflang {l} missing or broken'); continue
        if alt.get(v, {}).get('en-CA') != a.get('en-CA') or alt.get(v, {}).get('fr-CA') != a.get('fr-CA'): F.append(f'{u}: hreflang not reciprocal with {v}')

# ── sitemap, titles, orphans ─────────────────────────────────────────────────────────────────────────────────────────
sm = open(D + '/sitemap.xml', encoding='utf8').read(); locs = re.findall(r'<loc>' + re.escape(HOST) + r'([^<]*)</loc>', sm)
for u in locs:
    if u not in pages or 'noindex' in pages[u]: F.append(f'sitemap bad: {u}')
for u, h in pages.items():
    if 'noindex' not in h and u not in locs: F.append(f'{u}: not in the sitemap')
for u in re.findall(r'<image:loc>' + re.escape(HOST) + r'([^<]*)</image:loc>', sm):
    if u not in files: F.append(f'sitemap image missing: {u}')
for v in list(titles.values()) + list(descs.values()):
    if len(v) > 1: F.append(f'duplicate title or description: {v}')
linked = set(a for h in pages.values() for a in re.findall(r'href="(/[^"#?]*)', h))
for u in pages:
    if u not in linked and u not in ('/', '/404.html', '/thanks/', '/fr/merci/'): F.append(f'no page links to {u}')

# ── opening, services page, homepage order ───────────────────────────────────────────────────────────────────────────
LIB = {x['id']: x['c'] for x in json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'library.json'), encoding='utf8'))}
LOW = {'sport', 'events'}
FIRST = ['class="cgh"', 'id="formats"', 'id="services"', 'id="films"', 'id="brief"', 'class="adx"', 'id="video"', 'id="energy"', 'class="dst"', 'class="tdm', 'id="datacentres"', 'id="industrial"', 'id="corporate"', 'id="financial"', 'class="vs"']
OPEN = {'en': ('/contact/?service=video#f', '/production-brief/', 'Commercial video production in Calgary'), 'fr': ('/fr/contact/?service=video#f', '/fr/plan-de-production/', 'Production vidéo commerciale à Calgary')}
for lang, home, hub in (('en', '/', '/services/'), ('fr', '/fr/', '/fr/services/')):
    h = pages[home]; hero = (re.search(r'<section class="cgh".*?</section>', h, re.S) or [''])[0]
    if 'cgh-rec' not in hero or 'cgh-r' not in hero: F.append(f'{home}: viewfinder or comparison control missing from the opening')
    five(home, 'the opening strip', (re.search(r'<nav class="cgh-sv".*?</nav>', hero, re.S) or [''])[0], lang)
    five(home, 'the services section', (re.search(r'<section [^>]*id="services">.*?</section>', h, re.S) or [''])[0], lang)
    five(hub, 'the services page', main_of(pages[hub]), lang)
    for a in OPEN[lang][:2]:
        if f'href="{a}"' not in hero: F.append(f'{home}: the opening has no button to {a}')
    if OPEN[lang][2].lower() not in html.unescape(plain(hero)).lower(): F.append(f'{home}: the opening does not say "{OPEN[lang][2]}"')
    m = main_of(h); pos = [m.find(k) for k in FIRST]
    if -1 in pos or pos != sorted(pos): F.append(f'{home}: homepage sections out of order {pos}')
    for sec in ('adx', 'fmx', 'vs'):
        s = re.search(r'<section class="' + sec + r'[ "].*?</section>', h, re.S)
        if not s: F.append(f'{home}: section {sec} missing'); continue
        bad = [i for i in photo_ids(s.group(0)) if LIB[i] in LOW]
        if bad: F.append(f'{home}: sport or event photograph in {sec} {bad}')

# ── enquiry: on the contact page and at the end of each core service page, with its own service chosen ───────────────
for lang, contact in (('en', '/contact/'), ('fr', '/fr/contact/')):
    for u, pre in [(contact, '')] + [(ADDR[lang][i], c[0]) for i, c in enumerate(CORE)]:
        h = pages[u]; m = re.search(r'<form [^>]*data-enq[^>]*>', h)
        if not m: F.append(f'{u}: enquiry missing'); continue
        if f'data-email="{MAIL}"' not in m.group(0): F.append(f'{u}: enquiry not addressed to {MAIL}')
        if pre and f'data-pre="{pre}"' not in m.group(0): F.append(f'{u}: enquiry does not open on {pre}')
        if re.findall(r'name="work" value="([^"]*)" data-k="(\w+)"', h)[:5] != [(html.escape(n, quote=False), c[0]) for n, c in zip(NAME[lang], CORE)]: F.append(f'{u}: enquiry lists other services')
        if f'<noscript>' not in h[m.start() - 1500:m.start()] or f'mailto:{MAIL}' not in h: F.append(f'{u}: no way to write without JavaScript')

# ── industries in their order; photographs that suit the page ────────────────────────────────────────────────────────
ORDER = ['advertising-agencies-brands', 'national-international-campaigns', 'oilfield-services', 'drilling-completions', 'oilfield-equipment-manufacturing', 'field-operations-maintenance', 'environmental-services', 'oil-and-gas', 'oil-sands', 'pipelines-midstream', 'refining-petrochemicals', 'natural-gas-lng', 'energy-utilities', 'renewable-energy', 'construction', 'infrastructure', 'engineering-epcm', 'data-centres-ai', 'industrial-manufacturing', 'mining-natural-resources']
hub = list(dict.fromkeys(re.findall(r'href="/industries/([a-z-]+)/"', main_of(pages['/industries/']))))
if hub[:len(ORDER)] != ORDER or hub[-1:] != ['fashion']: F.append(f'/industries/: order differs: {hub[:len(ORDER)]} … {hub[-1:]}')
for u, h in pages.items():
    if re.search(r'/services/(advertising-production|television-commercials|national-advertising-campaigns|commercial-cinematography|commercial-photography|creative-direction|product-commercials)/$', u):
        bad = [i for i in photo_ids(main_of(h)) if LIB[i] in LOW]
        if bad: F.append(f'{u}: sport or event photograph under an advertising headline {bad}')
for u in ['/industries/' + k + '/' for k in ORDER[2:12]] + ['/services/oilfield-energy-media/']:
    if len(photo_ids(main_of(pages[u]))) < 3: F.append(f'{u}: fewer than three photographs')

# ── every file in the folder: nothing from the source, one address, one website ──────────────────────────────────────
source = re.compile(r"""(['"])[a-z]tm[-:]|\.mjs\b|\blibrary/|PHOTO-GAPS|\bprivate\b.*\bregister\b""" + ''.join(r'|\b' + w + r'\b' for w in PRIVATE), re.I)
SAMPLE = {'name@example.com', 'nom@example.com'}  # examples shown beside the email field
for r, _, fs in os.walk(D):
    for f in fs:
        p = os.path.join(r, f); rel = '/' + os.path.relpath(p, D)
        if f.endswith(('.md', '.mjs', '.py', '.csv', '.map', '.env')) or f.startswith('.env') or f in ('package.json', 'package-lock.json', 'library.json', 'library-fr.json'): F.append(f'{rel}: source file in the published folder'); continue
        if f.endswith(('.html', '.js', '.css', '.json', '.txt', '.xml', '.webmanifest', '.svg')) or f in ('_headers', '_redirects', 'CNAME'):
            t = open(p, encoding='utf8', errors='ignore').read(); m = source.search(t.replace('America/Edmonton', ''))
            if m: F.append(f'{rel}: internal reference "{m.group(0)}"')
            for e in set(re.findall(r'[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[a-z]{2,}', t)):
                if e != MAIL and not (e in SAMPLE and re.search(r'/assets/x\.', rel)): F.append(f'{rel}: unexpected email address {e}')
if open(D + '/CNAME').read().strip() != 'calgarytopmedia.ca': F.append('CNAME is not calgarytopmedia.ca')

words = sum(len(plain(h).split()) for h in pages.values())
print(f'{len(pages)} pages, {len(locs)} in sitemap, {words} words total, {len(F)} faults'); print('\n'.join(F[:80]))
sys.exit(1 if F else 0)
