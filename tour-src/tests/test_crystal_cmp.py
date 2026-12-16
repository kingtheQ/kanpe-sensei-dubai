# -*- coding: utf-8 -*-
"""水晶の聞き比べ(本編の版 と 声の実験室 lab/myvoice-en の改善版。チェックモード専用)の恒常テスト(ヘッドレス)。
使い方: python3 -I tour-src/tests/test_crystal_cmp.py
確かめること:
  A. 入口はチェックモードだけ: 通常モードに聞き比べの画面も入口も無い／ナイロビ以外の都市ページに本体が入らない／check.js の入口は点検パネルの1行だけ。
  B. 本編の水晶を壊さない: crystal.js に足したのは読み取り用の口 cmpApi だけ(水晶の声 'fut'・日本語の声 'ja'・もらった印には触らない)。聞き比べを動かしても、水晶の記録(IndexedDB と セーブ)が変わらない。
  C. 同じ日本語の宣言で2つの版を作る: 日本語の声は同じもの／英語の文も同じ／本編の版は手本そのまま・改善版は手本を1.3倍ゆっくり(24kHz)。
  D. 各版の「作る時間」と「声の速さ」が画面に出る(内訳・毎分の語数2種・鳴らす速さ)。順番はくらべるたびに入れかえる。本編の版は速すぎると再生を遅くし、改善版は作ったあとで毎分150語に寄せる(再生は1倍)。
  E. エラー: 作れなかった回数と理由が出る。片方が失敗しても、もう片方は残る。
  F. 自分の声に聞こえるか: 3つのボタンで答えを数える。「伏せて聞く」でどちらか分からない名前になる。
  G. 続けて聞く: 2つを続けて鳴らす(順番は画面の並びどおり)。
  H. 声と数字は端末の中だけ(IndexedDB kanpe-crystal-cmp-v1)。通信の呼び出しが無い。「くらべた声と記録を消す」(確認つき)で、この置き場ごと消える。
  I. 画面に「録音」「テスト」「測定」「復習」を出さない。
声の出来・実機での速さ・本物のモデルは見ない(声を作る部品は作り物。実機で確認)。"""
import os, re, sys, json
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'flow025'))
from play import serve, INIT, ROOT
from playwright.sync_api import sync_playwright

bad = []
def chk(name, ok, val=''):
    print(('OK  ' if ok else 'NG  ') + name, val if val != '' else '')
    if not ok: bad.append(name)
def rd(rel): return open(os.path.join(ROOT, rel), encoding='utf-8').read()

CITIES = 'doha rovaniemi athens rome zurich frankfurt honolulu sydney singapore newyork lisbon london bangkok'.split()

# ---------- A・B・H(ソース) ----------
cs = rd('tour-src/crystal_cmp.js')
body = cs[cs.index('var CRYSCMP=(function(){'):]
chk('A 聞き比べは window.__CHK が無ければ何もしない(null)', "if(!window.__CHK||!window.CRYS||!CRYS.cmpApi)return null;" in body)
main = rd('tour/index.html')
chk('A ナイロビ(tour/)に本体が入っている', 'var CRYSCMP=(function(){' in main)
for c in CITIES + ['ending']:
    t = rd('tour/%s/index.html' % c)
    chk('A %s に聞き比べの本体は入らない' % c, 'var CRYSCMP=' not in t)
ck = rd('tour-src/check.js')
chk('A 入口は点検パネルの1行だけ', ck.count('CRYSCMP.chkSec(') == 1 and sum(1 for p in os.listdir(os.path.join(ROOT, 'tour-src')) if p.endswith('.js') and p not in ('check.js', 'crystal_cmp.js') and 'CRYSCMP' in rd('tour-src/' + p)) == 0)
chk('B 水晶の声・日本語の声・印・夢の流れに触らない(ソースに書かれていない)',
    not re.search(r"put\('(ja|fut)'|get\('fut'|save\.|storeSave|st\(\)|pocketBtn|clearAll|giveNow|\.take\(|\.ask\(|\.retry\(", body), re.findall(r"put\('(?:ja|fut)'|save\.|storeSave|clearAll", body))
chk('H 通信の呼び出しが無い(fetch / XMLHttpRequest / sendBeacon / WebSocket)', not re.search(r'\bfetch\s*\(|XMLHttpRequest|sendBeacon|WebSocket|EventSource', body))
chk('H 読みこむのは同じサイトの ../ptts/index.js と ../lab/myvoice-en/core.js だけ', body.count('import(') == 1 and body.count("'../ptts/index.js'") == 2 and body.count("'../lab/myvoice-en/core.js'") == 1)
chk('H 保存先は kanpe-crystal-cmp-v1 だけ', "DBN='kanpe-crystal-cmp-v1'" in body and body.count('indexedDB.open(') == 1 and 'localStorage' not in body)
chk('I 画面の文に「録音」「テスト」「測定」「復習」を使わない', not re.search(r'録音|テスト|測定|復習', re.sub(r'/\*.*?\*/', '', body, flags=re.S)))
cj = rd('tour-src/crystal.js')
chk('B crystal.js に足したのは cmpApi の口だけ(読み取りと計算の関数を渡すだけ)',
    cj.count('cmpApi') == 1 and "var CMPAPI={get:get,decode:decode,mono:mono,trim:trim,fitRate:fitRate,wordsN:wordsN,vol:vol,why2jp:why2jp,TEXT:TEXT,PCACHE:PCACHE};" in cj)
core = rd('lab/myvoice-en/core.js')
chk('C 改善版が使う実験室の部品がある(prepRef・paceOut・STRETCH_DEFAULT 1.3・PACE_DEFAULT 150)', all(s in core for s in ('prepRef', 'paceOut', 'STRETCH_DEFAULT = 1.3', 'PACE_DEFAULT = 150')))

# ---------- 偽の声を作る部品(ブラウザの中。早い・決まった長さ) ----------
FAKE = r"""
const w = window;
export class PocketTTS {
  constructor(o){ this.o=o; this.sampleRate=24000; w.__made=(w.__made||0)+1 }
  async load(p){ w.__log.push('load'); w.__cached=true; await new Promise(r=>setTimeout(r,w.__d.load));
    if(w.__fail.load) throw new Error('Failed to fetch flow: 403');
    if(p){ p({label:'flow',loaded:1e6,total:2e6}); p({label:'flow',loaded:2e6,total:2e6}) } }
  async cloneVoice(a,o){ w.__log.push('clone'); w.__clones.push({len:a.length,sr:o.inputSampleRate,sec:a.length/o.inputSampleRate}); await new Promise(r=>setTimeout(r,w.__d.clone)); return 'v:'+w.__clones.length }
  async generate(t,o){ w.__log.push('gen'); w.__texts.push(t); await new Promise(r=>setTimeout(r,w.__d.gen/2));
    if(w.__fail.gen>0){ w.__fail.gen--; throw new Error('Failed to fetch model') }
    const sr=24000, tone=Math.round(sr*.7), gap=Math.round(sr*.12), parts=[new Float32Array(Math.round(sr*.25))];
    for(let k=0;k<12;k++){ const x=new Float32Array(tone); for(let i=0;i<tone;i++) x[i]=Math.sin(i/6)*.3; parts.push(x); parts.push(new Float32Array(gap)) }
    parts.push(new Float32Array(Math.round(sr*.7)));
    for(const p of parts){ o.onChunk(p, {}); }
    await new Promise(r=>setTimeout(r,w.__d.gen/2));
    let n=0; for(const p of parts) n+=p.length; return { rtfx:1.4, genTime:w.__d.gen/1000, audioDuration:n/sr } }
  destroy(){ w.__log.push('destroy') }
}
export function chunksToWavBlob(ch, sr){ let n=0; for(const c of ch) n+=c.length; const b=new ArrayBuffer(44+n*2), v=new DataView(b);
  v.setUint32(0,0x52494646); v.setUint32(8,0x57415645); v.setUint32(40,n*2,true); let o=44; for(const c of ch) for(let i=0;i<c.length;i++){ v.setInt16(o,Math.max(-1,Math.min(1,c[i]))*32767,true); o+=2 }
  return new Blob([b],{type:'audio/wav'}) }
"""
SETUP = r"""
window.__cached=false;try{caches.has=function(){return Promise.resolve(window.__cached)}}catch(e){}
window.__log=[];window.__clones=[];window.__texts=[];window.__fail={load:false,gen:0};window.__d={load:120,clone:80,gen:300};window.__played=[];window.__net=[];
window.Audio=function(u){var me=this;this.src=u;this.playbackRate=1;this.volume=1;this.pause=function(){};
  this.play=function(){window.__played.push({u:u,rate:me.playbackRate,vol:me.volume,t:Date.now()});setTimeout(function(){if(me.onended)me.onended()},60);return Promise.resolve()}};
var _f=window.fetch;window.fetch=function(){window.__net.push(String(arguments[0]));return _f.apply(this,arguments)};
var _x=XMLHttpRequest.prototype.open;XMLHttpRequest.prototype.open=function(m,u){window.__net.push('xhr '+u);return _x.apply(this,arguments)};
"""
# 4秒の日本語の声(正弦波)を WAV で作り、水晶の置き場(kanpe-crystal-v1)の 'ja' に入れる
SEEDJA = r"""async()=>{
  const sr=16000,n=sr*4,b=new ArrayBuffer(44+n*2),v=new DataView(b);
  const s=(o,t)=>{for(let i=0;i<t.length;i++)v.setUint8(o+i,t.charCodeAt(i))};
  s(0,'RIFF');v.setUint32(4,36+n*2,true);s(8,'WAVE');s(12,'fmt ');v.setUint32(16,16,true);v.setUint16(20,1,true);v.setUint16(22,1,true);v.setUint32(24,sr,true);v.setUint32(28,sr*2,true);v.setUint16(32,2,true);v.setUint16(34,16,true);s(36,'data');v.setUint32(40,n*2,true);
  for(let i=0;i<n;i++)v.setInt16(44+i*2,Math.round(Math.sin(i/9)*.4*32767),true);
  await new Promise((ok,ng)=>{const q=indexedDB.open('kanpe-crystal-v1',1);q.onupgradeneeded=()=>{try{q.result.createObjectStore('c')}catch(e){}};
   q.onsuccess=()=>{const tx=q.result.transaction('c','readwrite');tx.objectStore('c').put({buf:b,type:'audio/wav',ms:4000,ts:1},'ja');tx.oncomplete=()=>{q.result.close();ok()};tx.onerror=ng};q.onerror=ng});
  return true}"""
DUMP = r"""async()=>{
  const dbs=(await indexedDB.databases()).map(d=>d.name).sort(), out={dbs};
  for(const name of ['kanpe-crystal-v1','kanpe-crystal-cmp-v1']){ if(!dbs.includes('chk1:'+name)){out[name]=null;continue}
   out[name]=await new Promise(ok=>{const q=indexedDB.open(name,1);q.onsuccess=()=>{const db=q.result;if(!db.objectStoreNames.contains('c')){db.close();ok({});return}
     const tx=db.transaction('c','readonly'),r=tx.objectStore('c').getAllKeys(),r2=tx.objectStore('c').getAll();let ks=[],vs=[];r.onsuccess=()=>ks=r.result;r2.onsuccess=()=>vs=r2.result;
     tx.oncomplete=()=>{db.close();const o={};ks.forEach((k,i)=>{const x=vs[i];o[k]=x&&x.buf?{size:x.buf.byteLength,type:x.type,ms:x.ms,rate:x.rate}:(x&&x.runs?{runs:x.runs.length,pairs:x.pairs}:x)});ok(o)}};q.onerror=()=>ok(null)}) }
  return out}"""
RATE=0.825   # 毎分200語を165語にする倍率(0.82〜0.83)
def route_fake(ctx):
    def h(route): route.fulfill(status=200, content_type='text/javascript', body=FAKE)
    ctx.route(re.compile(r'.*/ptts/index\.js$'), h)

srv = serve(ROOT); base = 'http://127.0.0.1:%d' % srv.server_address[1]
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox', '--autoplay-policy=no-user-gesture-required'])
    ctx = br.new_context(viewport={'width': 390, 'height': 800}); ctx.add_init_script(INIT); ctx.add_init_script(SETUP)
    route_fake(ctx)
    ext = []; posts = []
    ctx.on('request', lambda r: (ext.append(r.url) if not r.url.startswith(base) and not r.url.startswith('data:') and not r.url.startswith('blob:') else None, posts.append((r.method, r.url)) if r.method != 'GET' else None))

    # ---------- A: 通常モードには何も無い ----------
    n = ctx.new_page(); errs = []; n.on('pageerror', lambda e: errs.append(str(e)[:160]))
    n.goto(base + '/tour/'); n.wait_for_timeout(900)
    chk('A 通常モード: CRYSCMP は null で、聞き比べの欄が無い', n.evaluate("()=>window.CRYSCMP===null&&!document.getElementById('chkCrysCmp')&&!document.getElementById('chkBtn')"))
    chk('A 通常モード: 水晶(CRYS)は今までどおり動いている(cmpApi以外の口は変わらない)', n.evaluate("()=>!!window.CRYS&&['jpScene','due','take','ask','retry','has','make','clearAll','chkSec','pocket','state'].every(function(k){return typeof CRYS[k]==='function'})"))
    chk('A 通常モード: ページのエラーが無い', not errs, errs[:2])
    n.close()

    # ---------- チェックモード ----------
    q = ctx.new_page(); perr = []; q.on('pageerror', lambda e: perr.append(str(e)[:200]))
    q.goto(base + '/tour/?check=1'); q.wait_for_timeout(1400)
    chk('A チェックモード: 聞き比べ(CRYSCMP)が動いている', q.evaluate("()=>!!window.CRYSCMP&&typeof CRYSCMP.chkSec==='function'"))
    q.evaluate("()=>document.getElementById('chkBtn').click()"); q.wait_for_timeout(300)
    chk('A 点検パネルに「水晶の聞き比べ」の欄が1つある', q.evaluate("()=>document.querySelectorAll('#chkPan #chkCrysCmp').length===1&&/水晶の聞き比べ/.test(document.getElementById('chkCrysCmp').innerText)"))
    chk('A 水晶の欄(未来の声の水晶)も残っている', q.evaluate("()=>!!document.getElementById('chkCrys')"))
    # 本編の水晶の記録(あとで変わっていないことを見る)。セーブと IndexedDB
    sv0 = q.evaluate("()=>JSON.stringify([window.save&&save.crys||null,Object.keys(localStorage).filter(function(k){return k.indexOf('chk1:')!==0&&k.indexOf('kanpe')===0}).sort()])")
    # 日本語の声がない状態で「くらべる」
    def clk(label):
        return q.evaluate("(t)=>{var b=[].find.call(document.querySelectorAll('#chkCrysCmp button'),function(x){return x.textContent.trim().indexOf(t)===0});if(!b)return false;b.click();return true}", label)
    def sec(): return q.evaluate("()=>document.getElementById('chkCrysCmp').innerText")
    def waitidle(ms=15000):
        q.wait_for_function("()=>!CRYSCMP.state().busy", timeout=ms)
    clk('くらべる'); q.wait_for_timeout(500); waitidle()
    chk('C 日本語の宣言の声が無いときは「先に のこす」と言い、何も作らない', '日本語の宣言の声がありません' in sec() and q.evaluate("()=>__made||0")==0 if False else ('日本語の宣言の声がありません' in sec() and q.evaluate("()=>(window.__made||0)")==0))

    # 日本語の声を入れる(水晶の置き場へ)
    q.evaluate(SEEDJA)
    ext0 = len(ext); posts0 = len(posts); net0 = q.evaluate("()=>window.__net.length")
    crys_before = q.evaluate(DUMP)
    chk('B 前提: 水晶の置き場には日本語の声だけがあり、水晶の声(fut)は無い', sorted((crys_before['kanpe-crystal-v1'] or {}).keys()) == ['ja'], crys_before['kanpe-crystal-v1'])

    # ---------- 1回目のくらべる(順番 A→B) ----------
    q.evaluate("()=>{window.__log.length=0}")
    clk('くらべる'); q.wait_for_timeout(300)
    mid = sec()
    chk('D 作っているあいだ、どの版を何をしているか画面に出る', re.search(r'[AB] (本編の版|改善した版)：', mid) is not None, mid.split('\n')[2:4])
    waitidle()
    st = q.evaluate("()=>CRYSCMP.state()")
    S = st['S']; runs = S['runs']
    chk('D 2つとも作れて、順番は 本編の版 → 改善した版(1回目)', [r['kind'] for r in runs] == ['A', 'B'] and all(r['ok'] for r in runs) and [r['pos'] for r in runs] == [1, 2], [(r['kind'], r['ok']) for r in runs])
    a, b = runs
    clones = q.evaluate("()=>window.__clones"); texts = q.evaluate("()=>window.__texts")
    chk('C 英語の文は2つとも同じ(宣言A 5文・36語)', len(texts) == 2 and texts[0] == texts[1] and len(texts[0].split()) == 36, texts[:1])
    chk('C 声の手本は同じ日本語の声から。本編の版は手本そのまま(元の細かさ)', len(clones) == 2 and clones[0]['sr'] in (44100, 48000, 16000) and abs(clones[0]['sec'] - 4.3) < 0.6, clones[0])
    chk('C 改善版は手本を1.3倍ゆっくり(24kHz)にしてから作る', abs(clones[1]['sr'] - 24000) < 1 and 1.25 < clones[1]['sec'] / clones[0]['sec'] < 1.35 and b['stretch'] == 1.3, [clones[1], b.get('stretch')])
    chk('D 作る時間の内訳が全部ある(読みこみ・手本・英語の声・仕上げ・全部)', all(isinstance(r.get(k), (int, float)) and r[k] >= 0 for r in runs for k in ('loadMs', 'voiceMs', 'genMs', 'postMs', 'totalMs')), a)
    chk('D 内訳が作り物の待ち時間に合う(読みこみ≥100ms・手本≥70ms・英語の声≥280ms)', all(r['loadMs'] >= 100 and r['voiceMs'] >= 70 and r['genMs'] >= 280 for r in runs), [(r['loadMs'], r['voiceMs'], r['genMs']) for r in runs])
    chk('D 全部の時間 ≥ 内訳の合計', all(r['totalMs'] >= r['loadMs'] + r['voiceMs'] + r['genMs'] + r['postMs'] for r in runs), [(r['totalMs'], r['loadMs'] + r['voiceMs'] + r['genMs'] + r['postMs']) for r in runs])
    chk('D 改善版の手本づくり(ゆっくりにする計算)の時間は「声の手本」に入る', b['voiceMs'] >= a['voiceMs'] - 5, [a['voiceMs'], b['voiceMs']])
    chk('D 作った直後の速さは同じ(作り物の声は毎分200語): 本編 %s・改善 %s' % (a['rawWpm'], b['rawWpm']), 190 <= a['rawWpm'] <= 210 and 215 <= b['rawWpm'] <= 245, [a['rawWpm'], b['rawWpm']])
    chk('D 本編の版: 毎分165語をこえたので再生を遅くする(約0.83倍)。鳴る声ぜんたいは毎分165語ぐらい', abs(a['rate'] - 0.825) < 0.006 and 160 <= a['wpmAll'] <= 168, [a['rate'], a['wpmAll']])
    chk('D 改善版: 再生は1倍。作ったあとで、本編の版より遅く寄せた(間 %sms・伸ばし×%s)' % (b['pauseAddMs'], b['paceStretch']), b['rate'] == 1 and b['paceStretch'] > 1 and b['pauseAddMs'] > 0 and b['wpmAll'] < b['rawWpm'] and b['wpmSpeech'] < b['rawWpm'], [b['rate'], b['wpmAll'], b['wpmSpeech']])
    chk('D 改善版のほうが、鳴る声は遅い(毎分 本編%s → 改善%s・話している部分だけ 本編%s → 改善%s)' % (a['wpmAll'], b['wpmAll'], a['wpmSpeech'], b['wpmSpeech']), b['wpmAll'] < a['wpmAll'] and b['wpmSpeech'] < a['wpmSpeech'])
    tbl = q.evaluate("()=>[].map.call(document.querySelectorAll('#crysCmpTbl tr'),function(r){return [].map.call(r.children,function(c){return c.textContent})})")
    names = [r[0] for r in tbl]
    chk('D 画面の表に 作る時間・内訳・声の長さ・速さ(2種)・エラー・自分の声 が並ぶ', all(any(s in n for n in names) for s in ('作る時間(全部)', '声のしくみの読みこみ', '声の手本', '英語の声', '仕上げ', '声の長さ', '速さ(鳴る声ぜんたい)', '速さ(話している部分だけ)', 'エラー', '自分の声に聞こえる')), names)
    chk('D 表の見出しは 本編の版／改善した版', tbl[0] == ['', '本編の版', '改善した版'], tbl[0])
    chk('D 画面の数字は2つの版それぞれに出ている(作る時間・毎分の語数)', all(re.search(r'\d', r[1]) and re.search(r'\d', r[2]) for r in tbl[1:9] if r[0] in ('作る時間(全部)', '速さ(鳴る声ぜんたい)', '速さ(話している部分だけ)')), [r for r in tbl if r[0].startswith('作る時間') or r[0].startswith('速さ')])
    chk('D 先に声のしくみを読みこむ(時間に入れない)。くらべる1回で声の部品は 先読み1＋2版 = 3回作られた', q.evaluate("()=>window.__made")==3, q.evaluate("()=>window.__made"))

    # ---------- 画面の幅(スマホ 320px でも横にはみ出さない) ----------
    q.set_viewport_size({'width': 320, 'height': 700}); q.wait_for_timeout(200)
    ov = q.evaluate("()=>{var s=document.getElementById('chkCrysCmp'),pr=document.getElementById('chkPan'),r=pr.getBoundingClientRect(),o=[];[].forEach.call(s.querySelectorAll('*'),function(x){var b=x.getBoundingClientRect();if(b.width&&(b.right>r.right+1||b.left<r.left-1))o.push(x.tagName+':'+x.textContent.trim().slice(0,12))});var bs=[].filter.call(s.querySelectorAll('button'),function(b){return b.getBoundingClientRect().height<40}).length;return {over:o.slice(0,5),small:bs}}")
    chk('I 幅320pxでも聞き比べの欄は横にはみ出さず、ボタンは高さ40px以上', ov['over'] == [] and ov['small'] == 0, ov)
    q.set_viewport_size({'width': 390, 'height': 800})

    # ---------- G: 続けて聞く ----------
    q.evaluate("()=>{window.__played.length=0}")
    clk('▶ 2つを続けて聞く'); q.wait_for_timeout(1500)
    pl = q.evaluate("()=>window.__played")
    chk('G 続けて2つ鳴る(本編の版 → 改善した版)。本編の版は約0.83倍で、改善版は1倍', len(pl) == 2 and abs(pl[0]['rate'] - 0.825) < 0.006 and pl[1]['rate'] == 1 and pl[1]['t'] >= pl[0]['t'] + 500, pl)
    chk('G 鳴らすのは端末の中の blob: だけ', all(p['u'].startswith('blob:') for p in pl))
    q.evaluate("()=>{window.__played.length=0}")
    clk('▶ 本編の版だけ'); q.wait_for_timeout(300); clk('▶ 改善した版だけ'); q.wait_for_timeout(300)
    pl = q.evaluate("()=>window.__played")
    chk('G 1つずつも聞ける', len(pl) == 2 and abs(pl[0]['rate'] - 0.825) < 0.006 and pl[1]['rate'] == 1, pl)

    # ---------- F: 自分の声に聞こえるか ----------
    def vote(label_prefix, txt):
        return q.evaluate("(a)=>{var rows=[].filter.call(document.querySelectorAll('#chkCrysCmp .row'),function(r){return r.firstChild&&r.firstChild.textContent.indexOf(a[0])===0});if(!rows.length)return false;var b=[].find.call(rows[0].querySelectorAll('button'),function(x){return x.textContent.trim()===a[1]});if(!b)return false;b.click();return true}", [label_prefix, txt])
    chk('F 3つの答えを押せる', vote('本編の版：', '自分の声に聞こえる') and vote('改善した版：', 'すこし似ている') and vote('改善した版：', '別人に聞こえる'))
    v = q.evaluate("()=>CRYSCMP.state().S.votes")
    chk('F 押した数だけ数える', v == {'A': {'yes': 1, 'mid': 0, 'no': 0}, 'B': {'yes': 0, 'mid': 1, 'no': 1}}, v)
    chk('F 表にも出る', '聞こえる 1／すこし似ている 0／別人 0' in sec() and '聞こえる 0／すこし似ている 1／別人 1' in sec())

    # ---------- 2回目: 順番が入れかわる／速さ ----------
    q.evaluate("()=>{window.__log.length=0}")
    clk('くらべる'); waitidle()
    S2 = q.evaluate("()=>CRYSCMP.state().S")
    r2 = S2['runs'][-2:]
    chk('D 2回目は順番が入れかわる(改善した版 → 本編の版)', [r['kind'] for r in r2] == ['B', 'A'] and [r['pos'] for r in r2] == [1, 2] and S2['pairs'] == 2, [(r['kind'], r['pos']) for r in r2])
    chk('D 2回目は声のしくみを先に読みこまない(もう端末にある)=声の部品は2回だけ作られた', q.evaluate("()=>window.__made") == 5, q.evaluate("()=>window.__made"))
    chk('D 中央値が出る(2回成功したので)', '中央値' in sec())

    # ---------- E: エラー ----------
    q.evaluate("()=>{window.__fail.gen=1}")   # 次の声づくりを1回だけ失敗させる(2回目に作る版が失敗)
    clk('くらべる'); waitidle()
    S3 = q.evaluate("()=>CRYSCMP.state()")
    r3 = S3['S']['runs'][-2:]
    chk('E 片方が作れなかったとき、数字に失敗として残る(理由つき)', [r['kind'] for r in r3] == ['A', 'B'] and r3[0]['ok'] is False and r3[1]['ok'] is True and 'fetch' in r3[0]['why'].lower(), [(r['kind'], r['ok'], r.get('why')) for r in r3])
    chk('E 画面に「エラー 1/3回」と、ふつうのことばの理由が出る', re.search(r'エラー\(作れなかった回数\)\s+1/3回\s+声のしくみを読みこめませんでした', sec()) is not None, [l for l in sec().split('\n') if 'エラー' in l])
    chk('E 失敗した版の声は、前にくらべた声が残っていても数字には入れない(中央値は成功分だけ)', q.evaluate("()=>CRYSCMP.state().S.runs.filter(function(r){return r.kind==='A'&&r.ok}).length")==2)
    q.evaluate("()=>{window.__fail.load=true}")
    clk('くらべる'); waitidle()
    r4 = q.evaluate("()=>CRYSCMP.state().S.runs.slice(-2)")
    chk('E 声のしくみの読みこみに失敗しても止まらず、両方の版が失敗として数えられる(理由つき)', len(r4) == 2 and all(r['ok'] is False and '403' in r['why'] for r in r4) and q.evaluate("()=>CRYSCMP.state().busy") is False, r4)
    q.evaluate("()=>{window.__fail.load=false}")
    # 先読み(声のしくみが端末に無い)の失敗は、どちらの版のエラーにも数えず、画面で伝える
    q.evaluate("()=>{window.__cached=false;window.__fail.load=true}")
    nr = q.evaluate("()=>CRYSCMP.state().S.runs.filter(function(r){return r.kind!=='W'}).length")
    clk('くらべる'); waitidle()
    s5 = q.evaluate("()=>CRYSCMP.state()")
    chk('E 先読みに失敗したら、2つの版は作らず、画面で伝える(どちらのエラーにも数えない)', s5['S']['runs'][-1]['kind'] == 'W' and len([r for r in s5['S']['runs'] if r['kind'] != 'W']) == nr and '声のしくみを読みこめませんでした' in sec() and not s5['busy'], sec()[:200])
    q.evaluate("()=>{window.__fail.load=false}")

    # ---------- F: 伏せて聞く ----------
    clk('伏せて聞く：オフ')
    clk('くらべる'); waitidle()
    t_blind = q.evaluate("()=>[].map.call(document.querySelectorAll('#crysCmpTbl tr:first-child th'),function(c){return c.textContent})")
    blind_ui = q.evaluate("()=>[].map.call(document.querySelectorAll('#chkCrysCmp button, #chkCrysCmp .pn, #crysCmpTbl th'),function(x){return x.textContent.trim()}).join('|')")
    chk('F 伏せて聞く: 表・▶・答えの欄の名前が 声1・声2 になり、版の名前は出ない', sorted(t_blind[1:]) == ['声1', '声2'] and '本編の版' not in blind_ui and '改善した版' not in blind_ui and '声1' in blind_ui, blind_ui)
    pe = q.evaluate("()=>CRYSCMP.state().perm")
    q.evaluate("()=>{window.__played.length=0}")
    clk('▶ 2つを続けて聞く'); q.wait_for_timeout(1500)
    pl = q.evaluate("()=>window.__played")
    want = [RATE if k == 'A' else 1 for k in pe]
    chk('G 伏せているときも、画面の並び(声1 → 声2)どおりに続けて鳴る', len(pl) == 2 and all(abs(p['rate'] - w) < 0.006 for p, w in zip(pl, want)), [pl, pe])
    clk('伏せて聞く：オン')
    t_open = q.evaluate("()=>[].map.call(document.querySelectorAll('#crysCmpTbl tr:first-child th'),function(c){return c.textContent})")
    chk('F 伏せるのをやめると名前が戻る', t_open == ['', '本編の版', '改善した版'], t_open)

    # ---------- B: 本編の水晶は変わらない ----------
    crys_after = q.evaluate(DUMP)
    chk('B 水晶の置き場は聞き比べの前後で同じ(日本語の声だけ・水晶の声 fut は作られない)', crys_after['kanpe-crystal-v1'] == crys_before['kanpe-crystal-v1'], crys_after['kanpe-crystal-v1'])
    sv1 = q.evaluate("()=>JSON.stringify([window.save&&save.crys||null,Object.keys(localStorage).filter(function(k){return k.indexOf('chk1:')!==0&&k.indexOf('kanpe')===0}).sort()])")
    chk('B 水晶のセーブ(save.crys・もらった印)と端末の記録は変わらない', sv0 == sv1, [sv0, sv1])
    chk('B 本編の水晶の状態は何も始まっていない(作る・もらう・カバン)', q.evaluate("()=>{var s=CRYS.state();return s.st.ph==='idle'&&!s.has.fut&&!(s.save&&s.save.got)}"))

    # ---------- H: 端末の中だけ・消せる ----------
    d = q.evaluate(DUMP)
    cmp_ = d['kanpe-crystal-cmp-v1']
    chk('H 聞き比べの声と数字は kanpe-crystal-cmp-v1 だけにある(声 A・B・数字 s)', 'chk1:kanpe-crystal-cmp-v1' in d['dbs'] and sorted(cmp_.keys()) == ['A', 'B', 's'] and cmp_['A']['size'] > 1000 and cmp_['B']['size'] > 1000 and abs(cmp_['A']['rate'] - 0.825) < 0.006 and cmp_['B']['rate'] == 1, d)
    GAME = ('fonts.googleapis.com', 'fonts.gstatic.com', 'api.open-meteo.com', 'kanpe-speech-relay')   # ゲーム本体がもともと使う所(声は送らない・聞き比べとは無関係)
    newnet = [u for u in q.evaluate("()=>window.__net")[net0:] if not any(g in u for g in GAME)]
    newext = [u for u in ext[ext0:] if not any(g in u for g in GAME)]
    chk('H 聞き比べの間、通信の呼び出し(fetch / XHR)が0回', newnet == [], newnet[:3])
    chk('H 聞き比べの間、ゲームのほかのサイトへの接続が0(声を作る部品は作り物・計算の部品は同じサイト)', newext == [], newext[:3])
    chk('H 聞き比べの間、声を送る POST などが0', [p for p in posts[posts0:] if not any(g in p[1] for g in GAME)] == [], posts[posts0:][:3])
    clk('くらべた声と記録を消す')
    chk('H 消すボタンは確認つき(1回目では何も消さない)', '消す(声と数字が なくなります)' in sec() and q.evaluate(DUMP)['kanpe-crystal-cmp-v1'] is not None)
    clk('やめる')
    chk('H 「やめる」なら何も消さない', q.evaluate(DUMP)['kanpe-crystal-cmp-v1'] is not None and '消す(声と数字' not in sec())
    clk('くらべた声と記録を消す'); clk('消す(声と数字が'); q.wait_for_timeout(700)
    d2 = q.evaluate(DUMP)
    chk('H 「消す」で、聞き比べの声と数字がこの置き場ごと消える', d2['kanpe-crystal-cmp-v1'] is None and 'chk1:kanpe-crystal-cmp-v1' not in d2['dbs'], d2['dbs'])
    chk('H 日本語の宣言の声(水晶の置き場)は消えない(そちらは「水晶の声を けす」)', sorted((d2['kanpe-crystal-v1'] or {}).keys()) == ['ja'])
    chk('H 消したあと、画面の数字も空になり ▶ も出ない', q.evaluate("()=>{var s=CRYSCMP.state();return s.S.runs.length===0&&!s.have.A&&!s.have.B}") and '▶ 2つを続けて聞く' not in sec())
    txt = sec()
    chk('I 画面に「録音」「テスト」「測定」「復習」が出ない', not re.search(r'録音|テスト|測定|復習', txt), re.findall(r'録音|テスト|測定|復習', txt))
    chk('ページのエラーが無い(チェックモード)', not perr, perr[:2])
    br.close()

print('\n' + ('全部OK' if not bad else 'NG %d件: %s' % (len(bad), bad)))
sys.exit(1 if bad else 0)
