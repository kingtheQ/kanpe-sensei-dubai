# 167: カールの絵(1024x1024 JPG・16px=1ドット)を、ドット1つ=1px に読み直し、背景(縁からつながる明るい地)を透明にして 4倍で保存
import sys, statistics
from PIL import Image
src, dst = sys.argv[1], sys.argv[2]
im = Image.open(src).convert('RGB'); W = 64; C = 1024 // W
px = im.load()
nat = Image.new('RGBA', (W, W)); q = nat.load()
for gy in range(W):
    for gx in range(W):
        xs = range(gx*C+4, gx*C+C-4); ys = range(gy*C+4, gy*C+C-4)
        vals = [px[x, y] for y in ys for x in xs]
        q[gx, gy] = tuple(int(statistics.median(v[i] for v in vals)) for i in range(3)) + (255,)
def bgish(c): return min(c[:3]) > 205 and max(c[:3]) - min(c[:3]) < 30
seen = set(); st = [(x, y) for x in range(W) for y in (0, W-1)] + [(x, y) for y in range(W) for x in (0, W-1)]
while st:
    x, y = st.pop()
    if (x, y) in seen or not (0 <= x < W and 0 <= y < W): continue
    seen.add((x, y))
    if not bgish(q[x, y]): continue
    q[x, y] = (0, 0, 0, 0)
    st += [(x+1, y), (x-1, y), (x, y+1), (x, y-1)]
nat.resize((W*4, W*4), Image.NEAREST).save(dst, optimize=True)
