# -*- coding: utf-8 -*-
"""2026-12-28(恒常テスト・実ブラウザ): 券を選ぶ画面の「遊べる町」の1行が、スマホの縦の画面(幅390・360・320px)で切れない・重ならない。
  賢者の広間(チェックモードの「(221) Ticket choice」)と、本編のチケットセンターの2か所で見る。文と数は test_tkcities1228.py。
  使い方: python3 -I -B tour-src/tests/test_tkcities1228_ui.py(先に python3 -B tour-src/build.py)
    TKC1228_SHOTS=<フォルダ> で画像を残す。TKC1228_ROOT=<別の版> と TKC1228_NAME=<名前> で、直す前の版の画像も撮れる(そのときは判定しない)。
  実機(Android)の見え方は未確認。"""
import os, re, sys, threading, http.server, socketserver
sys.dont_write_bytecode = True
from playwright.sync_api import sync_playwright
HERE = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
ROOT = os.environ.get('TKC1228_ROOT') or HERE; OLD = ROOT != HERE
SHOTS = os.environ.get('TKC1228_SHOTS'); NAME = os.environ.get('TKC1228_NAME') or 'after'
if SHOTS: os.makedirs(SHOTS, exist_ok=True)
bad = []; errs = []
def chk(n, c, v=''):
    print(('OK   ' if c else 'NG   ') + n, (str(v)[:900] if v != '' and not c else ''), flush=True)
    if not c: bad.append(n)
class Q(socketserver.ThreadingMixIn, http.server.HTTPServer): daemon_threads = True
class H(http.server.SimpleHTTPRequestHandler):
    def __init__(s, *a, **k): super().__init__(*a, directory=ROOT, **k)
    def log_message(s, *a): pass
srv = Q(('127.0.0.1', 0), H); threading.Thread(target=srv.serve_forever, daemon=True).start(); base = 'http://127.0.0.1:%d' % srv.server_address[1]
HOOK = "requestAnimationFrame(frame);\n})();"
def hooked(route):
    r = route.fetch(); b = r.text(); assert HOOK in b
    route.fulfill(response=r, body=b.replace(HOOK, "window.__E=function(s){return eval(s)};" + HOOK, 1))
INIT = ("try{speechSynthesis.speak=function(u){setTimeout(function(){if(u.onend)u.onend({})},8)};speechSynthesis.cancel=function(){}}catch(e){}"
        "try{delete window.SpeechRecognition;delete window.webkitSpeechRecognition}catch(e){}(function(){var L=localStorage,g=Storage.prototype.getItem,W={'kanpe-set-v1':'{\"v\":1,\"vmode\":\"pick\"}','kanpe-tour-save-v1':'{\"seen\":{\"ticket_star\":1},\"ticket\":\"star\"}','kanpe-trip-v1':'{\"v\":1,\"trip\":1,\"tk\":\"star\"}'},k;for(k in W)L.setItem(k,W[k]);"   # 旅の途中の人の記録
        "window.__RAW=function(){var o=[],i,k;for(i=0;i<L.length;i++){k=L.key(i);if(k.indexOf('chk1:')!==0&&g.call(L,k)!==W[k])o.push(k)}for(k in W)if(g.call(L,k)===null)o.push('-'+k);return o}})()")
READ = """()=>{var R=function(e){var r=e.getBoundingClientRect();return {l:r.left,t:r.top,r:r.right,b:r.bottom}},vw=document.documentElement.clientWidth;
 var lines=function(e){var a=[];[].forEach.call(e.querySelectorAll('.tktp'),function(x){var t=Math.round(x.getBoundingClientRect().top);if(a.indexOf(t)<0)a.push(t)});return a.length};
 var P=document.getElementById('panel').getBoundingClientRect();
 return {vw:vw,vh:innerHeight,sw:document.documentElement.scrollWidth,sh:document.documentElement.scrollHeight,cards:[].map.call(document.querySelectorAll('.tkc'),function(c){
  return {tk:c.dataset.tk,box:R(c),over:c.scrollWidth-c.clientWidth,overY:c.scrollHeight-c.clientHeight,kids:[].map.call(c.children,function(k){return {c:k.className,x:k.textContent,r:R(k),over:k.scrollWidth-k.clientWidth,h:k.getBoundingClientRect().height,n:lines(k)}}),
   parts:[].map.call(c.querySelectorAll('.tktp'),function(k){return R(k)})}}),
  both:[].map.call(document.querySelectorAll('.tkboth'),R),q:[].map.call(document.querySelectorAll('.tkq'),R),panel:{l:P.left,t:P.top,r:P.right,b:P.bottom}}}"""
WANT = {'star': 'このゲームで遊べる町 15', 'ow': '遊べる町 10・少し短い旅'}   # 2026-12-28 owroute1228: 5→10
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    for w, h in ((390, 844), (360, 640), (320, 568)):
        ctx = br.new_context(viewport={'width': w, 'height': h}, is_mobile=True, has_touch=True, device_scale_factor=2); ctx.add_init_script(INIT)
        pg = ctx.new_page(); pg.on('pageerror', lambda e: errs.append(str(e)[:200])); pg.route(re.compile(r'/tour/(index\.html)?(\?.*)?$'), hooked)
        pg.goto(base + '/tour/?check=1&chk149=pick221')   # この行き方をキングに渡す(券の画面が直接開く・旅の記録にさわらない)
        try: pg.wait_for_selector('.tkc', timeout=15000)
        except Exception: chk('%dpx ?check=1&chk149=pick221 で券の画面が開く' % w, False, pg.evaluate("s=>window.__E(s)", "[G.view,G.phase,G.scene&&G.scene.vid]")); ctx.close(); continue
        chk('%dpx ?check=1&chk149=pick221 で券の画面が直接開き、旅の途中の記録にさわらない' % w, pg.evaluate("s=>window.__E(s)", "G.scene.vid") == 'pick221' and pg.evaluate("()=>window.__RAW()") == [], pg.evaluate("()=>window.__RAW()"))
        for where, js in (('hall', "0"), ('desk', "startVid(PBY.ticket,'win_explain','win');0")):
            pg.evaluate('s=>window.__E(s)', js); pg.wait_for_timeout(1500)
            if where == 'desk':   # 説明(win_explain)の最後に、本編が同じ場面のまま呼ぶのと同じ呼び方
                pg.evaluate('s=>window.__E(s)', "stopSay();clearTimers();pickRun(G.scene);0"); pg.wait_for_timeout(1200)
                chk('%dpx チケットセンターで選ぶ画面になる' % w, pg.evaluate('s=>window.__E(s)', "G.scene.vid+' '+G.phase") == 'win_explain pick' and pg.evaluate("()=>document.getElementById('who').textContent") == 'Desk agent')
            t = '%s %dpx ' % ('賢者の広間' if where == 'hall' else 'チケットセンター', w)
            if SHOTS: pg.screenshot(path=os.path.join(SHOTS, '%s-%s-%d.jpg' % (NAME, where, w)), type='jpeg', quality=86)
            m = pg.evaluate(READ); print('     ', t, 'カードの高さ', [round(c['box']['b'] - c['box']['t']) for c in m['cards']], '共通の1行の下', [round(b['b']) for b in m['both']], '画面の高さ', m['vh'], '町の行の段', [k['n'] for c in m['cards'] for k in c['kids'] if k['c'] == 'tkt'], flush=True)
            if OLD: continue
            C = m['cards']; chk(t + '券は2枚・横にはみ出さない', [c['tk'] for c in C] == ['star', 'ow'] and all(c['box']['l'] >= 0 and c['box']['r'] <= m['vw'] + .5 for c in C) and m['sw'] <= m['vw'], m)
            if len(C) != 2: continue
            chk(t + '2枚の券は重ならない', C[0]['box']['r'] <= C[1]['box']['l'] + .5, [c['box'] for c in C])
            for c in C:
                k = c['kids']; tk = [x for x in k if x['c'] == 'tkt']
                chk(t + c['tk'] + ': 「%s」が見える' % WANT[c['tk']], len(tk) == 1 and tk[0]['x'] == WANT[c['tk']] and tk[0]['h'] > 10, tk)
                if not tk: continue
                b = tk[0]['r']; chk(t + c['tk'] + ': 町の行は切れない(どの語も帯の中・帯は券の中)', c['over'] <= 0 and c['overY'] <= 0 and tk[0]['over'] <= 0 and all(p['l'] >= b['l'] and p['r'] <= b['r'] + .5 and p['b'] <= b['b'] + .5 for p in c['parts']) and b['r'] <= c['box']['r'] and b['b'] <= c['box']['b'], (c['over'], c['overY'], tk, c['parts'], c['box']))
                chk(t + c['tk'] + ': 券の中の行どうしが重ならない', all(k[i]['r']['b'] <= k[i + 1]['r']['t'] + .5 for i in range(len(k) - 1)), [(x['c'], x['r']) for x in k])
            chk(t + '下の共通の1行と重ならない', len(m['both']) == 1 and all(c['box']['b'] <= m['both'][0]['t'] + 4.5 for c in C), (m['both'], [c['box'] for c in C]))
            if w >= 360: chk(t + 'スクロールしなくても、券も下の共通の1行も全部見える(直す前と同じ)', m['both'][0]['b'] <= min(m['vh'], m['panel']['b']) + .5 and m['q'][0]['t'] >= 0, (m['both'], m['vh'], m['panel']))
            pg.evaluate("()=>document.querySelector('.tkboth').scrollIntoView({block:'end'})"); pg.wait_for_timeout(200); m2 = pg.evaluate(READ)
            chk(t + '共通の1行まで見える(スクロールすれば画面の中に入る)', m2['both'][0]['b'] <= m2['vh'] + .5 and m2['both'][0]['t'] >= 0, (m2['both'], m2['vh']))
            if SHOTS and m['both'][0]['b'] > m['vh']: pg.screenshot(path=os.path.join(SHOTS, '%s-%s-%d-end.jpg' % (NAME, where, w)), type='jpeg', quality=86)
        ctx.close()
    br.close()
chk('ページのエラーなし', not errs, errs[:5])
print('\nNG %d' % len(bad) if bad else '\nALL OK')
sys.exit(1 if bad else 0)
