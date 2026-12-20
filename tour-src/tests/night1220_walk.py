# -*- coding: utf-8 -*-
"""全都市の夜間テスト(2026-12-20): 1ページの全場面を、実ブラウザ(ヘッドレス)のチェックモードで最初から最後まで通し、
スクリーンショットと記録(進行・声・絵・文字・音)を残す。地図も写す(光る場所・鍵・スタンプ・札の重なり・出発の開き方)。
使い方: python3 -I tour-src/tests/night1220_walk.py <ページ> [--limit N] [--out DIR]
  <ページ> は tour/ の下のフォルダ名(newyork など)。ナイロビ・羽田のページは tour (= tour/index.html)。
出力: DIR/<ページ>/walk.json と shots/*.jpg、map/*.png。
音声認識は「カンペの語をそのまま返す」偽物。Azure は ?azv=off で使わない(声の名前は AZV.trace の割り当てで読む)。
マイク・実機の聞こえ方・実際の声の音は確認できない。リポジトリの生成物(tour/)は書き換えない。"""
import os, re, sys, json, time, threading, http.server, socketserver
from playwright.sync_api import sync_playwright
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PAGE = sys.argv[1]
PART = sys.argv[sys.argv.index('--part') + 1] if '--part' in sys.argv else '1/1'
PI, PN = [int(x) for x in PART.split('/')]
LIMIT = int(sys.argv[sys.argv.index('--limit') + 1]) if '--limit' in sys.argv else 0
OUTD = sys.argv[sys.argv.index('--out') + 1] if '--out' in sys.argv else os.path.join(ROOT, 'night-out')
OUT = os.path.join(OUTD, PAGE + ('' if PN == 1 else '-p%d' % PI)); os.makedirs(os.path.join(OUT, 'shots'), exist_ok=True); os.makedirs(os.path.join(OUT, 'map'), exist_ok=True)
URLP = '/tour/index.html' if PAGE == 'tour' else '/tour/%s/index.html' % PAGE
class Q(socketserver.ThreadingMixIn, http.server.HTTPServer): daemon_threads = True
class H(http.server.SimpleHTTPRequestHandler):
    def __init__(s, *a, **k): super().__init__(*a, directory=ROOT, **k)
    def log_message(s, *a): pass
srv = Q(('127.0.0.1', 0), H); threading.Thread(target=srv.serve_forever, daemon=True).start(); BASE = 'http://127.0.0.1:%d' % srv.server_address[1]
HOOK = "requestAnimationFrame(frame);\n})();"
EXP = ['G', 'PBY', 'DLG', 'PLACES', 'startVid', 'save', 'artIdFor', 'ARTFAIL', 'ART', 'MODES', 'MODE', 'showMap', 'refreshMap', 'storeSave', 'lockedPlace', 'AMB236', 'AZV']
INJ = "window.__T={};" + "".join("try{__T.%s=%s}catch(e){}" % (k, k) for k in EXP) + "window.__T.getMODE=function(){try{return MODE}catch(e){return null}};"
def hooked(route):
    r = route.fetch(); b = r.text()
    if HOOK in b: b = b.replace(HOOK, INJ + HOOK, 1)
    route.fulfill(response=r, body=b)
INIT = (r"""window.__errs=[];window.addEventListener('error',function(e){window.__errs.push(String(e.message).slice(0,200))});window.__sp=[];window.__snd=[];window.__dr={};
try{speechSynthesis.speak=function(u){try{window.__sp.push({t:u.text,r:Math.round(u.rate*100)/100,lang:u.lang||'',vn:(u.voice&&u.voice.name)||'',at:performance.now()})}catch(e){}setTimeout(function(){if(u.onend)u.onend({})},8)};speechSynthesis.cancel=function(){}}catch(e){}
(function(){function FS(){}FS.prototype.start=function(){var me=this;try{setTimeout(function(){try{(window.__mic=window.__mic||[]).push({d:window.__AMB?__AMB.duck():null,w:window.__AMB?__AMB.want():null})}catch(e){}},150)}catch(e){}setTimeout(function(){var t=[].map.call(document.querySelectorAll('.cue .w'),function(x){return x.textContent}).join(' ');
if(!t.replace(/\s/g,'')){for(var i=window.__sp.length-1;i>=0;i--){if(window.__sp[i].r===.8){t=window.__sp[i].t;break}}}
if(!t.replace(/\s/g,'')&&window.__T&&__T.G&&__T.G.scene){try{var T=__T.G.scene.turns[__T.G.ti];t=String((T&&T.cue)||'').replace(/[*]/g,'')}catch(e){}}
if(me.onstart)try{me.onstart({})}catch(e){}if(me.onaudiostart)try{me.onaudiostart({})}catch(e){}
var rs=[{transcript:t,confidence:.9}];rs.isFinal=true;if(me.onresult)me.onresult({results:[rs],resultIndex:0});setTimeout(function(){if(me.onend)me.onend({})},20)},300)};
FS.prototype.abort=FS.prototype.stop=function(){};window.SpeechRecognition=FS;window.webkitSpeechRecognition=FS})();
(function(){var d0=CanvasRenderingContext2D.prototype.drawImage;CanvasRenderingContext2D.prototype.drawImage=function(im){try{if(this.canvas&&this.canvas.id==='sceneA'&&im&&im.src){var k=im.src.split('/').pop();window.__dr[k]=(window.__dr[k]||0)+1}}catch(e){}return d0.apply(this,arguments)}})();
(function(){var P=HTMLMediaElement.prototype.play;HTMLMediaElement.prototype.play=function(){try{window.__snd.push({k:'media',src:String(this.currentSrc||this.src||'').split('/').pop().slice(0,80),at:performance.now()})}catch(e){}return P.apply(this,arguments)}})();
try{localStorage.setItem('kanpe-set-v1',JSON.stringify({v:1,vmode:'pick'}))}catch(e){}
""")
J = json.dumps
STATE = """()=>{var T=window.__T||{},G=T.G||{},S=G.scene,p=document.getElementById('panel'),m=document.getElementById('msgText');
 var dq=[].slice.call(document.querySelectorAll('#panel .dq')).filter(function(b){return b.offsetParent!==null});
 return {view:G.view||null,ph:G.phase||null,ti:(G.ti==null?null:G.ti),vid:S?S.vid:null,n:S&&S.turns?S.turns.length:null,
  msg:m?m.textContent.slice(0,120):'',pan:p?p.innerText.slice(0,400):'',go:!!document.querySelector('.btn.go'),jc:document.querySelectorAll('.jcard').length,dq:dq.map(function(b){return {t:b.innerText.slice(0,120),img:b.querySelectorAll('img,svg,canvas').length}}),
  body:document.body.innerText.slice(0,6000),sp:window.__sp.length,tr:(__T.AZV&&__T.AZV.trace?__T.AZV.trace.length:0)}}"""
BANNED = re.compile('復習|テスト|測定')
def jp(s): return bool(re.search(r'[\u3040-\u30ff\u3400-\u9fff]', s or ''))

sys.path.insert(0, os.path.join(ROOT, 'tour-src')); sys.dont_write_bytecode = True
import data as _data
IDS = [x['id'] for x in _data.D]
CODE = {'tour': ('nbo', 'hnd', 'sage', 'ticket', 'win', 'camp'), 'doha': ('doh',), 'rovaniemi': ('rvn',), 'athens': ('ath',), 'rome': ('rom',), 'zurich': ('zur',), 'frankfurt': ('fra',),
        'london': ('lon',), 'lisbon': ('lis',), 'newyork': ('nyc',), 'honolulu': ('hnl', 'hon'), 'sydney': ('syd',), 'singapore': ('sin',), 'bangkok': ('bkk',)}[PAGE]
def mine(v): return any(v.startswith(c + '_') or v.startswith('fr_' + c + '_') for c in CODE)
def scene_list(pg):
    got = pg.evaluate("""()=>{var T=__T,out=[],seen={};Object.keys(T.PBY||{}).forEach(function(k){var p=T.PBY[k];(p.v||[]).forEach(function(v){if(!seen[v]){seen[v]=1;out.push([v,k])}})});
      Object.keys(T.DLG||{}).forEach(function(v){if(!seen[v]){seen[v]=1;out.push([v,null])}});return out}""")
    ids = set(IDS)
    return [x for x in got if mine(x[0]) and (x[0] in ids or x[1])]

def open_page(br, w=430, h=900, check=True, extra=''):
    ctx = br.new_context(viewport={'width': w, 'height': h}); ctx.add_init_script(INIT)
    pg = ctx.new_page(); errs = []; pg.on('pageerror', lambda e: errs.append(str(e)[:200]))
    def rt(r):
        u = r.request.url
        if '127.0.0.1' not in u: r.abort(); return
        if re.search(re.escape(URLP) + r'(\?.*)?$', u): hooked(r); return
        r.continue_()
    pg.route('**/*', rt)
    pg.goto(BASE + URLP + ('?check=1&azv=off' if check else '?azv=off') + extra); pg.wait_for_timeout(1300)
    pg.errs = errs
    return ctx, pg

def shot(pg, name):
    p = os.path.join(OUT, 'shots', name + '.jpg')
    try: pg.screenshot(path=p, type='jpeg', quality=62); return os.path.relpath(p, OUT)
    except Exception as e: return None

def walk(br, v, plid):
    ctx, pg = open_page(br)
    rec = dict(vid=v, place=plid, done=False, stuck=None, turns=0, nturns=None, shots={}, nudges=[], banned=[], cuejp=[], opts=[], errs=[], trace=[], sp=[], dr={}, art=None, artfail=[], snd=[], amb=None)
    try:
        ok = pg.evaluate("([v,pid])=>{var T=__T,pl=pid?T.PBY[pid]:null;if(!pl){var k=Object.keys(T.PBY)[0];pl=T.PBY[k]}if(!T.DLG[v])return 'nodlg';T.save.seen={};T.save.go={};T.startVid(pl,v,'ev');return 'ok'}", [v, plid])
        if ok != 'ok': rec['stuck'] = 'start:' + str(ok); return rec
        pg.wait_for_timeout(1600)
        rec['shots']['intro'] = shot(pg, v + '_0intro')
        t0 = time.time(); last_sig = None; last_t = time.time(); maxti = -1; got_turn = False; got_cue = False; nudge_i = 0
        while time.time() - t0 < 150:
            pg.wait_for_timeout(120)
            try: st = pg.evaluate(STATE)
            except Exception as e: rec['errs'].append('eval:' + str(e)[:120]); break
            if st['view'] == 'map' or (st['vid'] is None and st['view'] != 'scene'):
                rec['done'] = True; break
            if st['vid'] and st['vid'] != v and not rec.get('chain'): rec['chain'] = st['vid']
            if st['n'] is not None: rec['nturns'] = st['n']
            if st['ti'] is not None and st['ti'] > maxti: maxti = st['ti']
            for m in BANNED.findall(st['body']):
                ctxs = [x for x in st['body'].split('\n') if m in x][:2]
                for c in ctxs:
                    if c not in rec['banned']: rec['banned'].append(c[:80])
            if st['ph'] == 'npc' and not got_turn and (st['ti'] or 0) >= 0:
                pg.wait_for_timeout(700); rec['shots']['turn'] = shot(pg, v + '_1turn'); got_turn = True
                rec['amb'] = pg.evaluate("()=>window.__AMB?{want:__AMB.want(),now:__AMB.now(),duck:__AMB.duck()}:null")
            if st['ph'] == 'cue' and 'amb_cue' not in rec:
                pg.wait_for_timeout(450); rec['amb_cue'] = pg.evaluate("()=>window.__AMB?{want:__AMB.want(),now:__AMB.now(),duck:__AMB.duck()}:null")
            if st['ph'] == 'cue':
                cj = pg.evaluate("()=>{try{var T=__T.G.scene.turns[__T.G.ti];return [T.cueJp||'',T.npcJp||'']}catch(e){return ['','']}}")
                pan = st['pan']
                if cj[0] and len(cj[0]) >= 3 and cj[0][:12] in pan and cj[0] not in rec['cuejp']: rec['cuejp'].append(cj[0][:60])
                if not got_cue: pg.wait_for_timeout(300); rec['shots']['cue'] = shot(pg, v + '_2cue'); got_cue = True
            if st['ph'] == 'opts' and st['dq']:
                sp0 = pg.evaluate("()=>window.__sp.map(function(x){return x.t})"); n0 = len(sp0)
                pg.wait_for_timeout(900)
                sp1 = pg.evaluate("()=>window.__sp.map(function(x){return x.t})")
                tr1 = pg.evaluate("()=>(__T.AZV&&__T.AZV.trace?__T.AZV.trace.slice(-3):[])")
                opts = [d['t'].replace('▶', '').strip() for d in st['dq']]
                read_before = [t for t in sp1[n0:] if any(o[:20] and o[:20] in t for o in opts)]
                if 'opts' not in rec['shots']: rec['shots']['opts'] = shot(pg, v + '_3opts')
                pick = opts[0]
                try: pg.evaluate("()=>{var b=[].slice.call(document.querySelectorAll('#panel .dq')).filter(function(b){return b.offsetParent!==null})[0];b.click()}")
                except Exception: pass
                pg.wait_for_timeout(1500)
                sp2 = pg.evaluate("()=>window.__sp.map(function(x){return x.t})")
                tr2 = pg.evaluate("()=>(__T.AZV&&__T.AZV.trace?__T.AZV.trace.map(function(x){return x.t}):[])")
                after = [t for t in sp2[len(sp1):] + tr2[-4:] if pick[:20] and pick[:20].replace('*', '') in t.replace('*', '')]
                rec['opts'].append(dict(ti=st['ti'], opts=opts, imgs=[d['img'] for d in st['dq']], read_before=read_before[:2], spoken_after=bool(after)))
                last_t = time.time(); continue
            if st['ph'] == 'words':
                a = pg.evaluate("""()=>{try{var en=(document.querySelector('#panel .prompt .en')||{}).textContent||'';var ws=__T.G.scene.words||[],ans=null;
                  for(var i=0;i<ws.length;i++)if(ws[i][0]===en){ans=ws[i][2];break}
                  var bs=[].slice.call(document.querySelectorAll('#panel button')).filter(function(b){return b.offsetParent!==null});
                  for(var j=0;j<bs.length;j++)if(ans&&bs[j].innerText.trim()===ans){bs[j].click();return 'ok'}
                  if(bs.length){bs[0].click();return 'first'}return 'none'}catch(e){return 'err'}}""")
                rec.setdefault('words', []).append(a); pg.wait_for_timeout(500); last_t = time.time(); continue
            if st['jc']:
                n0 = pg.evaluate("()=>window.__sp.length"); pg.wait_for_timeout(700)
                jc = pg.evaluate("()=>[].slice.call(document.querySelectorAll('.jcard')).map(function(c){return {t:c.innerText.replace(/\\s+/g,' ').trim().slice(0,40),ico:(c.querySelector('.ic,.ico,img,svg')?1:0)||(/[\\u{1F300}-\\u{1FAFF}\\u2600-\\u27BF]/u.test(c.innerText)?1:0)}})")
                spk = pg.evaluate("(n)=>window.__sp.slice(n).map(function(x){return x.t})", n0)
                if 'cards' not in rec['shots']: rec['shots']['cards'] = shot(pg, v + '_4cards')
                rec.setdefault('cards', []).append(dict(ti=st['ti'], cards=jc, read_before=[t for t in spk if any(c['t'] and c['t'].split(' ')[-1][:8] in t for c in jc)][:2]))
                pg.evaluate("()=>{var c=document.querySelectorAll('.jcard')[0];if(c)c.click()}"); last_t = time.time(); continue
            if st['go']:
                pg.evaluate("()=>{var b=document.querySelector('.btn.go');if(b)b.click()}"); pg.wait_for_timeout(200)
            sig = (st['view'], st['ph'], st['ti'], st['msg'], st['pan'][:200], st['sp'], st['tr'])
            if sig != last_sig: last_sig = sig; last_t = time.time(); nudge_i = 0; continue
            idle = time.time() - last_t
            if idle > 5 and nudge_i < 6:
                # 止まって見える: 画面のボタンを順に押してみる(押した記録を残す)
                what = pg.evaluate("""(i)=>{var cand=[].slice.call(document.querySelectorAll('#panel button,#sceneView button,.trip-ov button,[role=dialog] button')).filter(function(b){return b.offsetParent!==null&&!/exit|settings|mapBtn|set/i.test(b.id||'')&&!/setbtn|exit|map/i.test(String(b.className||''))&&!/もどる|せってい|マップ/.test(b.innerText||'')});
                  if(i<cand.length){cand[i].click();return 'btn:'+(cand[i].innerText||cand[i].className).slice(0,30)}var m=document.getElementById('msg');if(m){m.click();return 'msg'}return null}""", nudge_i)
                rec['nudges'].append(dict(ph=st['ph'], ti=st['ti'], what=what, msg=st['msg'][:60])); nudge_i += 1; last_t = time.time() - 3
                continue
            if idle > 5 and nudge_i >= 6:
                rec['stuck'] = dict(ph=st['ph'], ti=st['ti'], msg=st['msg'][:120], pan=st['pan'][:160]); rec['shots']['stuck'] = shot(pg, v + '_9stuck'); break
        else:
            st = pg.evaluate(STATE); rec['stuck'] = dict(ph=st['ph'], ti=st['ti'], msg=st['msg'][:120], pan=st['pan'][:160], why='time'); rec['shots']['stuck'] = shot(pg, v + '_9stuck')
        rec['turns'] = maxti + 1
        info = pg.evaluate("""()=>({tr:(__T.AZV&&__T.AZV.trace)?__T.AZV.trace.slice():[],sp:window.__sp.map(function(x){return [x.t.slice(0,80),x.r,x.lang,x.vn]}),dr:window.__dr,errs:window.__errs,snd:window.__snd,
             fail:Object.keys(__T.ARTFAIL||{}),mic:window.__mic||[]})""")
        rec['trace'] = info['tr']; rec['sp'] = info['sp']; rec['dr'] = info['dr']; rec['errs'] += info['errs'] + pg.errs; rec['snd'] = info['snd'][:30]; rec['artfail'] = info['fail']; rec['mic'] = info['mic'][:20]
        try: rec['art'] = pg.evaluate("([v,pid])=>{try{return __T.artIdFor({vid:v,id:pid})}catch(e){return 'err'}}", [v, plid])
        except Exception: pass
    except Exception as e:
        rec['errs'].append('walker:' + str(e)[:200])
    finally:
        ctx.close()
    return rec

GEOM = """()=>{function R(e){var r=e.getBoundingClientRect();return {l:r.left,t:r.top,r:r.right,b:r.bottom,w:r.width,h:r.height}}
 var lb=[].slice.call(document.querySelectorAll('#omap .om-lbl')).filter(function(e){var r=e.getBoundingClientRect();return r.width>0}),out=[];
 var bs=lb.map(function(e){return {id:(e.closest('[data-id]')||e).getAttribute('data-id')||e.textContent.slice(0,14),t:e.textContent.slice(0,20),r:R(e)}});
 for(var i=0;i<bs.length;i++)for(var j=i+1;j<bs.length;j++){var a=bs[i].r,b=bs[j].r,ox=Math.min(a.r,b.r)-Math.max(a.l,b.l),oy=Math.min(a.b,b.b)-Math.max(a.t,b.t);if(ox>2&&oy>2)out.push([bs[i].t,bs[j].t,Math.round(ox),Math.round(oy)])}
 var mv=document.getElementById('mapView'),mr=mv?mv.getBoundingClientRect():{left:0,right:innerWidth,top:0,bottom:innerHeight};
 var off=bs.filter(function(x){return x.r.l<mr.left-1||x.r.r>mr.right+1}).map(function(x){return x.t});
 return {overlap:out,off:off,n:bs.length}}"""
MAPST = """()=>{try{var O=window.OM198;if(!O)return null;var S=O.states(),sp=O.st.spots.map(function(s){return s.id});
 var stamp=O.st.spots.map(function(s){return +(s.stamp&&s.stamp.getAttribute('opacity')||0)});
 var tap=O.st.spots.map(function(s){var r=s.g.getBoundingClientRect(),x=r.left+r.width/2,y=r.top+r.height/2,e=document.elementFromPoint(x,y);return !!(e&&s.g.contains(e))});
 var names=O.st.spots.map(function(s){return (s.lg&&s.lg.textContent||'').slice(0,24)});
 return {ids:sp,names:names,a:S.a,glow:S.glow,stamp:stamp,tap:tap,mode:__T.getMODE()}}catch(e){return {err:String(e)}}}"""

def map_checks(br):
    res = {}
    modes = []
    ctx, pg = open_page(br)
    try: modes = pg.evaluate("()=>Object.keys(__T.MODES||{})")
    except Exception: pass
    ctx.close()
    res['modes'] = modes
    for (w, h) in [(430, 900), (320, 538)]:
        for chk in (True, False):
            ctx, pg = open_page(br, w, h, check=chk)
            tag = '%s_%dx%d' % ('check' if chk else 'normal', w, h)
            try:
                pg.evaluate("()=>{try{__T.showMap()}catch(e){}}"); pg.wait_for_timeout(700)
                pg.screenshot(path=os.path.join(OUT, 'map', tag + '_0.png'))
                r = dict(geom=pg.evaluate(GEOM), st=pg.evaluate(MAPST), errs=pg.errs[:3])
                if not chk and w == 430:
                    # 通常モード: 光っている所を順に済ませていき、出発まで開くか(光る=行ける、済むと赤いスタンプ・光が減る)
                    steps = []
                    for k in range(60):
                        s = pg.evaluate(MAPST)
                        if not s or s.get('err'): steps.append(dict(err=s)); break
                        bad_glow = [s['ids'][i] for i in s['glow'] if s['a'][i]['lock'] or s['a'][i]['done']]
                        if not s['glow']: steps.append(dict(k=k, end=True, left=[s['ids'][i] for i, a in enumerate(s['a']) if not a['done'] and not a.get('br')])); break
                        i = s['glow'][0]; sid = s['ids'][i]
                        pg.evaluate("(id)=>{var p=__T.PBY[id];if(p){(p.v||[]).forEach(function(v){__T.save.seen[v]=1});try{__T.storeSave()}catch(e){}}try{__T.refreshMap()}catch(e){}try{OM198.render()}catch(e){}}", sid)
                        pg.wait_for_timeout(250)
                        s2 = pg.evaluate(MAPST)
                        steps.append(dict(k=k, spot=sid, name=s['names'][i], glow_before=len(s['glow']), glow_after=len(s2['glow']) if s2 and 'glow' in s2 else None,
                                          stamp=(s2['stamp'][i] if s2 and 'stamp' in s2 else None), still_glow=(i in s2['glow']) if s2 and 'glow' in s2 else None, bad_glow=bad_glow, tap=s['tap'][i]))
                        if k in (0, 3, 8): pg.screenshot(path=os.path.join(OUT, 'map', tag + '_step%02d.png' % k))
                    r['steps'] = steps
                    pg.screenshot(path=os.path.join(OUT, 'map', tag + '_end.png'))
                res[tag] = r
            except Exception as e:
                res[tag] = dict(err=str(e)[:200])
            ctx.close()
    return res

t_start = time.time()
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox', '--autoplay-policy=no-user-gesture-required'])
    ctx, pg = open_page(br)
    SC = scene_list(pg); amb = {}
    try: amb = pg.evaluate("()=>{try{return Object.keys(__T.AMB236||{}).length}catch(e){return -1}}")
    except Exception: pass
    ctx.close()
    print('scenes', len(SC), flush=True)
    SC = SC[PI - 1::PN]
    if LIMIT: SC = SC[:LIMIT]
    out = dict(page=PAGE, started=time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), scenes=[], amb_rows=amb)
    if PI == 1:
        try: out['map'] = map_checks(br)
        except Exception as e: out['map'] = dict(err=str(e)[:200])
    json.dump(out, open(os.path.join(OUT, 'walk.json'), 'w', encoding='utf-8'), ensure_ascii=False)
    for i, (v, plid) in enumerate(SC):
        r = walk(br, v, plid); out['scenes'].append(r)
        print(i, v, 'done' if r['done'] else 'STUCK', r['turns'], '/', r['nturns'], r['stuck'] if r['stuck'] else '', flush=True)
        if i % 5 == 0: json.dump(out, open(os.path.join(OUT, 'walk.json'), 'w', encoding='utf-8'), ensure_ascii=False)
        if time.time() - t_start > 75 * 60: out['cut'] = i + 1; print('time budget cut', flush=True); break
    br.close()
out['secs'] = round(time.time() - t_start)
json.dump(out, open(os.path.join(OUT, 'walk.json'), 'w', encoding='utf-8'), ensure_ascii=False)
print('saved', len(out['scenes']), out['secs'])
