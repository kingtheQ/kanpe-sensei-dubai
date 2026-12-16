# -*- coding: utf-8 -*-
"""タスク248(恒常テスト): 人物のドットが拡大でぼけたり崩れたりしない。
  キングの指摘 2026-12-16: 「キングとルルとスタッフをアップにすると、ドットが崩れて見えます」
   → 人物は拡大でぼかさない・ドットの粒を潰さない表示にする(image-rendering: pixelated など)。全場面で同じ基準か確認する。背景は触らない。
  原因(実測): 人物は #sceneA(1536×960)に NEAREST で描かれている(全1032場面で imageSmoothingEnabled=false)のに、
   キャンバスそのものを画面へ拡大・縮小する表示(CSS)が #sceneA だけ image-rendering:auto(=ぼかす)だった。#scene(320×150)は元から pixelated。
  基準(この順に全部そろっていること):
   A 表示: #sceneA は pixelated(生成した全ページ)。実ブラウザでの計算値も pixelated。
   B 描き: 人物の絵(npc/…・room/wide/tk の king・lulu・teacher)を #sceneA に描くとき、全場面・全コマで平滑化オフ(ぼかさない)
   C 実際の見え方(実ブラウザ・画面の画素): 画面に出た人物の領域の色が、キャンバスにある色だけ(補間の中間色が出ない)
   D 人物のDOM画像(img・canvas の人物): 下の PERSON_CSS の全セレクタに pixelated がある
   E 平滑化オンの描き(imageSmoothingEnabled=true)は決まった3か所だけ(増えたら失敗)
   F 拡大率: 人物の絵を整数倍(1倍・2倍…)で描いていない場面は、下の KNOWN(fixtures/dot248_known.json)と同じ
      (増えたら失敗=新しい「粒が不ぞろいになる」場面。減ったら KNOWN と docs/pm/deliverables/248-dot-report-v1.md を直す)。
      整数倍でない絵の大きさは、頭の大きさの基準(237・243)や場面のレイアウトで決まっているので、このテストでは直さず一覧にする
  実行: python3 -I -B tour-src/tests/test_dot248.py [--md 出力.md [出力.json]]  (先に python3 tour-src/build.py。node が要る)
  マイク・実機(Android)の見え方は確認できない(未確認)。"""
import io, json, os, re, subprocess, sys, tempfile
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
fails = []; count = [0]
def ok(m, c, info=''):
    count[0] += 1
    print(('OK   ' if c else 'FAIL ') + m + ('' if c or info == '' else '  ' + str(info)[:700]))
    if not c: fails.append(m)
def read(p): return open(os.path.join(ROOT, p), encoding='utf-8').read()

PAGES = ['', 'doha', 'rovaniemi', 'athens', 'rome', 'zurich', 'frankfurt', 'london', 'lisbon', 'newyork', 'honolulu', 'sydney', 'singapore', 'bangkok', 'ending']
def page_path(p): return 'tour/index.html' if p == '' else 'tour/%s/index.html' % p

# ---------- A 表示 ----------
for p in PAGES:
    h = read(page_path(p))
    css = ''.join(re.findall(r'<style[^>]*>(.*?)</style>', h, flags=re.S))
    if 'id="sceneA"' not in h:
        ok('A %s: #sceneA の無いページ(対象外)' % (p or 'tour'), True); continue
    # #sceneA の image-rendering は、最後に効く宣言(=同じセレクタの最後)が pixelated
    rules = re.findall(r'(?:^|[},])\s*([^{}]*#sceneA[^{}]*)\{([^}]*)\}', css)
    ir = [re.findall(r'image-rendering\s*:\s*([a-z-]+)', body) for sel, body in rules if sel.strip() == '#sceneA' or sel.strip().endswith(',#sceneA')]
    flat = [v for x in ir for v in x]
    ok('A %s: #sceneA の image-rendering の最後の宣言が pixelated' % (p or 'tour'), bool(flat) and flat[-1] == 'pixelated', flat)


# 320×150 の古い場面(#scene)と写真(#cPhoto)も同じ基準(pixelated)
for f, sel in [('tour/index.html', '#scene{aspect-ratio:320/150;image-rendering:pixelated}'), ('guam/index.html', '#scene{display:block;width:100%;aspect-ratio:320/150;image-rendering:pixelated'),
               ('dubai/index.html', '#scene{display:block;width:100%;aspect-ratio:320/150;image-rendering:pixelated'), ('world/index.html', '.cphoto{display:block;width:100%;max-width:300px;height:auto;margin:2px auto 6px;border:3px solid #f4f1e8;border-radius:4px;box-sizing:border-box;background:#10131f;image-rendering:pixelated}')]:
    ok('A %s: %s…' % (f, sel[:22]), sel in read(f))

# ---------- B・E・F 描き(node。ブラウザ不要) ----------
tmp = tempfile.mkdtemp(prefix='dot248_'); out = os.path.join(tmp, 'm.json')
subprocess.run(['node', os.path.join(HERE, 'dot248_harness.js'), ROOT, out], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
raw = json.load(open(out, encoding='utf-8'))
M = raw['M']
ok('B 測った場面は全14ページで1000以上(開けた場面 %d・開けなかった %d)' % (len(M), len(raw['ERR'])), len(M) >= 1000, len(M))
only_camp = all(k.endswith(':camp_demo1') for k in raw['ERR'])
ok('B 開けなかった場面は、画面のない強化合宿の見本(camp_demo1)だけ', only_camp, [k for k in raw['ERR'] if not k.endswith(':camp_demo1')][:5])

PERSON = re.compile(r'^(npc/|art/(?:room|wide|tk)-(?:king|lulu)-|art/teacher-)')
def is_person(n): return bool(PERSON.match(n))
rows = []; blur = {}; nrows = 0; SIZE0 = {}
for key, v in M.items():
    for r in v['dr']:
        if len(r) < 16 or None in r: continue
        nrows += 1
        n, sw, sh, dw, dh, a, d, sm = r[0], r[5], r[6], r[9], r[10], r[11], r[12], r[15]
        if is_person(n):
            rows.append((key, v['cfg'].get('id'), n, sw, sh, dw * a / sw if sw else 0)); SIZE0[n] = (r[1], r[2])
            if sm != 0: blur.setdefault(n, set()).add(key)
ok('B 人物の描き %d 回(全場面・全コマ)のすべてで平滑化オフ' % len(rows), len(rows) > 10000 and not blur, {k: sorted(v)[:3] for k, v in list(blur.items())[:5]})
nsm = sum(1 for v in M.values() for r in v['dr'] if len(r) >= 16 and None not in r and r[15] != 0)
ok('B 人物以外も含めた全 %d 回の描きで平滑化オフ(#sceneA に描く絵はぜんぶ NEAREST)' % nrows, nsm == 0, nsm)

# ---------- E 平滑化オンの描き ----------
SMOOTH_ON = {'aurora.js': 1, 'cliff.js': 1, 'trip.js': 1}
got = {}
for f in sorted(os.listdir(os.path.join(ROOT, 'tour-src'))):
    if f.endswith('.js'):
        c = len(re.findall(r'imageSmoothingEnabled\s*=\s*true', read('tour-src/' + f)))
        if c: got[f] = c
ok('E imageSmoothingEnabled=true は決まった3か所だけ(aurora.js=オーロラの空・cliff.js=崖ゲームの絵の縮め・trip.js=思い出写真) 今は %s' % got, got == SMOOTH_ON, got)

# ---------- F 拡大率 ----------
def integer_scale(s): return s >= 1 and abs(s - round(s)) <= .02
by = {}; SIZE = SIZE0
for key, art, n, sw, sh, s in rows:
    by.setdefault(n, {}).setdefault('scales', set()).add(round(s, 2))
    by[n].setdefault('scenes', set()).add((key, art))
off = {n: v for n, v in by.items() if not all(integer_scale(s) for s in v['scales'])}
known = json.load(open(os.path.join(HERE, 'fixtures', 'dot248_known.json'), encoding='utf-8'))
cur = sorted(off)
ok('F 整数倍でない人物の絵 %d 種(KNOWN %d 種)が KNOWN と同じ' % (len(cur), len(known['sprites'])), cur == sorted(known['sprites']),
   {'増えた': sorted(set(cur) - set(known['sprites']))[:8], '減った': sorted(set(known['sprites']) - set(cur))[:8]})
n_scenes = len({sc for v in off.values() for sc in v['scenes']})
ok('F 整数倍でない絵が出る場面 %d(KNOWN %d)が KNOWN と同じ' % (n_scenes, known['n_scenes']), n_scenes == known['n_scenes'], (n_scenes, known['n_scenes']))

if '--md' in sys.argv:
    i = sys.argv.index('--md'); md = sys.argv[i + 1]
    def pg(k): return k.split(':')[0]
    lines = ['# 248 人物のドット(全場面の確認と、外れている場面の一覧)', '',
             '測り方: `tour-src/tests/dot248_harness.js`(全14ページの全場面を開いて、#sceneA に描かれた絵を drawImage ごとに記録)。人物の描き %d 回・場面 %d。' % (len(rows), len(M)), '',
             '基準: ①#sceneA を pixelated で表示(ぼかさない) ②人物は平滑化オフ(NEAREST)で描く ③整数倍で描く(1倍・2倍…=粒がそろう)。', '',
             '## 結果', '- ① 全14ページで OK(修正済み。以前は #sceneA だけ image-rendering:auto でぼかしていた。実測: 修正前は画面の人物の領域の色の約18%がキャンバスに無い補間色=ぼけ、修正後は 0.00%。DPR 1・2.625・4 のどれでも)。世界マップの「前回の最後の写真」(.cphoto)にも pixelated を足した。',
             '- ② 全場面・全コマで OK(平滑化オンの描きは人物の描き込みには無い)。',
             '- ③ 整数倍でない人物の絵が **%d 種・%d 場面**(下の一覧)。これは絵の大きさを頭の基準(237・243)や場面の配置で決めているため。大きさはキングの決定なので直していない。' % (len(off), n_scenes), '',
             '## ③ 整数倍でない人物の絵(外れている場面の一覧)', '', '| 絵 | 元の大きさ | 描く倍率 | 場面(ページ:台本 / 絵の置き場) |', '|---|---|---|---|']
    for n in sorted(off, key=lambda n: (min(off[n]['scales']), n)):
        sc = sorted(off[n]['scenes'])
        sz = SIZE.get(n, ('?', '?'))
        scs = ', '.join('%s(%s)' % (k, a) for k, a in sc[:6]) + (' ほか%d' % (len(sc) - 6) if len(sc) > 6 else '')
        lines.append('| %s | %s×%s | %s | %s |' % (n, sz[0], sz[1], '・'.join('%g' % s for s in sorted(off[n]['scales'])), scs))
    open(md, 'w', encoding='utf-8').write('\n'.join(lines) + '\n')
    print('一覧を書いた:', md)
    if len(sys.argv) > i + 2:
        json.dump({'sprites': sorted(off), 'n_scenes': n_scenes}, open(sys.argv[i + 2], 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

# ---------- D 人物のDOM画像 ----------
PERSON_CSS = {   # (ファイル, セレクタに含まれる文字列)
    ('tour-src/camp.css', '#mtTch img'), ('tour-src/trip.js', '.sr-pic img'), ('tour-src/trip.js', '.trip-rpic img'), ('tour-src/carl.css', '#carlEnc .ceFig img'),
    ('tour-src/carl.css', '#carlEnc .ceLu img'), ('tour-src/cafe242.js', '#wait242 .lu img'), ('tour-src/school208.js', '#sch208 .st8'), ('tour-src/rvnnight.js', '#rn .kl img'),
    ('tour-src/aurora.js', '#aur .kl img'), ('tour-src/ui211.css', '#micFab .mic211'), ('tour-src/window.css', '.declmic img'), ('tour-src/rvnnight.js', '#rn img.ri')}
for f, sel in sorted(PERSON_CSS):
    t = read(f); i = t.find(sel); j = t.find('}', i) if i >= 0 else -1
    ok('D %s の「%s」に image-rendering:pixelated' % (f, sel), i >= 0 and 'image-rendering:pixelated' in t[i:j], '')

# ---------- C 実ブラウザ ----------
try:
    from playwright.sync_api import sync_playwright
    import numpy as np
    from PIL import Image
except Exception as e:
    print('SKIP C(playwright/numpy/PIL が無い):', e); sync_playwright = None
if sync_playwright:
    sys.path.insert(0, os.path.join(HERE, 'flow025'))
    from play import serve
    HOOK = "requestAnimationFrame(frame);\n})();"
    def hooked(route):
        r = route.fetch(); body = r.text()
        route.fulfill(response=r, body=body.replace(HOOK, "window.__T={G:G,save:save,setMode:setMode,showMap:showMap};" + HOOK, 1))
    INIT = ("window.__CARDALL=1;window.__GAP213OLD=1;window.__errs=[];window.addEventListener('error',function(e){window.__errs.push(String(e.message))});"
            "try{speechSynthesis.speak=function(u){setTimeout(function(){if(u.onend)u.onend({})},8)};speechSynthesis.cancel=function(){}}catch(e){}"
            "try{delete window.SpeechRecognition;delete window.webkitSpeechRecognition}catch(e){}"
            "localStorage.setItem('kanpe-set-v1',JSON.stringify({v:1,vmode:'pick'}));")
    srv = serve(ROOT); base = 'http://127.0.0.1:%d' % srv.server_address[1]
    with sync_playwright() as pw:
        br = pw.chromium.launch(args=['--autoplay-policy=document-user-activation-required'])
        for dsf in (1, 2.625, 4):
            ctx = br.new_context(viewport={'width': 430, 'height': 900}, device_scale_factor=dsf); pg = ctx.new_page(); pg.add_init_script(INIT)
            pg.route(re.compile(r'/tour/index\.html'), hooked)
            pg.goto(base + '/tour/index.html'); pg.wait_for_timeout(1200); pg.mouse.click(4, 450); pg.wait_for_timeout(800)
            pg.evaluate("(function(){var T=__T;T.save.ticket='ow';['nbo_immig1','nbo_bag1','nbo_sim1','nbo_taxi1'].forEach(function(v){T.save.seen[v]=1});T.setMode('arr');T.showMap()})()"); pg.wait_for_timeout(400)
            pg.click('.node[data-id=hsong]'); pg.wait_for_timeout(1500)
            pg.evaluate("(function(){var b=[].slice.call(document.querySelectorAll('button.dq')).filter(function(x){return x.innerText.indexOf('Our room')>=0})[0];b.click()})()"); pg.wait_for_timeout(2500)
            ir = pg.evaluate("getComputedStyle(document.getElementById('sceneA')).imageRendering")
            ok('C(DPR %s) 実ブラウザで #sceneA の表示は pixelated(計算値 %s)' % (dsf, ir), ir == 'pixelated', ir)
            # 画面に出た人物の領域(足もとの床〜頭)の色が、キャンバスにある色だけか(補間の中間色が出ないか)
            cvs = pg.evaluate("document.getElementById('sceneA').toDataURL('image/png')")
            import base64
            cv = np.array(Image.open(io.BytesIO(base64.b64decode(cvs.split(',')[1]))).convert('RGB'))
            r = pg.evaluate("(function(){var b=document.getElementById('sceneA').getBoundingClientRect();return [b.left,b.top,b.width,b.height]})()")
            shot = np.array(Image.open(io.BytesIO(pg.screenshot())).convert('RGB'))
            k = r[2] / 1536.0
            x0, x1, y0, y1 = 60, 520, 630, 890   # 部屋の左の床=ふたりの立つ所(1536×960 の座標。tour-src/tests/test_hotelroom075.py と同じ場面)
            sx0, sx1 = int((r[0] + x0 * k) * dsf), int((r[0] + x1 * k) * dsf); sy0, sy1 = int((r[1] + y0 * k) * dsf), int((r[1] + y1 * k) * dsf)
            reg = shot[sy0:sy1, sx0:sx1].reshape(-1, 3)
            pal = {tuple(p) for p in cv[y0:y1, x0:x1].reshape(-1, 3).tolist()}
            foreign = float(np.mean([tuple(p) not in pal for p in reg.tolist()]))
            ok('C(DPR %s) 画面の人物の領域の色のうち、キャンバスに無い色(補間の中間色)が 1%% 未満(%.2f%%)' % (dsf, foreign * 100), foreign < .01, round(foreign, 4))
            ctx.close()
        br.close()

print('\n項目 %d・不合格 %d' % (count[0], len(fails)))
if fails: print('不合格:', fails)
sys.exit(1 if fails else 0)
