# -*- coding: utf-8 -*-
"""2026-12-23(キング「ルル呼び出しの出来事の母数を増やす」・ブラウザ): 代表的な出来事を 390x844(スマホ)で撮る。
  知らない人(英語できる? → 少し/話せる で文の長さが変わる・ほめる・変・怪しい)、友達とばったり(前の国のことを覚えている一言・都市の問い)、
  カールの新しい種類の手紙(お願い・招待状・ラブレター・相談)。台詞が画面に出ていること、知らない人・友達の姿が描かれていることを確かめる。
撮った絵は ci-results/enc1223-shots/(GitHub のテストの成果物に入る)。マイク・声・実機の見え方は確かめられない。
使い方: python3 -I -B tour-src/tests/test_enc1223_shots.py(先に python3 tour-src/build.py)"""
import os, re, sys, json, threading, http.server, socketserver
from playwright.sync_api import sync_playwright
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(ROOT, 'tour-src'))
import enc1220_data as E
OUT = os.environ.get('ENC1223_SHOTS') or os.path.join(ROOT, 'ci-results', 'enc1223-shots')
TP = dict((t['k'], t) for t in E.TOPICS)
# (名前, ページ, 種類, 指定)
STR = [('1-athens-hat-little', 'athens', 'hat', 'irl', 'lit'),
       ('2-rome-bracelet-shady', 'rome', 'bracelet', 'zaf', 'can'),
       ('3-london-duck-odd', 'london', 'duck', 'nzl', 'can'),
       ('4-sydney-umbrella-nice', 'sydney', 'umbrella', 'can', 'lit'),
       ('5-lisbon-menu-ask', 'lisbon', 'menu', 'tza', 'can')]
FRS = [('6-rome-friend-eleni', 'rome', 'ath'), ('7-singapore-friend-liam', 'singapore', 'syd'), ('8-honolulu-friend-amani', 'honolulu', 'nbo')]
CARL = [('9-carl-zurich-favor', 'ZRH'), ('10-carl-london-invitation', 'LON'), ('11-carl-honolulu-loveletter', 'HNL'), ('12-carl-sydney-question', 'SYD')]
class Q(socketserver.ThreadingMixIn, http.server.HTTPServer): daemon_threads = True
class H(http.server.SimpleHTTPRequestHandler):
    def __init__(s, *a, **k): super().__init__(*a, directory=ROOT, **k)
    def log_message(s, *a): pass
srv = Q(('127.0.0.1', 0), H); threading.Thread(target=srv.serve_forever, daemon=True).start(); base = 'http://127.0.0.1:%d' % srv.server_address[1]
HOOK = "requestAnimationFrame(frame);\n})();"
def hooked(route):
    r = route.fetch(); b = r.text()
    route.fulfill(response=r, body=b.replace(HOOK, "window.__T={ev:function(s){return eval(s)}};" + HOOK, 1))
INIT = ("try{speechSynthesis.speak=function(u){setTimeout(function(){if(u.onend)u.onend({})},8)};speechSynthesis.cancel=function(){}}catch(e){}"
        "try{delete window.SpeechRecognition;delete window.webkitSpeechRecognition}catch(e){}window.__CARL_OFF=1;"
        "(function(){var o=CanvasRenderingContext2D.prototype.drawImage;window.__DR={};CanvasRenderingContext2D.prototype.drawImage=function(im){try{var s=im&&im.src?im.src.replace(/^.*assets\\/art\\//,''):'';if(s)window.__DR[s]=(window.__DR[s]||0)+1}catch(e){}return o.apply(this,arguments)}})();")
def open_page(br, city, q='?check=1'):
    ctx = br.new_context(viewport={'width': 390, 'height': 844}, is_mobile=True, has_touch=True, device_scale_factor=2); ctx.add_init_script(INIT)
    pg = ctx.new_page(); path = '/tour/%sindex.html' % (city + '/' if city else '')
    pg.route(re.compile(re.escape(path) + r'(\?.*)?$'), hooked)
    pg.goto(base + path + q); pg.wait_for_timeout(1500)
    return ctx, pg
def ev(pg, s):
    return pg.evaluate("(s)=>{try{var r=window.__T.ev(s);return r===undefined?null:JSON.parse(JSON.stringify(r))}catch(e){return 'ERR '+e.message}}", s)
def wait_opts(pg, n=60):
    for _ in range(n):
        if ev(pg, "G.phase==='opts'&&!!document.querySelector('#panel .dq')"): return True
        ev(pg, "(function(){var g=document.querySelector('.btn.go');if(g&&g.offsetParent)g.click()})()"); pg.wait_for_timeout(200)
    return False
def state(pg):
    return ev(pg, "({msg:(document.getElementById('msgText')||{}).textContent||'',opts:[].map.call(document.querySelectorAll('#panel .dq'),function(b){return b.textContent.replace(/^▶/,'')}),"
                  "who:(G.scene&&G.scene.d&&G.scene.d.who)||'',png:(FR.D.scn[G.scene&&G.scene.vid]||{}).png||'',dr:Object.keys(window.__DR||{})})")
SLIDE = "(function(){var a=artIdFor({vid:'%s',d:DLG.enc_st||DLG.enc_fr}),c=ART[a],sp=(G.scene&&G.scene.d&&G.scene.d.sp)||'';if(!c)return null;return c.dep?((c.dep.npcS||{})[sp]||{}).slide||0:(c.npc||{}).slide||0})()"
os.makedirs(OUT, exist_ok=True)
fails = []; res = []
def chk(m, c, info=''):
    print(('OK   ' if c else 'FAIL ') + m + ('' if c else '  ' + str(info)[:500]), flush=True)
    if not c: fails.append(m)
def snap(pg, name):
    pg.wait_for_timeout(500); pg.screenshot(path=os.path.join(OUT, name + '.png'))
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    for name, page, tp, nat, lv in STR:
        ctx, pg = open_page(br, page)
        ok = ev(pg, "(function(){try{showMap()}catch(e){};G.view='map';ENC.reset();window.__DR={};return ENC.stranger(null,{nat:'%s',topic:'%s'})})()" % (nat, tp))
        WK = ev(pg, "typeof WK1222!=='undefined'")
        if WK:   # 2026-12-23: 歩き登場(walkin1222.js)が main に入った。知らない人は歩き4コマの人が横から歩いて入り、止まってから吹き出し
            pg.wait_for_timeout(500); pg.screenshot(path=os.path.join(OUT, name + '-0-arrive.png'))
            wk = ev(pg, "(function(){var S=G.scene;return {k:(S&&S.d&&S.d.wk1222||{}).k||'',dr:Object.keys(window.__DR||{}).filter(function(d){return /wk_/.test(d)}).length}})()")
            chk('%s: 知らない人は横から歩いて入ってくる(歩き登場の人が描かれる)' % name, wk and wk['k'] == 'walk' and wk['dr'] > 0, wk)
        else:
            sx0 = ev(pg, "spX"); sl = ev(pg, SLIDE % 'enc_st')
            pg.wait_for_timeout(120); pg.screenshot(path=os.path.join(OUT, name + '-0-arrive.png'))   # 場面に入ったところ(知らない人が横から歩いて入ってくる途中)
            chk('%s: 知らない人は横から歩いて入ってくる(slide=%s・はじめの spX=%s)' % (name, sl, sx0), sl in (1, -1) and isinstance(sx0, (int, float)) and sx0 > 0, (sl, sx0))
        w = wait_opts(pg); s1 = state(pg); snap(pg, name + '-1-english')
        chk('%s: 知らない人が「英語できる?」と聞き、▶少し ▶話せない ▶話せる' % name, ok is True and w and re.search(r'English', s1['msg']) and len(s1['opts']) == 3, s1)
        # 答えを選んだあと(このあとの番を組み立てて、話題の番を出す)
        ev(pg, "(function(){var S=G.scene,T=S.turns[0],o=T.opts.filter(function(x){return x.k==='%s'})[0];ENC.branch(S,T,o);G.ti=1;evOpts(S.turns[1])})()" % lv)
        pg.wait_for_timeout(300); s2 = state(pg); snap(pg, name + '-2-topic')
        want = TP[tp][lv]
        chk('%s: 答え(%s)に合った長さの文で話題(%s)が出る・答えの選択肢が出る' % (name, lv, tp), s2['msg'].endswith(want) and len(s2['opts']) >= 2, (s2['msg'], want, s2['opts']))
        if TP[tp]['kind'] == 'shady':
            chk('%s: 怪しい人には逃げる答えがある' % name, any(re.search(r'have to go|in a hurry|is waiting', o) for o in s2['opts']), s2['opts'])
        chk('%s: 知らない人の姿が描かれている' % name, (any('wk_' in d for d in s2['dr']) if WK else any(s2['png'] in d for d in s2['dr'])) and any('king' in d for d in s2['dr']), (s2['png'], s2['dr'][:12]))
        res.append(dict(name=name, kind='stranger', topic=tp, nat=nat, lv=lv, first=s1, topic_turn=s2)); ctx.close()
    for name, page, c in FRS:
        ctx, pg = open_page(br, page)
        ok = ev(pg, "(function(){try{showMap()}catch(e){};G.view='map';ENC.reset();window.__DR={};return ENC.friend(null,{fr:'%s'})})()" % c)
        WK = ev(pg, "typeof WK1222!=='undefined'")
        if WK:   # 2026-12-23: 友達は先に「会おう」のメッセージが届く(walkin1222.js)。▶で会いに行く
            pg.wait_for_timeout(600); m = ev(pg, "(function(){var o=document.getElementById('wk1222m');return o?o.innerText:''})()")
            pg.screenshot(path=os.path.join(OUT, name + '-0-message.png'))
            chk('%s: 友達から先に「会おう」のメッセージが届く' % name, bool(m), m)
            pg.click('#wk1222m .dq'); pg.wait_for_timeout(300)
        else:
            sl = ev(pg, SLIDE % 'enc_fr'); pg.wait_for_timeout(120); pg.screenshot(path=os.path.join(OUT, name + '-0-arrive.png'))
            chk('%s: 友達も横から歩いて入ってくる(slide=%s)' % (name, sl), sl in (1, -1), sl)
        w = wait_opts(pg); s1 = state(pg); snap(pg, name + '-1-hi')
        hi = [h.replace('%s', s1['who']) for h, _ in E.REUNION[c]['hi']]
        chk('%s: 友達がその友達だけの一言で声をかける(前の国のことを覚えている)' % name, ok is True and w and s1['msg'] in hi, (s1['msg'], hi[:1]))
        ev(pg, "(function(){var S=G.scene;G.ti=1;evOpts(S.turns[1])})()"); pg.wait_for_timeout(300); s2 = state(pg); snap(pg, name + '-2-ask')
        chk('%s: 2つ目の問いかけと答えの選択肢が出る・友達の姿が描かれている' % name, s2['msg'] and len(s2['opts']) == 2 and any(s2['png'] in d for d in s2['dr']), (s2['msg'], s2['opts'], s2['png']))
        res.append(dict(name=name, kind='friend', fr=c, first=s1, ask=s2)); ctx.close()
    for name, key in CARL:
        ctx, pg = open_page(br, '')
        ev(pg, "(function(){save.seen.nbo_immig1=1;storeSave();showMap();carlTest(4,'%s')})()" % key)
        got = False
        for _ in range(80):
            if ev(pg, "!!document.querySelector('#carlEnc .ceOpts')&&!document.querySelector('#carlEnc .ceOpts').hidden"): got = True; break
            pg.wait_for_timeout(150)
        snap(pg, name + '-1-meet')
        if got: pg.click('#carlEnc .ceOpt[data-k="read"]')
        card = False
        for _ in range(120):
            if ev(pg, "!!document.querySelector('#mtCard .lt')"): card = True; break
            pg.wait_for_timeout(150)
        pg.wait_for_timeout(900); txt = ev(pg, "(document.querySelector('#mtCard')||{}).innerText||''"); snap(pg, name + '-2-letter')
        L = ev(pg, "CARL.letters['%s']" % key)
        chk('%s: カールの手紙(%s)の紙と見出しが出る' % (name, (L or {}).get('genre')), got and card and L and L['look'][1] in txt and L['paper'][1] in txt, (got, card, txt[:200]))
        res.append(dict(name=name, kind='carl', key=key, genre=(L or {}).get('genre'), text=txt)); ctx.close()
    br.close()
json.dump(res, open(os.path.join(OUT, 'shots.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('\n%s' % ('ALL OK' if not fails else 'NG %d' % len(fails)))
sys.exit(1 if fails else 0)
