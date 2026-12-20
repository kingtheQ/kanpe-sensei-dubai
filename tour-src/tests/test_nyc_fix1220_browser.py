# -*- coding: utf-8 -*-
"""2026-12-20 ニューヨークの直しと地図の項目の、実ブラウザ(ヘッドレス)の恒常テスト。使い方: python3 -I -B tour-src/tests/test_nyc_fix1220_browser.py
  F. 自由の女神の▶(地図のハブ)から「船で近くを通る」「島に上陸する」に入り、聞き取り2通り(カンペそのまま／実機に近い小文字・句読点なし・
     every day を everyday と1語)で、5往復を最後まで進めて地図に戻る。フェリーの2番目の番(Free, all day, every day. Amazing.)は everyday でも全部合格
  G. 教会の会話のあと、歌の▶(2曲＋Leave)が出て、曲を選ぶと歌詞が出て、いま歌う語が色づき、Stop がある
  H. 出発前の出来事を入れた場所の▶(アテネの搭乗口・ニューヨークのチェックイン・ドーハのゲート)に、出来事の行がある
音声認識は「カンペの語を返す」偽物に差しかえる(マイク・実機の聞こえ方は確認できない)。スクリーンショットは ci-results/diag1220/(CI の成果物)に残す。"""
import os, re, sys, json, threading, http.server, socketserver
from playwright.sync_api import sync_playwright
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(ROOT, 'ci-results', 'diag1220'); os.makedirs(OUT, exist_ok=True)
class Q(socketserver.ThreadingMixIn, http.server.HTTPServer): daemon_threads = True
class H(http.server.SimpleHTTPRequestHandler):
    def __init__(s, *a, **k): super().__init__(*a, directory=ROOT, **k)
    def log_message(s, *a): pass
srv = Q(('127.0.0.1', 0), H); threading.Thread(target=srv.serve_forever, daemon=True).start(); base = 'http://127.0.0.1:%d' % srv.server_address[1]
HOOK = "requestAnimationFrame(frame);\n})();"
def hooked(route):
    r = route.fetch(); b = r.text(); assert HOOK in b
    route.fulfill(response=r, body=b.replace(HOOK, "window.__T={G:G,PBY:PBY,DLG:DLG,startVid:startVid,enterHub:enterHub,save:save,artIdFor:artIdFor,ARTFAIL:ARTFAIL};" + HOOK, 1))
def init(mode):
    return ("window.__CARDALL=1;window.__errs=[];window.addEventListener('error',function(e){window.__errs.push(String(e.message))});window.__sp=[];window.__MODE=%s;"
        "try{speechSynthesis.speak=function(u){try{window.__sp.push({t:u.text,r:Math.round(u.rate*100)/100})}catch(e){}setTimeout(function(){if(u.onend)u.onend({})},8)};speechSynthesis.cancel=function(){}}catch(e){}"
        "(function(){function FS(){}FS.prototype.start=function(){var me=this;window.__recs=(window.__recs||0)+1;setTimeout(function(){var t=[].map.call(document.querySelectorAll('.cue .w'),function(x){return x.textContent}).join(' ');"
        "if(window.__MODE===1)t=t.toLowerCase().replace(/[.,!?]/g,'').replace(/every day/g,'everyday');"
        "if(window.__MODE===2){if(me.onend)me.onend({});return}"
        "var rs=[{transcript:t,confidence:.9}];rs.isFinal=true;if(me.onresult)me.onresult({results:[rs]});setTimeout(function(){if(me.onend)me.onend({})},20)},60)};"
        "FS.prototype.abort=FS.prototype.stop=function(){};window.SpeechRecognition=FS;window.webkitSpeechRecognition=FS})();") % mode
ST = ("()=>{var G=__T.G,q=function(s){var e=document.querySelector(s);return e?e.textContent.replace(/\\s+/g,' ').trim().slice(0,90):''};"
      "return {view:G.view,ti:G.ti,ph:G.phase,tries:G.tries,who:q('#who'),msg:q('#msgText'),cue:q('.cue'),btn:[].map.call(document.querySelectorAll('#panel button,.panel button,button.dq,.jcard'),function(b){return (b.className+':'+b.textContent).slice(0,40)}).slice(0,8),recs:window.__recs||0}}")
res = {}
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox', '--autoplay-policy=no-user-gesture-required'])
    for vid, label in [('nyc_x_liberty_ferry', 'Sail past the statue'), ('nyc_x_liberty_island', 'Land on the island')]:
        for mode in (0, 1):
            key = '%s_m%d' % (vid, mode); errs = []
            ctx = br.new_context(viewport={'width': 430, 'height': 900}); ctx.add_init_script(init(mode))
            pg = ctx.new_page(); pg.on('pageerror', lambda e: errs.append(str(e)[:200])); pg.on('console', lambda m: errs.append('console:' + m.text[:160]) if m.type == 'error' else None)
            pg.route(re.compile(r'/tour/newyork/(index\.html)?(\?.*)?$'), hooked)
            pg.goto(base + '/tour/newyork/index.html?check=1'); pg.wait_for_timeout(1500)
            pg.evaluate("()=>{__T.save.seen={};__T.enterHub(__T.PBY.nyliberty)}"); pg.wait_for_timeout(800)
            pg.screenshot(path=os.path.join(OUT, key + '_hub.png'))
            pier = pg.evaluate("()=>({id:__T.artIdFor(__T.G.scene),show:!document.getElementById('sceneA').hidden,fail:Object.keys(__T.ARTFAIL),img:[].some.call(performance.getEntriesByType('resource'),function(r){return /nyc-liberty-pier\\.png/.test(r.name)})})")   # 2026-12-21 女神の▶の背景は nyc-liberty-pier.png
            ok = pg.evaluate("(l)=>{var b=[].filter.call(document.querySelectorAll('button.dq'),function(x){return x.textContent.indexOf(l)>=0})[0];if(!b)return false;b.click();return true}", label)
            pg.wait_for_timeout(1500)
            try: pg.click('.btn.go', timeout=2500)
            except Exception: pass
            tl = []; last = None; same = 0; done = False; shot = 0
            for i in range(900):
                pg.wait_for_timeout(100)
                if pg.evaluate("()=>document.querySelectorAll('.jcard').length"): pg.evaluate("()=>document.querySelectorAll('.jcard')[0].click()")
                # ▼送り・ふつうの次へ: メッセージ欄をタップ
                st = pg.evaluate(ST); sig = json.dumps(st, ensure_ascii=False)
                if sig != last:
                    tl.append(st); last = sig; same = 0
                    if shot < 25: pg.screenshot(path=os.path.join(OUT, '%s_%02d.png' % (key, shot))); shot += 1
                else:
                    same += 1
                    if same in (40, 80):   # 4秒・8秒動かないときはタップしてみる
                        try: pg.click('#msg', timeout=500, force=True)
                        except Exception: pass
                        try: pg.mouse.click(215, 450)
                        except Exception: pass
                if st['view'] == 'map': done = True; break
                if same > 150: break
            pg.screenshot(path=os.path.join(OUT, key + '_end.png'))
            plog = pg.evaluate("()=>{try{return JSON.parse(localStorage.getItem('kanpe-pron-v1')||'[]').filter(function(r){return /liberty/.test(r.v)}).map(function(r){return r.ok+'/'+r.n+' ['+r.hd+'] miss='+JSON.stringify(r.miss)})}catch(e){return [String(e)]}}")
            res[key] = dict(pier=pier, plog=plog, menu_clicked=ok, done=done, last=st, errs=errs + pg.evaluate("()=>window.__errs"), timeline=tl)
            print(key, 'done=%s' % done, 'last=', json.dumps(st, ensure_ascii=False), 'errs=', errs[:5], flush=True)
            ctx.close()
    # ゴスペル: 会話のあと歌の▶が出て、曲を選ぶと歌詞が色づけされる
    ctx = br.new_context(viewport={'width': 430, 'height': 900}); ctx.add_init_script(init(0)); pg = ctx.new_page(); gerr = []
    pg.on('pageerror', lambda e: gerr.append(str(e)[:160])); pg.route(re.compile(r'/tour/newyork/(index\.html)?(\?.*)?$'), hooked)
    pg.goto(base + '/tour/newyork/index.html?check=1'); pg.wait_for_timeout(1500)
    pg.evaluate("()=>{__T.save.seen={};__T.startVid(__T.PBY.nygospel,'nyc_x_gospel',null)}"); pg.wait_for_timeout(1200)
    try: pg.click('.btn.go', timeout=2500)
    except Exception: pass
    gm = None
    for i in range(600):
        pg.wait_for_timeout(100)
        if pg.evaluate("()=>document.querySelectorAll('.jcard').length"): pg.evaluate("()=>document.querySelectorAll('.jcard')[0].click()")
        gm = pg.evaluate("()=>[].map.call(document.querySelectorAll('button.dq'),function(b){return b.textContent})")
        if gm and any('Saints' in x for x in gm): break
    pg.screenshot(path=os.path.join(OUT, 'gospel_menu.png'))
    pg.evaluate("()=>{var b=[].filter.call(document.querySelectorAll('button.dq'),function(x){return x.textContent.indexOf('Amazing')>=0})[0];if(b)b.click()}")
    pg.wait_for_timeout(9000); pg.screenshot(path=os.path.join(OUT, 'gospel_sing.png'))
    gs = pg.evaluate("()=>({on:document.querySelectorAll('#msgText .g12w.on').length,words:document.querySelectorAll('#msgText .g12w').length,msg:document.getElementById('msgText').textContent.slice(0,60),stop:!!document.getElementById('gos1220stop')})")
    res['gospel'] = dict(done=bool(gm), last=dict(who='', msg=str(gm), cue=json.dumps(gs, ensure_ascii=False), btn=[]), errs=gerr, timeline=[])
    ctx.close()
    # 統合した出発の▶(アテネの搭乗口・ニューヨークのチェックイン)
    for page, pid in [('athens', 'agate'), ('newyork', 'nyticket'), ('doha', 'dgate')]:
        ctx = br.new_context(viewport={'width': 430, 'height': 900}); ctx.add_init_script(init(0)); pg = ctx.new_page(); herr = []
        pg.on('pageerror', lambda e: herr.append(str(e)[:160])); pg.route(re.compile(r'/tour/%s/(index\.html)?(\?.*)?$' % page), hooked)
        pg.goto(base + '/tour/%s/index.html?check=1' % page); pg.wait_for_timeout(1500)
        pg.evaluate("(p)=>{__T.enterHub(__T.PBY[p])}", pid); pg.wait_for_timeout(1200)
        pg.screenshot(path=os.path.join(OUT, 'hub_%s.png' % pid))
        hm = pg.evaluate("()=>[].map.call(document.querySelectorAll('button.dq'),function(b){return b.textContent})")
        res['hub_' + pid] = dict(done=len(hm) >= 3, last=dict(who='', msg=str(hm), cue=pg.evaluate("()=>document.getElementById('msgText').textContent"), btn=[]), errs=herr, timeline=[])
        ctx.close()
    br.close()
json.dump(res, open(os.path.join(OUT, 'diag.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
# CI のログには最後の15行しか残らないので、1件1行にまとめる
for k, v in res.items():
    if v.get('plog'): print('PLOG', k, ' || '.join(v['plog'])[:1500])
for k, v in res.items():
    seq = []
    for st in v['timeline']:
        x = '%s%s' % (st['ti'], st['ph'][:3])
        if not seq or seq[-1] != x: seq.append(x)
    L = v['last']
    print('SUM', k, 'done=%s' % v['done'], 'seq=' + '>'.join(seq[-14:]), '| last who=%s msg=%s cue=%s' % (L['who'], L['msg'][:50], L['cue'][:50]))
ng = []
def chk(name, ok, info=''):
    if not ok: ng.append(name)
    print(('OK  ' if ok else 'NG  ') + name + ('' if ok else ' ' + str(info)[:300]))
for k in ['nyc_x_liberty_ferry_m0', 'nyc_x_liberty_ferry_m1', 'nyc_x_liberty_island_m0', 'nyc_x_liberty_island_m1']:
    v = res[k]
    pe = [e for e in v['errs'] if not e.startswith('console:')]
    chk('F %s: 地図の▶から入り、最後まで進んで地図へ戻る(ページのエラーなし)' % k, v['menu_clicked'] and v['done'] and not pe, (v['last'], pe[:2]))
pr = res['nyc_x_liberty_ferry_m0']['pier']
chk('P 女神の▶の画面に完成背景 nyc-liberty-pier.png が出る(読みこみ済み・失敗なし)', pr.get('id') == 'nvpier' and pr.get('show') is True and 'nvpier' not in (pr.get('fail') or []) and pr.get('img'), pr)
fr = res['nyc_x_liberty_ferry_m1'].get('plog') or []
t2 = [x for x in fr if 'everyday' in x]
chk('F フェリーの2番目の番: 「everyday」と1語で聞こえても全部合格(6/6)', t2 and all(x.startswith('6/6') for x in t2), t2[:3])
g = res['gospel']; gm = g['last']['msg']; gs = json.loads(g['last']['cue'])
chk('G 教会の会話のあと、歌の▶(Amazing Grace・When the Saints Go Marching In・Leave)が出る', 'Amazing Grace' in gm and 'When the Saints Go Marching In' in gm and 'Leave' in gm and not g['errs'], (gm, g['errs']))
chk('G 曲を選ぶと歌詞が出て、いま歌う語が色づき、Stop がある', gs.get('words', 0) >= 3 and gs.get('on') == 1 and gs.get('stop'), gs)
for pid, lab in [('agate', 'Ask about the gate change'), ('nyticket', 'Ask the agent again'), ('dgate', 'Gate change')]:
    h = res['hub_' + pid]
    chk('H %s の▶に出来事の行(%s)がある' % (pid, lab), lab in h['last']['msg'] and not h['errs'], (h['last']['msg'], h['errs']))
print('\n%s: %d 件の NG' % ('NG' if ng else 'ALL OK', len(ng)))
sys.exit(1 if ng else 0)
