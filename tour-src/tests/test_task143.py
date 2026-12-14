# -*- coding: utf-8 -*-
"""タスク143の検証。使い方: python3 tour-src/tests/test_task143.py [--list]
 A. 吹き出しをタップして聞き直す声: 声の割り当てがある全場面×話者で、話者本人の声の経路で読む(端末の声に落ちない)。
 B. 羽田の機内放送のマイク画面: 客室乗務員の「Perfect! Thank you so much!」「No problem. I will do it myself. Thank you!」が CA 本人(qr_crew / tk_crew)の声。
 C. 相槌の二重防止: 発音後の相槌の直後の台詞が相槌で始まるときは、発音後の相槌を省く。台詞の本文は変えない。
    台本から数えた「省く箇所」と、実際に動かした結果(相槌が鳴らない/鳴る)が一致する。グアム編も同じ。
Azure・マイクは全部にせもの。実機の聞こえ方は未確認。"""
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

HOOK = "requestAnimationFrame(frame);\n})();"
EXPOSE = ("window.__T={G:G,DLG:DLG,PREF:PREF,PBY:PBY,AZV:(typeof AZV!=='undefined'?AZV:null),startVid:startVid,applyCtx:applyCtx,"
          "ackSkip:(typeof ackSkip==='function'?ackSkip:function(){return false}),pickAck:pickAck,onPass:onPass,paTurn:(typeof paTurn==='function'?paTurn:function(){return false})};")
INIT = """
window.__CARDALL=1;window.__GAP213OLD=1;window.__errs=[];window.addEventListener('error',function(e){window.__errs.push(String(e.message))});
window.__spoken=[];try{speechSynthesis.speak=function(u){window.__spoken.push(u.text)};speechSynthesis.cancel=function(){}}catch(e){}
window.SpeechSDK={SpeechConfig:{fromAuthorizationToken:function(){return {}}},SpeechSynthesisOutputFormat:{Audio24Khz48KBitRateMonoMp3:1},ResultReason:{SynthesizingAudioCompleted:9},
 SpeechSynthesizer:function(){this.speakSsmlAsync=function(s,ok){setTimeout(function(){ok({reason:9,audioData:new ArrayBuffer(64)})},1)};this.close=function(){}}};
window.Audio=function(){var me=this;me.pause=function(){};me.play=function(){return Promise.resolve()}};
window.MediaRecorder=function(){this.state='inactive';this.mimeType='audio/webm';this.start=function(){this.state='recording'};
 this.stop=function(){var me=this;me.state='inactive';if(me.ondataavailable)me.ondataavailable({data:new Blob([new Uint8Array(3000)])});setTimeout(function(){if(me.onstop)me.onstop()},1)}};
window.MediaRecorder.isTypeSupported=function(){return true};
try{navigator.mediaDevices.getUserMedia=function(){return Promise.resolve({getTracks:function(){return []}})}}catch(e){}
"""
def hooked(route):
    r = route.fetch(); b = r.text()
    if HOOK in b: b = b.replace(HOOK, EXPOSE + HOOK, 1)
    route.fulfill(response=r, body=b)
TOKRE = re.compile(r'https://kanpe-speech-relay\..*/token$')
def tok_ok(route, req):
    route.fulfill(status=200, content_type='application/json', headers={'access-control-allow-origin': '*'}, body=json.dumps({'token': 'MOCK', 'region': 'eastus', 'expiresInSec': 600}))
def man_404(route, req): route.fulfill(status=404, body='')
def newpage(br, base, pg, q='?check=1&fr=quiet&mr=0', w=390, h=780):
    ctx = br.new_context(viewport={'width': w, 'height': h}); ctx.add_init_script(INIT); p = ctx.new_page()
    p.route(TOKRE, tok_ok); p.route('**/assets/voice/manifest.json', man_404); p.route('**/index.html*', hooked)
    p.goto(base + '/' + pg + q); p.wait_for_timeout(900)
    p.evaluate("()=>{__T.PREF.voice=100;__T.PREF.silent=0}")
    return ctx, p

TOUR = sorted(os.path.relpath(p, ROOT) for p in glob.glob(ROOT + '/tour/**/index.html', recursive=True))

# ---- 相槌の言い出し(実装 ACKHEAD と同じ言葉。台本側から独立に数えるため、ここにも書く) ----
HEAD = re.compile(r"^\s*(?:(?:oh|ah),\s*)?(?:okay|ok|sure thing|sure|certainly|absolutely|of course|all right|alright|right|i see|got it|understood|very well|very good|good|great|excellent|perfect|wonderful|lovely|nice|noted|no problem|no worries|that's right|all set|with pleasure)(?=\s*[.!,]|\s+(?:then|so much|very much)[.!,])", re.I)
def ishead(s): return bool(HEAD.match(s or ''))
def variants(n):
    out = [n.get('n')]
    for k in ('by', 'tod'): out += [v.get('n') for v in (n.get(k) or {}).values() if isinstance(v, dict)]
    out += [v.get('n') for v in n.get('vr') or []]
    return [x for x in out if x]
def rn(r): return (r.get('n') if isinstance(r, dict) else r[0]) if r else None
def turns(L): return [(L[i], L[i + 1]) for i in range(0, len(L) - 1) if 'n' in L[i] and 'y' in L[i + 1]]
def follows(d, i, T):
    """turn i の発音のあと、ふつうに続いて鳴る台詞の候補(分岐・言い分けを全部)。None=省かない場面(演出が入る・最後の番)"""
    n, y = T[i]
    if any(x.get('after') == i for x in d.get('inter') or []): return None
    nxt = variants(T[i + 1][0]) if i + 1 < len(T) else None
    if y.get('rep'): return [rn(y['rep'])]
    if y.get('opts'):
        out = []
        for o in y['opts']:
            if o.get('rep'): out.append(rn(o['rep']))
            elif o.get('then'): out.append(o['then']['n'])
            elif nxt is None: return None
            else: out += nxt
        return out
    return nxt
def plain(n, y):   # 言い分け・選択・時間帯のない、決まった並びの番か
    return not (n.get('by') or n.get('vr') or n.get('tod') or y.get('opts') or y.get('tod'))

# ================= 台本を集める(全ページ) =================
scripts = {}; LIST = []
with sync_playwright() as pw:
    srv = serve(ROOT); base = 'http://127.0.0.1:%d' % srv.server_address[1]
    br = pw.chromium.launch(args=['--no-sandbox'])
    PAGES = ['dubai/index.html'] + TOUR
    for pg in PAGES:
        ctx, p = newpage(br, base, pg)
        D = p.evaluate("()=>JSON.parse(JSON.stringify(__T.DLG))")
        for vid, s in D.items():
            scripts.setdefault((vid, json.dumps(s['lines'], sort_keys=True)), (pg, vid, s))
        ctx.close()

    # ================= C. 台本から数える =================
    always, some, never, total = [], [], [], 0
    det = {}   # (pg, vid, i) -> 期待(省く=True)。決まった並びの番だけ
    for (vid, _), (pg, vid2, s) in scripts.items():
        if s.get('camp78') or s.get('freetalk'): continue
        T = turns(s['lines'])
        for i, (n, y) in enumerate(T):
            if y.get('diag'): continue
            total += 1
            F = follows(s, i, T)
            if not F: never.append((vid, i)); continue
            h = [ishead(x) for x in F]
            (always if all(h) else some if any(h) else never).append((vid, i))
            if any(h): LIST.append((vid, i + 1, 'all' if all(h) else 'some', [x for x in F if ishead(x)][0], len(F), sum(h)))
            if plain(n, y): det[(pg, vid, i)] = all(h)
    print('    番の数 %d: 相槌を必ず省く %d / 分岐・言い分けで省く場合がある %d / 省かない %d' % (total, len(always), len(some), len(never)))
    chk('C1 台本から数えた「発音後の相槌を省く箇所」(世界一周編・ドバイ編・全分岐): 必ず省く=%d・場合により省く=%d' % (len(always), len(some)), len(always) > 0)

    # ---- 実際に動かす: 決まった並びの番で、省く/省かないが台本と一致 ----
    mism = []; nrun = 0; nskip = 0
    by_pg = collections.defaultdict(list)
    for (pg, vid, i), exp in det.items(): by_pg[pg].append((vid, i, exp))
    for pg, items in by_pg.items():
        ctx, p = newpage(br, base, pg)
        res = p.evaluate("""(items)=>{var T=__T,G=T.G,out=[];items.forEach(function(it){var vid=it[0],i=it[1];
          try{T.startVid({id:'x',name:'x',tip:['',''],v:[],cam:0},vid,'ev')}catch(e){return}
          if(!G.scene||!G.scene.turns[i])return;G.ti=i;G.ack=null;out.push([vid,i,T.ackSkip()])});return out}""", [[a, b, c] for a, b, c in items])
        want = dict(((v, i), e) for v, i, e in items)
        for vid, i, got in res:
            nrun += 1; nskip += 1 if got else 0
            if bool(got) != want[(vid, i)]: mism.append((pg, vid, i, got, want[(vid, i)]))
        ctx.close()
    chk('C2 実際に動かして、台本どおり省く/省かない(決まった並びの%d番、うち省く%d)' % (nrun, nskip), nrun > 300 and not mism, mism[:4])

    # ---- onPass の動き: 相槌が鳴らず次の台詞へ / 鳴る ----
    SPY = """(a)=>new Promise(function(res){var T=__T,G=T.G,spoken=[],who=T.AZV.who;T.AZV.who=function(t,p,w){spoken.push(t);return who.apply(this,arguments)};
      T.startVid({id:'x',name:'x',tip:['',''],v:[],cam:0},a[0],'ev');G.ti=a[1];G.ack=a[2]?'Oh, close!':null;G.phase='cue';G.view='scene';spoken.length=0;
      var S=G.scene,T0=S.turns[G.ti],nx=S.turns[G.ti+1];T.onPass();
      setTimeout(function(){T.AZV.who=who;res({spoken:spoken.slice(0,3),next:nx?nx.npc:null,rep:T0.rep?T0.rep.n:null,ti:G.ti})},1300)})"""
    ex_skip = next((k for k, e in det.items() if e and k[0] == 'tour/index.html' and not k[1].startswith('hnd_ev')), None)
    ex_keep = next((k for k, e in det.items() if not e and k[0] == 'tour/index.html' and k[1].startswith('nbo_immig1')), None)
    ctx, p = newpage(br, base, 'tour/index.html')
    THANKS = ["Okay.", "Sure.", "I see.", "Right.", "Got it.", "Of course.", "All right.", "Understood.", "Very well.", "Certainly.", "Noted."]
    if ex_skip:
        r = [p.evaluate(SPY, [ex_skip[1], ex_skip[2], False]) for _ in range(6)]
        first = [x['spoken'][0] if x['spoken'] else None for x in r]
        chk('C3 相槌で始まる台詞の前(%s の %d番目)では、発音後の相槌が鳴らず、次の台詞(または一言)から始まる(6回)' % (ex_skip[1], ex_skip[2] + 1),
            all(f and f not in THANKS and ishead(f) for f in first), first)
    if ex_keep:
        r = [p.evaluate(SPY, [ex_keep[1], ex_keep[2], False]) for _ in range(6)]
        first = [x['spoken'][0] if x['spoken'] else None for x in r]
        chk('C4 相槌で始まらない台詞の前(%s の %d番目)では、発音後の相槌が今までどおり鳴る(6回)' % (ex_keep[1], ex_keep[2] + 1), all(f in THANKS for f in first), first)
        r = p.evaluate(SPY, [ex_skip[1], ex_skip[2], True]) if ex_skip else None
        chk('C5 言い直して通じた「Oh, close!」は、次が相槌で始まっても省かない', bool(r) and r['spoken'] and r['spoken'][0] == 'Oh, close!', r)
    ctx.close()

    # 指示書の例そのもの: 羽田の機内 hnd_plane_* の3番目(毛布・お水を頼む場面)。選んだあとの一言「Absolutely. A soft blanket.」「Sure. Some water.」の前では相槌を省く
    ctx, p = newpage(br, base, 'tour/index.html')
    ex = []
    for vid in ('hnd_plane_ow', 'hnd_plane_star'):
        for oi in (0, 1):
            ex.append(p.evaluate("""(a)=>new Promise(function(res){var T=__T,G=T.G,spoken=[],who=T.AZV.who;T.AZV.who=function(t,p,w){spoken.push(t);return who.apply(this,arguments)};
              T.startVid({id:'x',name:'x',tip:['',''],v:[],cam:0},a[0],'ev');var S=G.scene,T0=S.turns[2],o=T0.opts[a[1]];G.ti=2;T0.pk=o.k;T0.rep=o.rep;G.ack=null;G.phase='cue';G.view='scene';spoken.length=0;T.onPass();
              setTimeout(function(){T.AZV.who=who;res({rep:o.rep.n,first:spoken[0]||null})},1300)})""", [vid, oi]))
    chk('C9 指示書の例: 毛布・お水の「一言」(%s)の前では発音後の相槌が鳴らず、その一言から始まる(羽田2便×2つ)' % ' / '.join(x['rep'] for x in ex[:2]),
        all(x['first'] == x['rep'] and ishead(x['rep']) for x in ex), ex)
    ctx.close()

    # 例(指示書): 羽田の機内 hnd_plane の「Okay.」→「Sure. Some water.」
    hp = [(vid, i) for (vid, i) in always if vid.startswith('hnd_plane')]
    chk('C6 指示書の例(hnd_plane の「Some water.」「A soft blanket.」「Sure.」の前)が省く箇所に入っている', len(hp) > 0, hp[:4])

    # ---- グアム編 ----
    G = open(os.path.join(ROOT, 'guam', 'index.html'), encoding='utf-8').read()
    gn = 0; gs = 0
    for m in re.finditer(r'["\']?turns["\']?\s*:\s*\[', G):
        i = m.end(); depth = 1
        while depth and i < len(G): depth += {'[': 1, ']': -1}.get(G[i], 0); i += 1
        L = [a or b for a, b in re.findall(r'(?<![A-Za-z])"?npc"?\s*:\s*(?:"((?:[^"\\]|\\.)*)"|\'((?:[^\'\\]|\\.)*)\')', G[m.end():i])]
        gn += max(len(L) - 1, 0); gs += sum(1 for x in L[1:] if ishead(x))
    print('    グアム編: 番の数 %d、発音後の相槌を省く箇所 %d' % (gn, gs))
    ctx = br.new_context(viewport={'width': 390, 'height': 780}); ctx.add_init_script(INIT); q = ctx.new_page(); errs = []
    q.on('pageerror', lambda e: errs.append(str(e)[:160]))
    def ghook(route):
        r = route.fetch(); b = r.text(); a = "var last=0;function frame(ts)"
        assert a in b
        route.fulfill(response=r, body=b.replace(a, "window.__T={G:G,ackSkip:ackSkip,pickAck:pickAck};" + a, 1))
    q.route('**/guam/index.html*', ghook); q.goto(base + '/guam/index.html'); q.wait_for_timeout(900)
    try: g = q.evaluate("""()=>{var T=__T,G=T.G,o=[];
      G.camp=false;G.scene={turns:[{npc:'Okay.'},{npc:'Sure. Some water.'},{npc:'Do you have a reservation?'},{npc:'Great! Here is your key.'}]};
      for(var i=0;i<4;i++){G.ti=i;o.push(T.ackSkip())}G.camp=true;G.ti=0;o.push(T.ackSkip());G.camp=false;return o}""")
    except Exception as e: g = str(e)[:80]
    chk('C7 グアム編: 次の台詞が相槌で始まる番だけ省く(順に 省く・省かない・省く・最後は省かない・合宿は省かない)', g == [True, False, True, False, False], g)
    chk('C8 グアム編: ページがエラーなく動く', not errs, errs[:2])
    ctx.close()

    # ================= A. 吹き出しタップ =================
    VOICEJS = """()=>{var T=__T,G=T.G,out=[],seen={};
      var calls=[],who=T.AZV.who;T.AZV.who=function(text,p,w){var r=who.apply(this,arguments);calls.push({t:text,w:w||'',sp:r});return r};
      Object.keys(T.DLG).forEach(function(vid){var d=T.DLG[vid];try{T.startVid({id:'x',name:'x',tip:['',''],v:[],cam:0},vid,'ev')}catch(e){return}
       (G.scene.turns||[]).forEach(function(tn,i){if(tn.diag||d.freetalk||d.camp78)return;
        G.ti=i;if(tn.ctx)T.applyCtx(tn.ctx);var sp=G.scene.lastSp||'';var vo=T.AZV.voiceOf(sp);if(!vo)return;if(T.paTurn(G.scene,tn))return;
        var k=vid+'|'+sp;if(seen[k])return;seen[k]=1;
        G.phase='cue';G.view='scene';calls.length=0;document.getElementById('msg').click();var c=calls[0]||{};var v2=c.sp?T.AZV.voiceOf(c.sp):null;
        out.push({vid:vid,sp:sp,line:vo.v,w:c.w||'',csp:c.sp||'',v:v2?v2.v:''})})});
      T.AZV.who=who;return out}"""
    nt = 0; wrong = []
    for pg in TOUR:
        ctx, p = newpage(br, base, pg)
        for x in p.evaluate(VOICEJS):
            nt += 1
            if not (x['w'] == 'npc' and x['csp'] == x['sp'] and x['v'] == x['line']): wrong.append((pg, x))
        ctx.close()
    chk('A1 吹き出しをタップして聞き直す声: 声の割り当てがある%d件(場面×話者)すべて、その話者本人の声で読む(端末の声に落ちない)' % nt, nt > 250 and not wrong, wrong[:3])
    # 実際の経路(にせもののAzureで合成まで): タップが「端末の声」でなく Azure の経路に入る
    ctx, p = newpage(br, base, 'tour/index.html')
    r = p.evaluate("""()=>new Promise(function(res){var T=__T,G=T.G;T.startVid({id:'x',name:'x',tip:['',''],v:[],cam:0},'nbo_immig1','ev');G.ti=1;G.phase='cue';G.view='scene';
      if(G.scene.turns[1].ctx)T.applyCtx(G.scene.turns[1].ctx);window.__spoken.length=0;T.AZV.trace.length=0;
      document.getElementById('msg').click();setTimeout(function(){res({tr:T.AZV.trace.map(function(x){return x.src+'/'+x.sp+'/'+x.v}),nat:window.__spoken.slice(0)})},400)})""")
    chk('A2 タップの実際の再生経路が Azure(live/cache/pre)で、端末の読み上げに落ちない', r['tr'] and not r['nat'] and all(t.split('/')[0] in ('live', 'cache', 'pre') for t in r['tr']), r)
    ctx.close()

    # ================= B. 羽田の機内放送のマイク画面(CA) =================
    CA = {'ow': 'qr_crew', 'star': 'tk_crew'}
    nca = 0
    for k, sp in CA.items():
        for path in ('err', 'ok'):
            ctx, p = newpage(br, base, 'tour/index.html')
            if path == 'err':
                p.evaluate("()=>{navigator.mediaDevices.getUserMedia=function(){return Promise.reject('denied')}}")
            p.evaluate("""(k)=>{var T=__T,G=T.G;window.__who=[];var who=T.AZV.who;T.AZV.who=function(t,p,w){var r=who.apply(this,arguments);window.__who.push({t:t,w:w||'',sp:r});return r};
              PA.chk(T.PBY.hplane||{id:'hplane',name:'x',tip:['',''],v:[],cam:0},k,'ca')}""", k)
            p.wait_for_timeout(2500)   # CAの場面が始まって落ち着いてから、場面が終わったときと同じ G.evCont(=マイク画面)を呼ぶ
            p.evaluate("()=>{window.__who.length=0;__T.G.evCont()}")
            p.wait_for_timeout(300)
            click = "(t)=>{var b=[].slice.call(document.querySelectorAll('#panel button')).filter(function(x){return x.textContent.indexOf(t)>=0})[0];if(b)b.click();return !!b}"
            assert p.evaluate(click, 'はなす')
            p.wait_for_timeout(300)
            if path == 'ok':
                p.wait_for_timeout(900); assert p.evaluate(click, 'きいてます'); p.wait_for_timeout(300)
                assert p.evaluate(click, 'これでOK')
            p.wait_for_timeout(700)
            r = p.evaluate("""()=>({who:window.__who.map(function(x){var vo=x.sp?__T.AZV.voiceOf(x.sp):null;return [x.t,x.w,x.sp||'',vo?vo.v:'']}),nat:window.__spoken.slice(0),tr:__T.AZV.trace.map(function(x){return x.src+'/'+x.sp})})""")
            line = "No problem. I will do it myself. Thank you!" if path == 'err' else "Perfect! Thank you so much!"
            hit = [w for w in r['who'] if w[0] == line]   # say() は話者を2回引くので、同じ行が2つ並ぶ
            ok = len(hit) >= 1 and all(h[2] == sp and h[3] for h in hit) and not any(line in n for n in r['nat'])
            chk('B(%s・%s) CAの「%s」が %s 本人の声(%s)' % (k, 'マイクなし' if path == 'err' else 'できた', line, sp, hit[0][3] if hit else '-'), ok, r)
            nca += 1 if ok else 0
            ctx.close()
    chk('B9 CAの台詞の修正箇所: 2場面(hnd_ev_ca_ow・hnd_ev_ca_star)×2行 = 4行すべて本人の声', nca == 4, nca)
    br.close()

if '--list' in sys.argv:
    out = ['# タスク143：発音後の相槌を省く箇所の一覧（世界一周編・ドバイ編）', '',
           '次の台詞（相手の一言があればそれ、なければ次の番の相手の台詞）が相槌で始まる番。この番を言い終えたとき、発音後の相槌（Okay. / Sure. など）は鳴らさず、そのまま次の台詞へ進む。台詞の本文は変えていない。', '',
           '- 「必ず省く」：続く台詞の全部の分岐が相槌で始まる。「場合により省く」：選んだ分岐・言い分け・時間帯で、相槌で始まる台詞が続くときだけ省く。', '',
           '| 場面ID | 何番目の発音のあと | 省き方 | 続く台詞（相槌で始まるもの） |', '|---|---|---|---|']
    seen = set()
    for vid, n, kind, line, nf, nh in sorted(LIST):
        if (vid, n) in seen: continue
        seen.add((vid, n))
        out.append('| %s | %d | %s | %s |' % (vid, n, '必ず' if kind == 'all' else '場合により(%d分岐中%d)' % (nf, nh), line.replace('|', '/')))
    open(os.environ.get('LIST', os.path.join(ROOT, 'docs/pm/deliverables/143-ack-skips.md')), 'w', encoding='utf-8').write('\n'.join(out) + '\n')
    print('一覧:', len(seen), '箇所')
print('\nNG: %d件 %s' % (len(bad), bad) if bad else '\n全部OK')
sys.exit(1 if bad else 0)
