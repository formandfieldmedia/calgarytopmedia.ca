import os,re,json,sys,html,base64
# Other brand and city names the site must never mention (kept encoded so the source itself does not list them).
OTHER=base64.b64decode('Q2FuYWRhIFRvcCBNZWRpYXxXaW5uaXBlZ3xUb3JvbnRvfEdUQXxWYW5jb3V2ZXJ8RWRtb250b258Y2FuYWRhdG9wbWVkaWF8d2lubmlwZWd0b3BtZWRpYXx0b3JvbnRvdG9wbWVkaWF8dmFuY291dmVydG9wbWVkaWF8ZWRtb250b250b3BtZWRpYQ==').decode()
D=sys.argv[1]; F=[];T={};Dd={};pages={}
for r,_,fs in os.walk(D):
  for f in fs:
    if f.endswith('.html'): p=os.path.join(r,f); pages['/'+os.path.relpath(p,D).replace('index.html','')]=open(p,encoding='utf8').read()
files=set('/'+os.path.relpath(os.path.join(r,f),D) for r,_,fs in os.walk(D) for f in fs)
disc=re.compile(r'(illustrative|not our photography|stock photograph\w*|photo credits?|crédits? photo|photographe :|photo by|photo:|courtesy of|avec l’aimable autorisation|photographie illustrative|not client work|not our (?:work|photography)|pas de mandats? clients?|visual reference|référence visuelle|concept imagery|imagerie conceptuelle|concept visuali[sz]ation|visualisation conceptuelle|sample project|projet type|mock campaign|placeholder|stock photo\w*|not taken at this location|library photograph\w*)',re.I)  # zero-regression + photography presentation directives, 22 Dec 2026
ban=re.compile(r'\b(?<!sales@)(small|smaller|smallest|petite?s?|'+OTHER+r'|1,000\+|10,000\+|lorem|drone|aerial|LiDAR|headquartered|based in|TODO|TBD|boutique|freelanc\w*|calagary|APEGA)\b',re.I)
for u,h in pages.items():
  t=re.search(r'<title>(.*?)</title>',h).group(1); d=re.search(r'name="description" content="([^"]*)"',h).group(1)
  idx='noindex' not in h
  if idx: T.setdefault(t,[]).append(u); Dd.setdefault(d,[]).append(u)
  if idx and not re.search(r'rel="canonical" href="https://calgarytopmedia\.ca'+re.escape(u)+'"',h): F.append(f'{u}: canonical')
  if len(re.findall(r'<h1[ >]',h))!=1: F.append(f'{u}: h1 count')
  if idx and not (25<=len(html.unescape(t))<=70): F.append(f'{u}: title length {len(html.unescape(t))}')
  if idx and not (70<=len(html.unescape(d))<=165): F.append(f'{u}: description length {len(html.unescape(d))}')
  for m in re.findall(r'<script type="application/ld\+json">(.*?)</script>',h,re.S):
    try: json.loads(m)
    except Exception as e: F.append(f'{u}: bad JSON-LD {e}')
  txt=re.sub(r'<[^>]+>',' ',re.sub(r'<script.*?</script>|<style.*?</style>','',h,flags=re.S))
  for m in ban.finditer(txt): F.append(f'{u}: banned "{m.group(0)}"')
  for m in disc.finditer(txt): F.append(f'{u}: disclaimer "{m.group(0)}" (no public photography disclaimers)')
  for a in re.findall(r'(?:href|src)="(/[^"#?]*)',h):
    if a.endswith('/') and a not in pages: F.append(f'{u}: broken link {a}')
    elif not a.endswith('/') and a not in files: F.append(f'{u}: missing file {a}')
  for s in re.findall(r'srcset="([^"]*)"',h):
    for a in re.findall(r'(/[^ ,]+)',s):
      if a not in files: F.append(f'{u}: missing image {a}')
  for a in re.findall(r'<img [^>]*>',h):
    if 'alt=' not in a: F.append(f'{u}: img without alt')
  # Element ids must be unique, and every id a label, control or form field points to must exist.
  hid=re.findall(r'\sid="([^"]+)"',h)
  for i in sorted(set(i for i in hid if hid.count(i)>1)): F.append(f'{u}: duplicate id "{i}"')
  for r2 in re.findall(r'\s(?:aria-labelledby|aria-describedby|aria-controls|for)="([^"]+)"',h):
    for i in r2.split():
      if i not in hid: F.append(f'{u}: reference to missing id "{i}"')
# Counts written in the copy must match what the site holds (release control: no stale or inherited numbers).
NUM={w:i for i,w in enumerate('zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen twenty'.split())}
NUM.update({w:i for i,w in enumerate('zéro un deux trois quatre cinq six sept huit neuf dix onze douze treize quatorze quinze seize dix-sept dix-huit dix-neuf vingt'.split())})
nsvc=len([u for u in pages if re.fullmatch(r'/services/[^/]+/',u)]); nind=len([u for u in pages if re.fullmatch(r'/industries/[^/]+/',u)])
ACT={'services':nsvc,'industries':nind,'industry':nind,'secteurs':nind,'sectors':nind,'pillars':8,'piliers':8}
for u,h in pages.items():
  txt=html.unescape(re.sub(r'<[^>]+>',' ',re.sub(r'<script.*?</script>','',h,flags=re.S)))
  for m in re.finditer(r'(?i)(?<![\d.])\b([1-9]\d*|[a-zé]+(?:-[a-z]+)?)\s+(?:(?:primary|production|commercial)\s+)?(services|industries|sectors|secteurs|pillars|piliers)\b',txt):
    w=m.group(1).lower(); n=int(w) if w.isdigit() else NUM.get(w)
    if n is None: continue
    if m.group(2).lower() in('services',) and n<10 and re.search(r'within|en ',txt[m.end():m.end()+8]): continue
    exp=ACT[m.group(2).lower()]
    if n!=exp and not (m.group(2).lower()=='services' and re.search(r'(?:services within|services en) ',txt[m.start():m.end()+12])): F.append(f'{u}: count "{m.group(0)}" but the site holds {exp}')
  main=re.search(r'<main id="main">(.*)</main>',h,re.S); main=main.group(1) if main else ''
  main=re.sub(r'<div class="tx-s" aria-hidden="true">.*?</div>','',main,flags=re.S)  # index lists carry a second, desktop-only copy of each thumbnail
  ids=re.findall(r'<img src="/media/calgary/([a-z0-9]+)-\d+\.webp',main)
  dup=sorted(set(i for i in ids if ids.count(i)>1))
  if dup: F.append(f'{u}: photograph repeated on the page {dup}')
  if re.search(r'(?<!\d)(?:\+?1[ .-]?)?\(?\b\d{3}\)?[ .-]\d{3}[ .-]\d{4}\b',txt): F.append(f'{u}: telephone number published')
  if u.startswith('/fr/') and 'lang="fr-CA"' not in h[:200]: F.append(f'{u}: French page without lang fr-CA')
# Every hreflang alternate must point back.
alt={}
for u,h in pages.items():
  for l,href in re.findall(r'<link rel="alternate" hreflang="([a-zA-Z-]+)" href="https://calgarytopmedia\.ca([^"]*)"',h): alt.setdefault(u,{})[l]=href
for u,a in alt.items():
  for l in('en-CA','fr-CA'):
    v=a.get(l)
    if not v or v not in pages: F.append(f'{u}: hreflang {l} missing or broken'); continue
    if alt.get(v,{}).get('en-CA')!=a.get('en-CA') or alt.get(v,{}).get('fr-CA')!=a.get('fr-CA'): F.append(f'{u}: hreflang not reciprocal with {v}')
# Shipped data files carry no banned names either (search indexes, llms.txt, scripts).
for r,_,fs in os.walk(D):
  for f in fs:
    if f.endswith(('.json','.txt','.js','.xml')):
      t2=open(os.path.join(r,f),encoding='utf8',errors='ignore').read().replace('America/Edmonton','')
      for m in re.finditer(r'(?i)\b(?<!sales@)('+OTHER+r')\b',t2): F.append(f'{os.path.relpath(os.path.join(r,f),D)}: banned "{m.group(0)}"')
for u in re.findall(r'<image:loc>https://calgarytopmedia\.ca([^<]*)</image:loc>',open(D+'/sitemap.xml').read()):
  if u not in files: F.append(f'sitemap image missing: {u}')
for k,v in list(T.items())+list(Dd.items()):
  if len(v)>1: F.append(f'duplicate title/description: {v}')
linked=set(a for h in pages.values() for a in re.findall(r'href="(/[^"#?]*)"',h))
for u in pages:
  if u not in linked and u not in('/','/404.html','/thanks/'): F.append(f'orphan: {u}')
sm=open(D+'/sitemap.xml').read(); locs=re.findall(r'<loc>https://calgarytopmedia\.ca([^<]*)</loc>',sm)
for u in locs:
  if u not in pages or 'noindex' in pages[u]: F.append(f'sitemap bad: {u}')
# Commercial priority framework (commercial-priority.mjs): what the visitor sees first, and in what order.
LIBC={x['id']:x['c'] for x in json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','library.json')))}
pid=lambda h: [m for m in dict.fromkeys(re.findall(r'/media/calgary/([a-z]\d{3,5})-\d+\.webp',h))]
LOW={'sport','events'}
for home in ('/','/fr/'):
  h=pages[home]; hm=re.search(r'<section class="cgh".*?</section>',h,re.S)
  if not hm: F.append(f'{home}: Calgary head office / field hero missing'); continue
  hero=hm.group(0)
  # Calgary hero (creative directive, 22 Dec 2026): a film viewfinder over head office and field; advertising leads its service list
  if 'cgh-rec' not in hero or 'cgh-r' not in hero: F.append(f'{home}: hero viewfinder or comparison control missing')
  sv=re.findall(r'<nav class="cgh-sv".*?href="([^"]+)"',hero,re.S)
  if not sv or not re.search(r'/(services/advertising-production|fr/services/production-publicitaire)/$',sv[0]): F.append(f'{home}: advertising does not lead the hero service list')
  after=h[hm.end():hm.end()+400]
  if '<section class="adx"' not in after: F.append(f'{home}: advertising showcase does not follow the hero')
  for sec in ('adx','fmx','vs'):
    m=re.search(r'<section class="'+sec+r'[ "].*?</section>',h,re.S)
    if not m: F.append(f'{home}: showcase {sec} missing'); continue
    bad=[i for i in pid(m.group(0)) if LIBC[i] in LOW]
    if bad: F.append(f'{home}: sport or event photograph in the {sec} showcase {bad}')
  if re.search(r'professional-sports|sport-professionnel',hero): F.append(f'{home}: sport linked from the first screen')
hub=[x for x in dict.fromkeys(re.findall(r'href="/industries/([a-z-]+)/"',pages['/industries/']))]
if hub[:1]!=['advertising-agencies-brands'] or hub[-1:]!=['fashion']: F.append(f'/industries/: advertising must lead and fashion must close ({hub[:1]} … {hub[-1:]})')
if 'professional-sports' in hub and hub.index('professional-sports')<17: F.append('/industries/: professional sports placed above its rank')
for u,h in pages.items():
  if re.search(r'/services/(advertising-production|television-commercials|national-advertising-campaigns|streaming-commercials|digital-advertising-campaigns|commercial-cinematography|commercial-photography|creative-direction|product-advertising)/$',u):
    bad=[i for i in pid(h.split('<main',1)[1]) if LIBC[i] in LOW]
    if bad: F.append(f'{u}: sport or event photograph under an advertising headline {bad}')
# Deployed-files standard: no internal identifiers, other brands or development files anywhere in the deployed folder.
intern=re.compile(r"""(['"])(ctm|wtm|vtm|ttm)[-:]|(?<!sales@)canada ?top ?media|(?<!sales@)canadatopmedia|winnipeg|vancouver ?top ?media|vancouvertopmedia|toronto ?top ?media|torontotopmedia|formandfield|commercial-priority|\.mjs\b""",re.I)
for r,_,fs in os.walk(D):
  for f in fs:
    p=os.path.join(r,f); rel='/'+os.path.relpath(p,D)
    if f.endswith(('.md','.mjs','.py','.csv','.map','.env')) or f.startswith('.env') or f in ('package.json','package-lock.json','library.json','library-fr.json','library-excluded.json'): F.append(f'{rel}: development file in the deployed folder'); continue
    if f.endswith(('.html','.js','.css','.json','.txt','.xml','.webmanifest','.svg')) or f in ('_headers','_redirects','CNAME'):
      t3=open(p,encoding='utf8',errors='ignore').read(); m=intern.search(t3)
      if m: F.append(f'{rel}: internal reference "{m.group(0)}"')
      for e in set(re.findall(r'[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[a-z]{2,}',t3)):
        if e!='sales@canadatopmedia.ca': F.append(f'{rel}: unexpected email address {e}')
if open(D+'/CNAME').read().strip()!='calgarytopmedia.ca': F.append('CNAME is not calgarytopmedia.ca')
# Calgary hierarchy (directive 2, section 03): the industry hub runs in the 27-category order, video and advertising lead the
# homepage, and the oilfield, oil and gas and energy section comes before construction, engineering, data centres and industry.
ORDER=['advertising-agencies-brands','national-international-campaigns','oilfield-services','drilling-completions','oilfield-equipment-manufacturing','field-operations-maintenance','environmental-services','oil-and-gas','oil-sands','pipelines-midstream','refining-petrochemicals','natural-gas-lng','energy-utilities','renewable-energy','construction','infrastructure','engineering-epcm','data-centres-ai','industrial-manufacturing','mining-natural-resources']
hubl=[x for x in dict.fromkeys(re.findall(r'href="/industries/([a-z-]+)/"',pages['/industries/'].split('<main',1)[1]))]
if hubl[:len(ORDER)]!=ORDER: F.append(f'/industries/: leading order differs from the Calgary hierarchy: {hubl[:len(ORDER)]}')
for home in ('/','/fr/'):
  h=pages[home].split('<main',1)[1]; pos=[h.find(k) for k in ('class="adx"','id="video"','id="energy"','class="dst"','class="tdm','id="datacentres"','id="industrial"','id="corporate"','id="financial"','class="vs"')]
  if -1 in pos or pos!=sorted(pos): F.append(f'{home}: homepage sections out of the hierarchy order {pos}')
# Flagship oilfield and oil and gas pages always carry photographs, never only typographic panels.
for u in ['/industries/'+k+'/' for k in ORDER[2:12]]+['/services/oilfield-energy-media/']:
  m=pages[u].split('<main',1)[1]
  if len(set(pid(m)))<3: F.append(f'{u}: fewer than three photographs on a flagship oilfield page')
words=sum(len(re.sub(r'<[^>]+>',' ',re.sub(r'<script.*?</script>','',h,flags=re.S)).split()) for h in pages.values())
print(f'{len(pages)} pages, {len(locs)} in sitemap, {words} words total, {len(F)} faults'); print('\n'.join(F[:80]))
