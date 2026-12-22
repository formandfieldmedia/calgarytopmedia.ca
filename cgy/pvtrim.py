# Trim a relative preview (from relpreview.py) for publishing: two WebP widths per image (≤640 and the largest ≤1600),
# delete media no page references, and describe the preview for search inside Claude.
import os,re,sys
D=sys.argv[1]; used=set()
def pick(ss):
  c=[(int(w),u) for u,w in re.findall(r'(\S+) (\d+)w',ss)]
  if not c: return ss
  ok=sorted(x for x in c if x[0]<=1600) or [min(c)]; keep={ok[-1]}
  for cap in (640,):  # the preview host keeps at most 512 files, so the preview carries two widths: 640 and the largest up to 1600
    mid=[x for x in ok if x[0]<=cap]
    if mid: keep.add(mid[-1])
  return ', '.join(f'{u} {w}w' for w,u in sorted(keep))
for r,_,fs in os.walk(D):
  for f in fs:
    if not f.endswith('.html'): continue
    p=os.path.join(r,f); h=open(p,encoding='utf8').read()
    h=re.sub(r'(data-)?srcset="([^"]*)"',lambda m:(m.group(1) or '')+'srcset="'+pick(m.group(2))+'"',h)
    # the <img> fallback points at the largest file the trimmed srcset kept, so no other width is needed
    def fb(m):
      blk=m.group(0); ss=re.search(r'srcset="([^"]*)"',blk)
      if not ss: return blk
      top=ss.group(1).split(', ')[-1].split(' ')[0]
      return re.sub(r'(<img [^>]*?(?:data-)?src=")[^"]*(")',lambda k:k.group(1)+top+k.group(2),blk)
    h=re.sub(r'<picture>.*?</picture>',fb,h,flags=re.S)
    for u in [x.strip().split(' ')[0] for v in re.findall(r'(?:srcset|src)="([^"]+)"',h) for x in v.split(',')]+re.findall(r'url\(([^)]+\.webp)\)',h):
      used.add(os.path.normpath(os.path.join(r,u)))
    if os.path.relpath(p,D)=='index.html' and 'claude:search' not in h:
      h=h.replace('</title>','</title>\n<meta name="claude:search" content="Working preview of the Vancouver Top Media website, a multidisciplinary commercial media production company in Vancouver and British Columbia, in English and French.">',1)
    open(p,'w',encoding='utf8').write(h)
gone=0
for r,_,fs in os.walk(os.path.join(D,'media')):
  for f in fs:
    p=os.path.normpath(os.path.join(r,f))
    if p not in used: os.remove(p); gone+=1
n=sum(len(fs) for _,_,fs in os.walk(D)); m=sum(len(fs) for _,_,fs in os.walk(os.path.join(D,'media')))
print(f'{D}: {n} files ({m} media), removed {gone}')
