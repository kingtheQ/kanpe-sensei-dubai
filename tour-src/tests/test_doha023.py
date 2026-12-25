# -*- coding: utf-8 -*-
"""タスク023 の動作確認(ヘッドレス)。使い方: python3 tour-src/tests/test_doha023.py [--shots DIR]
ドーハ(tour/doha/)を、到着 → 市内 → 出発 → 機内 まで全部の場面を通す。音声認識は差し替え(カンペの文をそのまま返す)。
?ev=all で割りこみを全部起こす。持ち越しの種(ナイロビの場面)は、記録に「遊んだ」として入れておく。
マイクの実機の動きは確認できない(未確認)。リポジトリのファイルは書き換えない。"""
import os, re, sys, json, threading, http.server, socketserver, time
from playwright.sync_api import sync_playwright
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SHOTS = sys.argv[sys.argv.index('--shots') + 1] if '--shots' in sys.argv else None
SEEDS = ['nbo_lounge2', 'nbo_sec2', 'nbo_java2', 'nbo_art2', 'nbo_ev_f1_ribbon']

INIT = r"""
(function(){
 setInterval(function(){var o=document.querySelector('.trip-ov');if(o&&!o.busy)o.click()},400);   /* タスク030: 夜の1枚・朝の1枚は 自動で進める */
 window.__CARDALL=1;window.__GAP213OLD=1;window.__errs=[];window.addEventListener('error',function(e){window.__errs.push(String(e.message))});
 try{speechSynthesis.speak=function(u){setTimeout(function(){if(u.onend)u.onend({})},5)};speechSynthesis.cancel=function(){}}catch(e){}
 function FS(){}
 FS.prototype.start=function(){var me=this;setTimeout(function(){var T=window.__T,G=T&&T.G,S=G&&G.scene,t=S&&S.turns&&S.turns[G.ti];
   var s=(t&&t.cue||'').replace(/\*/g,'');var rs=[{transcript:s,confidence:.95}];rs.isFinal=true;
   if(me.onresult)me.onresult({results:[rs]});setTimeout(function(){if(me.onend)me.onend({})},10)},30)};
 FS.prototype.abort=FS.prototype.stop=function(){};
 window.SpeechRecognition=FS;window.webkitSpeechRecognition=FS;
 try{if(!localStorage.getItem('__seeded')){localStorage.setItem('__seeded','1');
  var s={seen:{},help:5,weak:[],missed:[],ticket:'ow'};%s.forEach(function(k){s.seen[k]=1});localStorage.setItem('kanpe-tour-save-v1',JSON.stringify(s));localStorage.removeItem('kanpe-world-v1');localStorage.setItem('kanpe-trip-v1',JSON.stringify({v:1,trip:1,tk:'ow',day:6,td:9,ph:'day',bun:1,legs:[],days:[],cur:{led:[],pick:[]}}))}}catch(e){}
})();
""" % json.dumps(SEEDS)
HOOK = "requestAnimationFrame(frame);\n})();"


class Q(socketserver.ThreadingMixIn, http.server.HTTPServer): daemon_threads = True


def serve(d):
    class H(http.server.SimpleHTTPRequestHandler):
        def __init__(s, *a, **k): super().__init__(*a, directory=d, **k)
        def log_message(s, *a): pass
    srv = Q(('127.0.0.1', 0), H); threading.Thread(target=srv.serve_forever, daemon=True).start(); return srv


def hooked(route):
    r = route.fetch(); body = r.text(); assert HOOK in body
    hk = "window.__T={G:G,save:save,onNode:onNode,setMode:setMode,PBY:PBY,MODES:MODES};"
    route.fulfill(response=r, body=body.replace(HOOK, hk + HOOK, 1))


def settled(page, quiet=1.5, limit=30):
    """2026-12-24: 機内のあとは、世界マップ(world/?map=1)を開いてすぐ都市のページへ戻る=移動が2回続く。1回目の移動の直後に記録を読むと、
    2回目の移動とぶつかって「Execution context was destroyed」で落ちることがあった(main の CI で12回に4回)。移動が quiet 秒なくなってから読む"""
    last = [time.time()]; on = lambda fr: last.__setitem__(0, time.time()) if fr == page.main_frame else None
    page.on('framenavigated', on); t0 = time.time()
    while time.time() - last[0] < quiet:
        if time.time() - t0 > limit: raise SystemExit('ページの移動が %d 秒たっても止まらない: %s' % (limit, page.url))
        page.wait_for_timeout(100)
    page.wait_for_load_state('load'); page.remove_listener('framenavigated', on)


def main():
    srv = serve(ROOT); base = 'http://127.0.0.1:%d' % srv.server_address[1]
    out = {'errors': [], 'scenes': {}, 'npc_lines': {}, 'order': []}
    with sync_playwright() as pw:
        br = pw.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox', '--autoplay-policy=no-user-gesture-required'])
        ctx = br.new_context(viewport={'width': 390, 'height': 780})
        ctx.add_init_script(INIT)
        ctx.route(re.compile(r'.*/tour/doha/(index\.html)?(\?.*)?$'), hooked)
        page = ctx.new_page()
        page.on('pageerror', lambda e: out['errors'].append(str(e)[:200]))
        page.goto(base + '/tour/doha/index.html?ev=all&enc=off')   # 2026-12-20: ルル呼び出しの出来事(知らない人・友達)は切って、ドーハの流れだけを通す; page.wait_for_timeout(800)
        modes = page.evaluate("()=>Object.keys(window.__T.MODES)"); out['tabs'] = modes
        if SHOTS: os.makedirs(SHOTS, exist_ok=True)

        def wait_map(limit=90):
            t0 = time.time(); lines = []
            while time.time() - t0 < limit:
                st = page.evaluate("""()=>{var G=window.__T.G;var S=G.scene;var r={view:G.view,phase:G.phase,vid:S&&S.vid,msg:(document.getElementById('msgText')||{}).textContent};
                  var b=[].slice.call(document.querySelectorAll('#panel button')).filter(function(x){return !x.disabled&&x.offsetParent});r.btns=b.map(function(x){return x.textContent.trim()});return r}""")
                if st['view'] == 'map': return lines
                if st['vid'] and st['msg'] and (not lines or lines[-1] != (st['vid'], st['msg'])): lines.append((st['vid'], st['msg']))
                if st['phase'] == 'hub' and not st['vid']: return lines
                page.evaluate("""()=>{var b=[].slice.call(document.querySelectorAll('#panel button')).filter(function(x){return !x.disabled&&x.offsetParent});
                  var pref=['GO','つぎ','すすむ','OK','▶'];for(var i=0;i<b.length;i++){var s=b[i].textContent;for(var j=0;j<pref.length;j++)if(s.indexOf(pref[j])===0){b[i].click();return}}
                  var ph=window.__T.G.phase;if(b.length&&(ph==='words'||ph==='reveal'||ph==='clear'||ph==='opts'))b[0].click()}""")
                page.wait_for_timeout(120)
            raise SystemExit('timeout: ' + json.dumps(st, ensure_ascii=False))

        def open_hotel(pid, vid):
            """2026-12-25: ホテルと食堂は地図で1つの「ホテル」。丸 → ホテルの中を選ぶ画面 → その場面の行。途中で出来事や友達が出たら、それも通す。
            この試験は旅の日を進めずに全部の場面を通す(前も鍵を見ずに食堂へ入っていた)ので、選ぶ画面だけ鍵を外して作り直す(鍵そのものは test_hotel1225 で見る)"""
            t0 = time.time(); last = 0
            page.evaluate("()=>{if(window.__T.G.view!=='map')OM198.showMap()}")
            while time.time() - t0 < 120:
                st = page.evaluate("()=>({map:window.__T.G.view==='map'&&!OM198.st.walking,menu:!!document.querySelector('.hot1225'),vid:(window.__T.G.scene||{}).vid||''})")
                if st['menu']:
                    page.evaluate("""a=>{var h=HOTEL1225.IN[a[0]]||a[0],c=window.__CHK;window.__CHK=1;try{HOTEL1225.menu(window.__T.PBY[h])}finally{window.__CHK=c}
                      var b=[].slice.call(document.querySelectorAll('.hot1225 [data-hv="'+a[1]+'"]')).pop();if(!b)throw new Error('ホテルの画面に行がない '+a[1]);b.click()}""", [pid, vid])
                    return
                if st['map'] and time.time() - last > 1.5: last = time.time(); page.evaluate("id=>window.__T.onNode(id)", pid)
                elif not st['map'] and st['vid']: out['order'] += list(dict.fromkeys(x[0] for x in wait_map() if x[0]))
                page.wait_for_timeout(150)
            raise SystemExit('ホテルの画面が開かない: ' + json.dumps(st, ensure_ascii=False))

        for m in ['arr', 'city', 'dep']:
            page.evaluate("m=>window.__T.setMode(m)", m); page.wait_for_timeout(300)
            if SHOTS: page.screenshot(path=os.path.join(SHOTS, 'map_%s.png' % m))
            places = page.evaluate("()=>window.__T.MODES[%s].p.map(function(p){return {id:p.id,v:p.v,hub:!!p.hub,menu:p.menu||null}})" % json.dumps(m))
            for p in places:
                for k, vid in enumerate(p['v']):
                    if p['hub']:
                        page.evaluate("id=>window.__T.onNode(id)", p['id']); page.wait_for_timeout(300)
                        out['order'] += [x[0] for x in wait_map() if x[0]]
                        label = [mm[0] for mm in p['menu'] if mm[1] == vid][0]
                        page.evaluate("""l=>{var b=[].slice.call(document.querySelectorAll('#panel button'));for(var i=0;i<b.length;i++)if(b[i].textContent.indexOf(l)>=0){b[i].click();return}}""", label)
                    elif page.evaluate("id=>!!(window.HOTEL1225&&(HOTEL1225.IN[id]||HOTEL1225.data.h[id]))", p['id']):
                        open_hotel(p['id'], vid)
                    else:
                        page.evaluate("id=>{if(window.__T.G.view!=='map')OM198.showMap();window.__T.onNode(id)}", p['id'])
                    page.wait_for_timeout(300)
                    if SHOTS and k == 0:
                        page.wait_for_timeout(700); page.screenshot(path=os.path.join(SHOTS, 'scene_%s.png' % vid))
                    if vid == 'doh_dep_plane':
                        try:
                            with page.expect_navigation(timeout=120000): lines = wait_map(120)
                        except SystemExit:
                            raise
                        except Exception:
                            pass
                        settled(page); out['after_plane_url'] = page.url
                        out['world'] = page.evaluate("()=>JSON.parse(localStorage.getItem('kanpe-world-v1')||'null')")
                        out['save'] = page.evaluate("()=>JSON.parse(localStorage.getItem('kanpe-tour-save-v1')||'null')")
                        break
                    lines = wait_map()
                    for (v, msg) in lines: out['npc_lines'].setdefault(v, []).append(msg)
                    out['order'] += sorted(set(x[0] for x in lines if x[0]), key=[x[0] for x in lines].index)
                    if m == 'arr' and p['id'] == 'dride':
                        out['mode_after_ride'] = page.evaluate("()=>window.__T.MODES&&OM198.mode()")   # タスク198: タブの代わりに、いまの MODE
                        page.evaluate("()=>window.__T.setMode('arr')")
        out['errors'] += page.evaluate("()=>window.__errs||[]") if 'world' not in page.url else []
        br.close()
    s = out.get('save') or {}
    out['seen_new'] = sorted(k for k in (s.get('seen') or {}) if k.startswith('doh_'))
    out['ev_fired'] = sorted(((s.get('ev') or {}).get('fired') or {}).keys())
    print(json.dumps({k: out[k] for k in ('tabs', 'errors', 'mode_after_ride', 'after_plane_url', 'world', 'ev_fired')}, ensure_ascii=False, indent=1))
    print('seen doh_* :', len(out['seen_new']))
    print('order:', ' '.join(dict.fromkeys(out['order'])))
    json.dump(out, open('/tmp/doha023_result.json', 'w'), ensure_ascii=False, indent=1)
    miss = [v for v in ('doh_city_h1', 'doh_city_h2', 'doh_city_h3', 'doh_city_h4') if v not in out['seen_new']]
    if miss: raise SystemExit('ホテルの場面が通っていない: ' + ' '.join(miss))   # 2026-12-25: 地図で1つにまとめても、4場面とも通る
    if not (out.get('world') or {}).get('cleared', {}).get('doha') or 'doh_dep_plane' not in out['seen_new']: raise SystemExit('機内のあと、ドーハの印か遊んだ記録が残っていない')


main()
