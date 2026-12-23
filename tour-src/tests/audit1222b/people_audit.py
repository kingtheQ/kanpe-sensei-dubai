# -*- coding: utf-8 -*-
"""再訪・出来事の場面に、キング・ルル・話し相手が描かれているかを実ブラウザで全都市しらべる(キング 2026-12-22夜「開いている場所にもう一度行くと誰もいない」)。
  しらべる入り方(地図の場所ごと):
    enc  = 知らない人の声かけ(ENC.stranger。行こうとした場所の絵を借りる)
    fr   = 友達とばったり(ENC.friend)
    re   = 2回目以降に地図から入る(再訪の会話 STALK.place → なければいつもの場面 pickV)。1回目(同じ場面を初めて見るとき)の人物と比べる
  見るもの: #sceneA に描かれた絵の名前(king・lulu・話し相手の絵)と、ページの例外。描画ループが止まっていないか(例外のあとも絵が進むか)。
  使い方: python3 -I -B people_audit.py 出力.json [ページ名 ...] [--shots フォルダ] [--kinds enc,fr,first,re] [--fast]"""
import os, re, sys, json
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); TESTS = os.path.dirname(HERE); ROOT = os.path.dirname(os.path.dirname(TESTS))
sys.path.insert(0, os.path.join(TESTS, 'flow025'))
from play import serve
from playwright.sync_api import sync_playwright
HOOK = "requestAnimationFrame(frame);\n})();"
EXPOSE = "window.__T={ev:function(s){return eval(s)}};"
INIT = ("window.__errs=[];window.addEventListener('error',function(e){window.__errs.push(String(e.message))});"
        "try{speechSynthesis.speak=function(u){setTimeout(function(){if(u.onend)u.onend({})},8)};speechSynthesis.cancel=function(){}}catch(e){}"
        "localStorage.setItem('kanpe-set-v1',JSON.stringify({v:1,vmode:'pick'}));"
        "function FRx(){this.start=function(){};this.stop=function(){};this.abort=this.stop}window.SpeechRecognition=FRx;window.webkitSpeechRecognition=FRx;"
        "window.__dr=null;window.__dn=0;(function(){var o=CanvasRenderingContext2D.prototype.drawImage;CanvasRenderingContext2D.prototype.drawImage=function(im){"
        "try{if(this.canvas.id==='scene')window.__dn0=(window.__dn0||0)+1;if(this.canvas.id==='sceneA'){window.__dn++;if(window.__dr&&im&&im.src){var n=im.src.split('/').slice(-1)[0].replace(/\\.png.*$/,'');window.__dr[n]=1}}}catch(e){}"
        "return o.apply(this,arguments)}})();")
PAGES = ['', 'doha', 'rovaniemi', 'athens', 'rome', 'zurich', 'frankfurt', 'london', 'lisbon', 'newyork', 'honolulu', 'sydney', 'singapore', 'bangkok']
JS_PLACES = """()=>{var T=__T,o=[],seen={};try{Object.keys(T.ev('MODES')).forEach(function(m){(T.ev('MODES')[m].p||[]).forEach(function(q){var p=q&&T.ev('PBY')[q.id];
  if(p&&p.v&&p.v.length&&!p.hub&&!p.school&&!seen[p.id]){seen[p.id]=1;o.push({id:p.id,v:p.v.slice(),m:m})}})})}catch(e){}
  var rv={};try{var D=T.ev('STALK._D()'),c=D.c[Object.keys(D.c)[0]];rv=c.rv||{}}catch(e){}
  var fr=null;try{var F=T.ev('FR.D'),h=T.ev('carlCity()');Object.keys(F.f).forEach(function(c){if(!fr&&F.scn['fr_'+c+'_meet'])fr=c})}catch(e){}
  return {pl:o,rv:rv,fr:fr}}"""
JS_START = """(a)=>{var T=__T;window.__errs.length=0;try{T.ev('showMap()')}catch(e){}
  T.ev('G.evCont=null');var G=T.ev('G'),PBY=T.ev('PBY'),save=T.ev('save'),pl=PBY[a.id];
  try{var mm=T.ev('MODES'),k;if(a.m&&mm[a.m]&&T.ev('MODE')!==a.m)T.ev('MODE='+JSON.stringify(a.m))}catch(e){}
  if(a.k==='enc')return {ok:T.ev('ENC').stranger(a.id)};
  if(a.k==='fr')return {ok:T.ev('ENC').friend(a.id,{fr:a.fr,nomsg:1})};   /* 2026-12-23: 前置きのメッセージ(walkin1222)は飛ばして場面を見る */
  if(a.k==='first'){save.seen[a.v]=0;T.ev('startVid')(pl,a.v,null);return {ok:true}}
  if(a.k==='re'){pl.v.forEach(function(v){save.seen[v]=1});(a.seen||[]).forEach(function(v){save.seen[v]=1});G.view='map';
    var r=false;try{r=T.ev('STALK').place(pl)}catch(e){}if(!r)T.ev('startVid')(pl,T.ev('pickV')(pl),null);return {ok:true,rv:r}}
  return {ok:false}}"""
JS_READ = """()=>{var T=__T,S=T.ev('G.scene'),d=window.__dr||{};window.__dr=null;var cur=null;try{cur=T.ev('ENC').cur()}catch(e){}
  var a=null,cf=null;try{a=T.ev('artIdFor')(S);cf=T.ev('ART')[a]}catch(e){}
  return {vid:S&&S.vid,view:T.ev('G.view'),figs:Object.keys(d).sort(),wk:(cur&&cur.info&&cur.info.wk)||'',errs:window.__errs.slice(0,3),png:(cur&&cur.info&&(cur.info.png||(cur.info.fr&&(function(){try{return T.ev('FR.D').scn['fr_'+cur.info.fr+'_meet'].png}catch(e){return null}})())))||null,art:a,
   kind:cf?(cf.belt?'belt':cf.seat?'seat':cf.meal?'meal':cf.dep?'dep':cf.stage?'stage':cf.hall?'hall':cf.tk?'tk':cf.booths?'booths':'std'):null,
   arterr:(window.__ARTERR&&window.__ARTERR.n)||0,artlast:(window.__ARTERR&&window.__ARTERR.last)||'',lvis:S&&S.d?S.d.lvis:null,sp:S&&S.d&&S.d.sp,who:S&&S.d&&S.d.who}}"""
FAST = False
def run_case(pg, a, shot=None):
    r = pg.evaluate(JS_START, a)
    pg.wait_for_timeout(150 if FAST else 300)
    try: pg.evaluate("()=>{var S=__T.ev('G.scene');if(S)S.artT0=-100}")
    except Exception: pass
    pg.wait_for_timeout(250 if FAST else 500)
    n0 = pg.evaluate('()=>{window.__dr={};return window.__dn}'); pg.wait_for_timeout(120 if FAST else 200)
    n1 = pg.evaluate('()=>window.__dn')
    o = pg.evaluate(JS_READ); o['start'] = r; o['alive'] = n1 > n0
    if shot: pg.wait_for_timeout(1200); pg.screenshot(path=shot)
    return o
def has(figs, w): return any(w in n for n in figs)
def main(out, args):
    global FAST
    shots = None; kinds = None
    if '--fast' in args: FAST = True; args = [x for x in args if x != '--fast']
    if '--kinds' in args: i = args.index('--kinds'); kinds = set(args[i + 1].split(',')); args = args[:i] + args[i + 2:]
    if '--shots' in args: i = args.index('--shots'); shots = args[i + 1]; args = args[:i] + args[i + 2:]; os.makedirs(shots, exist_ok=True)
    pages = [('' if p in ('nbo', 'tour') else p) for p in args] or PAGES
    srv = serve(ROOT); BASE = 'http://127.0.0.1:%d' % srv.server_address[1]; R = {}
    with sync_playwright() as pw:
        br = pw.chromium.launch(args=['--no-sandbox'])
        for page in pages:
            def newpage():
                ctx = br.new_context(viewport={'width': 390, 'height': 750}); ctx.add_init_script(INIT); pg = ctx.new_page()
                pg.route(re.compile(r'https?://(?!127\.0\.0\.1).*'), lambda r: r.abort())
                def hk(route):
                    x = route.fetch(); route.fulfill(response=x, body=x.text().replace(HOOK, EXPOSE + HOOK, 1))
                pg.route(re.compile(r'.*127\.0\.0\.1.*/index\.html.*'), hk)
                pg.goto('%s/tour/%sindex.html?fr=quiet&mr=0' % (BASE, page + '/' if page else '')); pg.wait_for_function('!!window.__T'); pg.wait_for_timeout(500); pg.mouse.click(4, 375)
                return ctx, pg
            ctx, pg = newpage(); info = pg.evaluate(JS_PLACES); pn = page or 'nbo'
            cases = []
            for p in info['pl']:
                cases.append(dict(k='enc', id=p['id'], m=p['m']))
                if info['fr']: cases.append(dict(k='fr', id=p['id'], m=p['m'], fr=info['fr']))
                for v in p['v']: cases.append(dict(k='first', id=p['id'], m=p['m'], v=v))
                rvl = info['rv'].get(p['id']) or []
                for j in range(len(rvl) + len(p['v'])):   # 再訪の会話を順に全部 → 見終わったあとのいつもの場面
                    cases.append(dict(k='re', id=p['id'], m=p['m'], seen=rvl[:j], j=j))
            cases = [a for a in cases if not kinds or a['k'] in kinds]
            for a in cases:
                key = '%s:%s:%s%s' % (pn, a['k'], a['id'], (':' + a['v']) if a.get('v') else (':%d' % a['j']) if 'j' in a else '')
                sp = os.path.join(shots, key.replace(':', '__') + '.png') if shots and a['k'] in ('enc', 'fr') else None
                try: o = run_case(pg, a, sp)
                except Exception as ex: o = {'err': str(ex)[:160], 'alive': False}
                R[key] = o
                if o.get('errs') or o.get('err') or not o.get('alive'):   # 例外で描画ループが止まったページは開き直す
                    ctx.close(); ctx, pg = newpage()
            ctx.close(); print(pn, 'done', len(R), flush=True)
        br.close()
    if out: json.dump(R, open(out, 'w', encoding='utf-8'), ensure_ascii=False, indent=0, sort_keys=True)
    return R
if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2:])
