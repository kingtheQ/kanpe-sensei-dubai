# -*- coding: utf-8 -*-
"""タスク141の検証。使い方: python3 tour-src/tests/test_task141.py [--list]
 A. 聞き返し(onClarify「Sorry, ○○?」(タスク211で全文)と、失敗時の聞き返し)の声が、全ページ・全場面で、その番の話者本人の声。--list で一覧(Markdown)を出す。
 B. 聞き取れなかった単語だけが約2倍・紫・「？」付き。耳学モードでは単語だけ出る。
 C. 相槌: 台本の相手の言葉の言い出しが連続しない(全分岐)。発音後の相槌は、直前とも前後の台詞とも重ならない。
Azure は全部にせもの。実機の聞こえ方は未確認。"""
import os, sys, re, json, glob, collections
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, 'flow025'))
sys.dont_write_bytecode = True
from play import serve, ROOT
from playwright.sync_api import sync_playwright
bad = []
def chk(n, ok, v=''):
    print(('OK  ' if ok else 'NG  ') + n, v if v != '' else '')
    if not ok: bad.append(n)

# ---- 相槌の言い出しと、台本の並び ----
NORM = {'ok': 'okay', 'alright': 'all right', 'thanks': 'thank you'}
ACK = re.compile(r"^\s*(?:(?:oh|ah),\s*)?(okay|ok|sure thing|with pleasure|that's right|all set|please do|how kind|sure|i see|right|got it|noted|of course|all right|alright|understood|very well|certainly|very good|good|great|perfect|yes|thank you|thanks|no problem|wonderful|lovely|nice|excellent|absolutely|no worries)(?=\s*[.!,]|\s+(?:then|so much|very much)[.!,])", re.I)
def key(s):
    m = ACK.match(s or '')
    return NORM.get(m.group(1).lower(), m.group(1).lower()) if m else None
def variants(n):
    out = [n.get('n')]
    for k in ('by', 'tod'): out += [v.get('n') for v in (n.get(k) or {}).values() if isinstance(v, dict)]
    out += [v.get('n') for v in n.get('vr') or []]
    return [x for x in out if x]
def rn(r): return (r.get('n') if isinstance(r, dict) else r[0]) if r else None
def reps(y):
    out = [rn(y.get('rep'))]
    for o in y.get('opts') or []:
        out.append(rn(o.get('rep'))); t = o.get('then')
        if t: out += [t.get('n'), rn(t.get('rep'))]
    return [x for x in out if x]
def turns(L): return [(L[i], L[i + 1]) for i in range(0, len(L) - 1) if 'n' in L[i] and 'y' in L[i + 1]]
def pairs(L):
    T = turns(L)
    for i, (n, y) in enumerate(T):
        R = reps(y)
        for r in R:
            for a in variants(n): yield a, r
        for o in y.get('opts') or []:
            t = o.get('then')
            if t and t.get('rep'): yield t['n'], rn(t['rep'])
        if i + 1 < len(T):
            tails = list(R)
            if not R or (not y.get('rep') and any(not o.get('rep') for o in y.get('opts') or [])): tails += variants(n)
            for a in tails:
                for b in variants(T[i + 1][0]): yield a, b

HOOK = "requestAnimationFrame(frame);\n})();"
EXPOSE = "window.__T={G:G,DLG:DLG,PREF:PREF,PBY:PBY,AZV:AZV_OR,startVid:startVid,applyCtx:applyCtx,onClarify:onClarify,onFail:onFail,pickAck:pickAck,ackKey:ackKey};"
INIT = """
window.__CARDALL=1;window.__GAP213OLD=1;window.__errs=[];window.addEventListener('error',function(e){window.__errs.push(String(e.message))});
window.__spoken=[];try{speechSynthesis.speak=function(u){window.__spoken.push(u.text)};speechSynthesis.cancel=function(){}}catch(e){}
window.SpeechSDK={SpeechConfig:{fromAuthorizationToken:function(){return {}}},SpeechSynthesisOutputFormat:{Audio24Khz48KBitRateMonoMp3:1},ResultReason:{SynthesizingAudioCompleted:9},
 SpeechSynthesizer:function(){this.speakSsmlAsync=function(s,ok){setTimeout(function(){ok({reason:9,audioData:new ArrayBuffer(64)})},1)};this.close=function(){}}};
window.Audio=function(){var me=this;me.pause=function(){};me.play=function(){return Promise.resolve()}};
"""
def hooked(route):
    r = route.fetch(); b = r.text()
    if HOOK in b: b = b.replace(HOOK, EXPOSE.replace('AZV_OR', "(typeof AZV!=='undefined'?AZV:null)") + HOOK, 1)
    route.fulfill(response=r, body=b)
PAGES = ['dubai/index.html'] + sorted(os.path.relpath(p, ROOT) for p in glob.glob(ROOT + '/tour/**/index.html', recursive=True))
# 画面を動かさず、その場で聞き返して、声の経路(AZV.who → voiceOf)を記録する
VOICEJS = """()=>{var T=__T,G=T.G,out=[],seen={};if(!T.AZV)return null;
 var calls=[],who=T.AZV.who;T.AZV.who=function(text,p,w){var r=who.apply(this,arguments);calls.push({t:text,w:w||'',sp:r});return r};
 Object.keys(T.DLG).forEach(function(vid){var d=T.DLG[vid];try{T.startVid({id:'x',name:'x',tip:['',''],v:[],cam:0},vid,'ev')}catch(e){out.push({vid:vid,err:String(e)});return}
  (G.scene.turns||[]).forEach(function(tn,i){if(tn.diag||d.freetalk||d.camp78)return;
   if(tn.ctx)T.applyCtx(tn.ctx);G.ti=i;var sp=G.scene.lastSp||'(なし)';if(seen[vid+'|'+sp])return;seen[vid+'|'+sp]=1;
   function one(fn){calls.length=0;G.view='scene';G.tries=0;G.camp=null;fn();var c=calls[0]||{};var vo=T.AZV.voiceOf(c.sp);return {t:c.t,w:c.w,sp:c.sp,v:vo?vo.v:''}}
   var line=(function(){var vo=T.AZV.voiceOf(G.scene.lastSp);return vo?vo.v:''})();
   var a=one(function(){T.onClarify('cross','close',tn)}),b=one(function(){T.onFail()});
   out.push({vid:vid,sp:G.scene.lastSp||'',line:line,clar:a,fail:b})})});
 return out}"""
LIST = []
with sync_playwright() as pw:
    srv = serve(ROOT); base = 'http://127.0.0.1:%d' % srv.server_address[1]
    br = pw.chromium.launch(args=['--no-sandbox'])
    scripts = {}; nclar = 0; wrong = []; ackbad = []; nack = 0
    for pg in PAGES:
        ctx = br.new_context(viewport={'width': 390, 'height': 780}); ctx.add_init_script(INIT); q = ctx.new_page(); errs = []
        q.on('pageerror', lambda e: errs.append(str(e)[:160])); q.route('**/index.html*', hooked)
        q.goto(base + '/' + pg + '?check=1&fr=quiet&mr=0'); q.wait_for_timeout(900)
        D = q.evaluate("()=>JSON.parse(JSON.stringify(__T.DLG))")
        for vid, s in D.items(): scripts.setdefault((vid, json.dumps(s['lines'], sort_keys=True)), (pg, vid, s['lines']))
        # 発音後の相槌: 全場面の全部の番で1回ずつ選ぶ
        r = q.evaluate("""()=>{var T=__T,G=T.G,bad=[],n=0,last=[];Object.keys(T.DLG).forEach(function(vid){try{T.startVid({id:'x',name:'x',tip:['',''],v:[],cam:0},vid,'ev')}catch(e){return}
          var S=G.scene;S.turns.forEach(function(t,i){G.ti=i;var a=T.pickAck(),k=T.ackKey(a);n++;var N=S.turns[i+1];
           var near=[T.ackKey(t.npc),T.ackKey(t.rep&&t.rep.n),(N&&!t.rep)?T.ackKey(N.npc):''];
           if(!k||near.indexOf(k)>=0||last.indexOf(k)>=0)bad.push([vid,i,a]);last.push(k);if(last.length>6)last.shift()})});return {n:n,bad:bad.slice(0,5),nb:bad.length}}""")
        nack += r['n']
        if r['nb']: ackbad.append((pg, r['nb'], r['bad']))
        # 声
        q.evaluate("()=>{__T.PREF.voice=100;__T.PREF.silent=0}")
        v = q.evaluate(VOICEJS)
        if v is not None:
            for x in v:
                if 'err' in x: continue
                nclar += 1
                a, b = x['clar'], x['fail']
                ok = a['t'] == 'Sorry, cross?' and a['w'] == 'npc' and a['sp'] == (x['sp'] or None) and a['v'] == x['line'] and b['sp'] == (x['sp'] or None) and b['v'] == x['line']
                if not ok: wrong.append((pg, x['vid'], x['sp'], x['line'], a, b))
                LIST.append((pg, x['vid'], x['sp'], x['line'] or '(端末の声)'))
        ctx.close()
    chk('A1 聞き返し2種(単語の聞き返し・失敗の聞き返し)の声が話者本人の声(%d件=場面×話者。ドバイ本編は端末の声のみで対象外)' % nclar, nclar > 300 and not wrong, wrong[:4])

    # ---- B. 表示 ----
    for mode, want in ((0, 'Sorry, cross?'), (2, 'cross?')):
        for w, h in ((390, 780), (320, 568)):
            ctx = br.new_context(viewport={'width': w, 'height': h}); ctx.add_init_script(INIT); q = ctx.new_page(); q.route('**/index.html*', hooked)
            q.goto(base + '/tour/doha/index.html?check=1'); q.wait_for_timeout(900)
            q.evaluate("(m)=>{__T.PREF.mode=m;__T.PREF.silent=0;document.getElementById('mapView').hidden=true;document.getElementById('sceneView').hidden=false;__T.startVid({id:'x',name:'x',tip:['',''],v:[],cam:0},'doh_immig1','ev');__T.onClarify('cross','close',__T.G.scene.turns[0])}", mode)
            q.wait_for_timeout(200)
            r = q.evaluate("""()=>{var p=document.getElementById('msgText'),s=p.querySelectorAll('.clw');var e=s[0],c=getComputedStyle(e);
              return {all:p.textContent,n:s.length,t:e.textContent,ratio:parseFloat(c.fontSize)/parseFloat(getComputedStyle(p).fontSize),color:c.color,fit:p.scrollWidth<=p.clientWidth+1}}""")
            chk('B(m%d %dx%d) 単語だけが約2倍・紫・「?」付き(全文「%s」)・はみ出しなし' % (mode, w, h, want),
                r['all'] == want and r['n'] == 1 and r['t'] == 'cross?' and 1.9 <= r['ratio'] <= 2.1 and r['color'] == 'rgb(199, 155, 255)' and r['fit'], r)
            if os.environ.get('SHOT'): q.screenshot(path='%s/clar_m%d_%d.png' % (os.environ['SHOT'], mode, w))
            ctx.close()
    br.close()

# ---- C. 相槌 ----
cons = []; cnt = collections.Counter(); uniq = {}
for pg, vid, L in scripts.values():
    for n, y in turns(L):
        for t in variants(n) + reps(y): uniq[(vid, t)] = key(t)
    cons += [(vid, a, b) for a, b in pairs(L) if key(a) and key(a) == key(b)]
cnt.update(k for k in uniq.values() if k)
chk('C1 台本: 相手の言葉の言い出しの相槌が連続しない(%d場面・%d台詞・全分岐)' % (len(scripts), len(uniq)), not cons, cons[:4])
chk('C2 「Of course」で始まる台詞は15本以下', cnt['of course'] <= 15, cnt['of course'])
chk('C3 発音後の相槌(%d回選んだ): 直前6回・前後の台詞と同じものが出ない' % nack, not ackbad, ackbad[:3])
G = open(os.path.join(ROOT, 'guam', 'index.html'), encoding='utf-8').read()
gc = []
for m in re.finditer(r'["\']?turns["\']?\s*:\s*\[', G):
    i = m.end(); depth = 1
    while depth and i < len(G): depth += {'[': 1, ']': -1}.get(G[i], 0); i += 1
    L = [a or b for a, b in re.findall(r'(?<![A-Za-z])"?npc"?\s*:\s*(?:"((?:[^"\\]|\\.)*)"|\'((?:[^\'\\]|\\.)*)\')', G[m.end():i])]
    gc += [(a, b) for a, b in zip(L, L[1:]) if key(a) and key(a) == key(b)]
chk('C4 グアム編: 台本の連続0・発音後の相槌は pickAck を使う', not gc and 'var th=pickAck()' in G and 'THANKS[Math.floor(Math.random()*THANKS.length)]' not in G, gc[:3])
print('    相槌で始まる台詞の数:', cnt.most_common())
if '--list' in sys.argv:
    json.dump(LIST, open(os.environ.get('LIST', '/tmp/141_voices.json'), 'w'), ensure_ascii=False)
print('\nNG: %d件 %s' % (len(bad), bad) if bad else '\n全部OK')
sys.exit(1 if bad else 0)
