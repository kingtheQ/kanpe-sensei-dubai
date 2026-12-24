# -*- coding: utf-8 -*-
"""2026-12-24 借り絵だった3人(シャワーのおじさん・犬の散歩の女性・ジュエルの滝の旅行者)の専用の絵の恒常テスト(ヘッドレス・390px幅)。
使い方: python3 tour-src/tests/test_borrowed1224.py [写真を置くフォルダ]   (フォルダを渡すと 390px 幅の写真を PNG で置く。渡さなければ1枚にまとめて SHEET64 で出す)
絵は実際に #sceneA へ描かれた四角(drawImage)で測る。実機(Android)での見え方は、ここでは分からない(未確認)。"""
import base64, io, os, re, sys
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.dirname(HERE))
from zurfra1217_lib import serve, INIT, HOOK, box
from playwright.sync_api import sync_playwright
from PIL import Image
import numpy as np
import data, speaker_gender as SG
OUT = sys.argv[1] if len(sys.argv) > 1 else None
if OUT: os.makedirs(OUT, exist_ok=True)
bad = []; SH = []
def chk(n, ok, v=''):
    print(('OK  ' if ok else 'NG  ') + n, v if v != '' else '', flush=True)
    if not ok: bad.append(n)
NPC = os.path.join(ROOT, 'tour/assets/art/npc/')
# 場面 → (都市, 話者, 性別, 絵, 届いたままの寸法, 前に借りていた絵)
T = {'hnl_x_shower': ('honolulu', 'h_uncle', 'm', 'n1224h158-hnl-uncle-front', (239, 320), 't-backpacker-front'),
     'hnl_x_beach_breakfast': ('honolulu', 'h_walker', 'f', 'n1224h154-hnl-dog-walker-front', (254, 320), 't-woman-hijab-front'),
     'sin_x_apt_vortex': ('singapore', 'sg_cust', 'm', 'n1224h149-sin-jewel-traveler-front', (165, 320), 'n153h56-cust')}
TABLE = 1306      # 朝ごはんの背景のテーブルの右の端(x)
D = dict((x['id'], x) for x in data.D)
chk('1 絵3枚は届いたままの寸法', all(Image.open(NPC + r[3] + '.png').size == r[4] for r in T.values()))
chk('2 借りていた絵のファイルは残っている(ほかの場面で使う)', all(os.path.exists(NPC + r[5] + '.png') for r in T.values()))
chk('3 話者・声の性別は前のまま', all(D[v]['sp'] == r[1] and SG.gender_of(r[0][:3].replace('hon', 'hnl') + ':' + r[1])[0] == r[2] == SG.SPRITE_GENDER[r[3]][0] for v, r in T.items()))
EXPOSE = "window.__T={G:G,PBY:PBY,startVid:startVid,DLG:DLG,ART:ART,ARTFAIL:ARTFAIL,artIdFor:artIdFor,spk:function(k){speaker=k?SP[k]:null;spX=0;spSay=!!k}};"
START = "(v)=>{var T=__T,pl=null,k;for(k in T.PBY)if(T.PBY[k].v&&T.PBY[k].v.indexOf(v)>=0){pl=T.PBY[k];break}T.G.evCont=null;T.G.phase='idle';T.startVid(pl,v,'ev');return !!pl}"
srv, base = serve()
def page(br, city):
    ctx = br.new_context(viewport={'width': 390, 'height': 844}); ctx.add_init_script(INIT); pg = ctx.new_page(); pg.errs = []
    pg.on('pageerror', lambda e: pg.errs.append(str(e)[:200])); pg.route(re.compile(r'https?://(?!127\.0\.0\.1).*'), lambda r: r.abort())
    def hk(route):
        x = route.fetch(); t = x.text(); i = t.rindex(HOOK); route.fulfill(response=x, body=t[:i] + EXPOSE + t[i:])
    pg.route(re.compile(r'.*127\.0\.0\.1.*/index\.html.*'), hk)
    pg.goto(base + '/tour/%s/index.html?ev=all&fr=quiet&mr=0' % city); pg.wait_for_function('!!window.__T'); pg.wait_for_timeout(500); pg.mouse.click(4, 375)
    pg.evaluate("()=>{document.querySelectorAll('.trip-ov,.sr-ov').forEach(function(o){o.remove()})}"); return pg
def frame(pg, ms=1600):      # 息の動きの止まったコマ(1枚で描く drawImage)の、絵ごとの最後の四角
    pg.evaluate("window.__dr=[]"); pg.wait_for_timeout(ms); o = {}
    for d in pg.evaluate("window.__dr"):
        if len(d[1]) == 4: o[d[0].replace('.png', '')] = [round(x, 1) for x in box(d)]
    return o
def cut(a, b): return max(0, min(a[0] + a[2], b[0] + b[2]) - max(a[0], b[0]))
def shot(pg, n):
    b = pg.screenshot(); SH.append((n, Image.open(io.BytesIO(b)).convert('RGB')))
    if OUT: open(os.path.join(OUT, n + '-390.png'), 'wb').write(b)
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    for city in ('honolulu', 'singapore'):
        pg = page(br, city)
        for v, (c, sp, g, n, size, old) in T.items():
            if c != city: continue
            chk(v + ' を開ける', pg.evaluate(START, v)); pg.wait_for_timeout(1300); pg.evaluate("()=>{var b=document.querySelector('.btn.go');if(b)b.click()}"); pg.wait_for_timeout(300)
            pg.evaluate("(k)=>{__T.G.scene.artT0=-100;__T.spk(k)}", sp); pg.wait_for_timeout(400); f = frame(pg)
            K = [f[k] for k in f if k in ('tk-king-back', 'honolulu-king-shower')]; L = f.get('tk-lulu-back'); q = f.get(n); print('    ', v, f)
            chk(v + ' キング・ルル・相手の3人が描かれている(借り絵は出ない)', bool(K and L and q) and old not in f, sorted(f))
            if not (K and L and q): continue
            K = K[0]; r = q[3] / K[3]
            chk(v + ' キング298px・足もと905。相手は約320px(±12)=0.9〜1.15倍・縦横の比は絵のまま', K[3] == 298 and abs(K[1] + K[3] - 905) < 1 and abs(q[3] - 320) <= 12 and .9 <= r <= 1.15 and abs(q[2] / q[3] - size[0] / size[1]) < .006, (q[3], round(r, 3)))
            chk(v + ' 足もとはふたりの60px奥の床(845)・画面からはみ出さない', abs(q[1] + q[3] - 845) < 1 and q[0] >= 0 and q[0] + q[2] <= 1536, q)
            chk(v + ' キング・ルルと重ならない(四角どうし0px)', cut(q, K) == 0 and cut(q, L) == 0, (cut(q, K), cut(q, L)))
            if v == 'hnl_x_beach_breakfast':
                a = np.array(Image.open(NPC + n + '.png').convert('RGBA'))[..., 3] > 127; z = q[2] / size[0]; feet = np.where(a[-40:].any(0))[0]; allx = np.where(a[int(size[1] * .63):].any(0))[0]
                chk(v + ' 足と犬はテーブルの右の砂の上(手の先がテーブルのふちに重なるのは12px以内)', q[0] + feet[0] * z >= TABLE and TABLE - (q[0] + allx[0] * z) <= 12, (round(q[0] + feet[0] * z), round(q[0] + allx[0] * z)))
            shot(pg, v)
            pg.evaluate("()=>__T.spk('lulu')"); pg.wait_for_timeout(200); f2 = frame(pg); print('     ルルの番', sorted(f2))
            chk(v + ' ルルの番でもキング・ルルは消えない', 'tk-lulu-back' in f2 and any(k in f2 for k in ('tk-king-back', 'honolulu-king-shower')))
            pg.evaluate("()=>__T.spk(null)")
        if city == 'honolulu': chk('借り絵のまま使う場面は変えていない(サーフボード貸しの人)', pg.evaluate("()=>__T.ART[__T.artIdFor({vid:'hnl_x_duke',d:__T.DLG.hnl_x_duke})].dep.npcS.h_duke.n") == 't-backpacker-front')
        else: chk('税関の場面は係員の絵のまま', pg.evaluate("()=>__T.ART[__T.artIdFor({vid:'sin_customs1',d:__T.DLG.sin_customs1})].dep.npcS.sg_cust.n") == 'n153h56-cust')
        chk(city + ' 絵の読み込み失敗0・絵の例外0・JSエラー0', not pg.evaluate("()=>Object.keys(__T.ARTFAIL||{})") and pg.evaluate("()=>((window.__ARTERR||{}).n||0)+(window.__ARTERR1222||0)") == 0 and not pg.errs, pg.errs[:2])
        pg.context.close()
    br.close()
if not OUT and SH:
    w, h = SH[0][1].size; sh = Image.new('RGB', (len(SH) * (w + 6) - 6, h), 'white')
    for i, (k, im) in enumerate(SH): sh.paste(im, (i * (w + 6), 0))
    b = io.BytesIO(); sh.save(b, 'JPEG', quality=85); print('写真の順', [k for k, _ in SH]); print('SHEET64 borrowed', base64.b64encode(b.getvalue()).decode())
print('NG %d %s' % (len(bad), bad) if bad else 'ALL OK'); sys.exit(1 if bad else 0)
