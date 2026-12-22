# Builds the two-line wordmark (Inter Bold outlines) used by the generator: logo.json {vb, d, red}.
import json, sys, re
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen
F = TTFont('/usr/share/fonts/opentype/inter/Inter-Bold.otf'); GS = F.getGlyphSet(); CM = F.getBestCmap()
def line(text, y0, track):
    pen = SVGPathPen(GS); x = 0; last = 0
    for ch in text:
        g = GS[CM[ord(ch)]]
        if ch != ' ':
            g.draw(TransformPen(pen, (1, 0, 0, -1, x, y0)))
        last = x + g.width; x += g.width + track
    return pen.getCommands(), last
def build(l1, l2, track, gap):
    d1, w1 = line(l1, 0, track); d2, w2 = line(l2, gap, track)
    return d1 + d2, w1, w2
if __name__ == '__main__':
    l1, l2, track, gap, out = sys.argv[1], sys.argv[2], float(sys.argv[3]), float(sys.argv[4]), sys.argv[5]
    d, w1, w2 = build(l1, l2, track, gap)
    bp = BoundsPen(GS)
    # red dot after line 2, sized and placed as in the network wordmark
    r = 224; cx = w2 + 322; cy = gap - 223
    red = f'M{cx - r:.0f} {cy:.0f}a{r} {r} 0 1 0 {2*r} 0a{r} {r} 0 1 0 {-2*r} 0z'
    W = max(w1, cx + r) + 30
    json.dump({'vb': f'-10 -1510 {W:.0f} {gap + 1530:.0f}', 'd': d, 'red': red}, open(out, 'w'))
    print(out, W, w1, w2)
