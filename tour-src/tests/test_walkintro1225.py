# -*- coding: utf-8 -*-
"""2026-12-25 キング実機(ドーハのスーク): 場面に入るとき、キングとルルが一瞬小さくなってから後ろ姿で大きくなる。
  A. 歩いて入る場面の設定(ART)全部で、歩きのコマと止まった直後の姿の頭の大きさがそろう(±3%)。キングとルルの両方。
  B. 後ろ姿の絵の読み込みが遅くても、歩き→正面→後ろ姿にならない(歩き→後ろ姿)。
  使い方: python3 tour-src/tests/test_walkintro1225.py"""
import os, re, sys, time
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(HERE, 'flow025')); sys.path.insert(0, os.path.join(HERE, 'audit254'))
from play import serve
from shots254 import HOOK, EXPOSE, INIT
from playwright.sync_api import sync_playwright
REC = ("window.__tr=null;(function(){var o=CanvasRenderingContext2D.prototype.drawImage;CanvasRenderingContext2D.prototype.drawImage=function(im){"
       "try{if(window.__tr&&this.canvas.id==='sceneA'&&im&&im.src){var n=im.src.split('/').slice(-1)[0].split('.png')[0];if(/(king|lulu)-/.test(n)){var a=arguments,s=a.length>=9?a[8]/a[4]:a.length>=5?a[4]/im.naturalHeight:1;window.__tr.push([n,s])}}}catch(e){}"
       "return o.apply(this,arguments)}})();")
# 素材の頭px(art.js の ARTKHEAD・ARTLHEAD と同じ実測値)
HEAD = {'room-king-idle': 140, 'room-king-walk-a': 102, 'room-king-walk-b': 102, 'wide-king-idle': 70, 'wide-king-walk-a': 51, 'wide-king-walk-b': 51, 'tk-king-back': 108,
        'tk-lulu-back': 100, 'room-lulu-idle': 101, 'wide-lulu-idle': 51}
for c, v in (('room', 96), ('wide', 48)):
    for x in 'abc': HEAD['%s-lulu-walk-%s' % (c, x)] = v
START = ("(i)=>{var T=__T,A=T.ART.dsouq,c=Object.assign({},i==='dsouq'?window.__O:T.ART[i]),k=Object.keys(c.npcS||{})[0];"
         "if(k){c.npcS=Object.assign({c_spice:c.npcS[k]},c.npcS);if(c.npcP&&c.npcP[k])c.npcP=Object.assign({c_spice:c.npcP[k]},c.npcP)}"
         "Object.keys(A).forEach(function(q){delete A[q]});Object.assign(A,c);"
         "var pl=null;for(var p in T.PBY){if(T.PBY[p].v&&T.PBY[p].v.indexOf('doh_city_s1')>=0){pl=T.PBY[p];break}}T.G.evCont=null;window.__tr=[];T.startVid(pl,'doh_city_s1','ev')}")
fails = []
def chk(name, cond, info=''):
    print(('OK  ' if cond else 'NG  ') + name + ('' if cond else '  ' + str(info)))
    if not cond: fails.append(name)
srv = serve(ROOT); BASE = 'http://127.0.0.1:%d' % srv.server_address[1]
def opened(br):
    ctx = br.new_context(viewport={'width': 390, 'height': 750}); ctx.add_init_script(INIT); ctx.add_init_script(REC); pg = ctx.new_page()
    pg.route(re.compile(r'https?://(?!127\.0\.0\.1).*'), lambda r: r.abort())
    def hk(route):
        x = route.fetch(); route.fulfill(response=x, body=x.text().replace(HOOK, EXPOSE.replace('window.__T={', 'window.__T={ART:ART,') + HOOK, 1))
    pg.route(re.compile(r'.*127\.0\.0\.1.*/index\.html.*'), hk)
    pg.goto(BASE + '/tour/doha/index.html?ev=all&fr=quiet&mr=0'); pg.wait_for_function('!!window.__T'); pg.wait_for_timeout(500); pg.mouse.click(4, 375)
    pg.evaluate('()=>{window.__O=Object.assign({},__T.ART.dsouq)}')
    return ctx, pg
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    ctx, pg = opened(br)
    ids = pg.evaluate("()=>Object.keys(__T.ART).filter(function(k){var c=__T.ART[k];return !(c.dep||c.hall||c.seat||c.belt||c.meal||c.stage||c.tk||c.route)&&c.bg&&c.king!=null})")
    chk('A 対象の場面の設定が30以上ある', len(ids) >= 30, len(ids))
    walked = 0
    for i in ids:
        pg.evaluate(START, i); pg.wait_for_timeout(2600); tr = pg.evaluate('()=>window.__tr')
        last = max([j for j, x in enumerate(tr) if 'walk' in x[0]] or [-1])
        if last < 0: continue   # 歩かない設定(立ち位置が画面の端)
        walked += 1
        for who in ('king', 'lulu'):
            w = [HEAD[n] * s for n, s in tr[:last + 1] if who in n and 'walk' in n]
            a = [HEAD[n] * s for n, s in tr[last + 1:] if who in n]
            ok_ = bool(w and a) and all(.97 <= x / min(a) <= 1.03 for x in w)
            chk('A %s %s: 歩きの頭 = 止まった直後の頭' % (i, who), ok_, (w and round(min(w), 1), a and round(min(a), 1), sorted({n for n, _ in tr[last + 1:] if who in n})))
    chk('A 歩いて入る設定を30以上確かめた', walked >= 30, walked)
    ctx.close()
    ctx, pg = opened(br)   # C. キングが実機で指摘した2場面は、場面そのもので確かめる
    for vid in ('doh_city_s1', 'doh_city_h1'):
        pg.evaluate("(v)=>{var T=__T,pl=null;for(var k in T.PBY){if(T.PBY[k].v&&T.PBY[k].v.indexOf(v)>=0){pl=T.PBY[k];break}}T.G.evCont=null;window.__tr=[];T.startVid(pl,v,'ev')}", vid)
        pg.wait_for_timeout(2600); tr = pg.evaluate('()=>window.__tr')
        last = max([j for j, x in enumerate(tr) if 'walk' in x[0]] or [-1])
        for who in ('king', 'lulu'):
            w = [HEAD[n] * s for n, s in tr[:last + 1] if who in n and 'walk' in n]
            a = [HEAD[n] * s for n, s in tr[last + 1:] if who in n]
            chk('C %s %s: 歩きの頭 = 後ろ姿の頭' % (vid, who), bool(w and a) and all(.97 <= x / min(a) <= 1.03 for x in w), (w[:1], a[:1]))
    ctx.close()
    ctx, pg = opened(br)
    def slow(r): time.sleep(1.5); r.continue_()
    pg.route(re.compile(r'.*npc/tk-(king|lulu)-back\.png.*'), slow)
    pg.evaluate(START, 'dsouq'); pg.wait_for_timeout(5000)
    seq = []
    for n, _ in pg.evaluate('()=>window.__tr'):
        if 'king' not in n: continue
        k = 'walk' if 'walk' in n else 'front' if 'idle' in n else 'back'
        if not seq or seq[-1] != k: seq.append(k)
    chk('B 後ろ姿の絵が遅くても 歩き→後ろ姿(間に正面が出ない)', seq == ['walk', 'back'], seq)
    br.close()
print('%d 失敗' % len(fails)); sys.exit(1 if fails else 0)
