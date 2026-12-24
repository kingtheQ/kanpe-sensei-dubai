import os, re, sys, json, threading
from concurrent.futures import ThreadPoolExecutor
sys.dont_write_bytecode = True
R0 = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(R0, 'tour-src', 'tests'))
import rome_chars_sheet as R
from playwright.sync_api import sync_playwright
OUT = sys.argv[1]; part, of = int(sys.argv[2]), int(sys.argv[3]); os.makedirs(OUT, exist_ok=True)
S = json.load(open(os.path.join(R0, '.shots', 'scenes.json')))[part::of]
srv, base = R.server(); rec = {}
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    for k, n in S:
        city, v = k.split(':')
        try:
            ctx = br.new_context(viewport={'width': 390, 'height': 844}, device_scale_factor=2); ctx.add_init_script(R.INIT); pg = ctx.new_page()
            pg.route(re.compile(r'/tour/%s/index\.html(\?.*)?$' % city), R.hooked)
            pg.goto(base + '/tour/%s/index.html?check=1' % city); pg.wait_for_timeout(700)
            r = pg.evaluate("(v)=>{var T=window.__T,pl=null,any=null;Object.keys(T.PBY).forEach(function(k){any=any||T.PBY[k];if((T.PBY[k].v||[]).indexOf(v)>=0)pl=T.PBY[k]});pl=pl||any;T.startVid(pl,v,'ev');return pl.id}", v)
            pg.wait_for_timeout(1800); hit = False
            for _ in range(9):
                pg.evaluate('window.__dr.length=0'); pg.wait_for_timeout(200)
                if any(d[0] == n + '.png' for d in pg.evaluate('window.__dr')): hit = True; break
                for sel in ['.btn.go', '.btn.help', '.wchip']:
                    try: pg.click(sel, timeout=300)
                    except Exception: pass
                pg.wait_for_timeout(1300)
            info = pg.evaluate("(function(){var T=window.__T,id=T.artIdFor(T.G.scene);return {id:id,bg:id&&T.ART[id].bg,fail:Object.keys(T.ARTFAIL),vid:T.G.scene&&T.G.scene.vid,errs:window.__errs}})()")
            bx = {}
            for d in pg.evaluate('window.__dr'):
                g = d[1]; x, y, w, h = (g[4:8] if len(g) >= 8 else g[:4] if len(g) >= 4 else (g[0], g[1], d[6], d[7])); m = d[0]
                if not (m == n + '.png' or 'king' in m or 'lulu' in m): continue
                x0, y0, x1, y1 = d[4] + d[2] * x, d[5] + d[3] * y, d[4] + d[2] * (x + w), d[5] + d[3] * (y + h)
                q = bx.setdefault(m, [1e9, 1e9, -1e9, -1e9]); q[0] = min(q[0], x0, x1); q[1] = min(q[1], y0); q[2] = max(q[2], x0, x1); q[3] = max(q[3], y1)
            pg.wait_for_timeout(500)
            pg.screenshot(path=os.path.join(OUT, '%s__%s.jpg' % (city, v)), type='jpeg', quality=82)
            rec[k] = dict(n=n, hit=hit, pl=r, box={a: [round(z) for z in b] for a, b in bx.items()}, **info)
            ctx.close()
        except Exception as e: rec[k] = dict(n=n, hit=False, ex=str(e)[:300])
        print(k, n, rec[k].get('hit'), rec[k].get('box') or rec[k].get('ex'), flush=True)
    br.close()
json.dump(rec, open(os.path.join(OUT, 'rec-%d.json' % part), 'w'), ensure_ascii=False)
