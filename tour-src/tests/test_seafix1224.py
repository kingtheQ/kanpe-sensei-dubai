# -*- coding: utf-8 -*-
"""2026-12-24 ホノルルの「サメから逃げよう」の作り直し・浜辺の波の音・借り絵3人の専用の絵 の恒常テスト(ヘッドレス)。
使い方: python3 tour-src/tests/test_seafix1224.py [写真を置くフォルダ]   (フォルダを渡すと 390px 幅の写真を PNG で置く。渡さなければ1枚にまとめて SHEET64 で出す)
  P 人物: 3人が専用の絵・ふたりの大きさは前と同じ(298/267px)・赤いコートの絵はホノルルのどの場面にも出ない
  G ゲーム: タップで浮く/止めると沈む・端で止まるだけ・サメは最初は見えない・イルカに乗ると運ばれる・ぶつかると びっくり→はねる→落ちる→浜辺・保存は変わらない・✕ はいつでも
  A 波の音: 浜辺の全場面(最後まで通す)・招待・泳いでいる間・終わりの浜辺で hnl-sea が続き、鳴り直さない。実ブラウザの Web Audio の「鳴らしはじめた回数」で数える(地図に戻ったあとの地図の曲は数えない)
実機(Android)での手ごたえ・音の聞こえ方は、ここでは分からない(未確認)。"""
import base64, io, os, re, sys
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, 'audit1223'))
from hnl_shots import serve, ROOT, INIT, START, page, sync_playwright, EXPOSE
import hnl_shots
from play import INIT as PLAYINIT
from PIL import Image
OUT = sys.argv[1] if len(sys.argv) > 1 else None
if OUT: os.makedirs(OUT, exist_ok=True)
bad = []; SH = []
def chk(n, ok, v=''):
    print(('OK  ' if ok else 'NG  ') + n, v if v != '' else '', flush=True)
    if not ok: bad.append(n)
def shot(pg, name):
    b = pg.screenshot(); SH.append((name, Image.open(io.BytesIO(b)).convert('RGB')))
    if OUT: open(os.path.join(OUT, name + '.png'), 'wb').write(b)
rd = lambda p: open(os.path.join(ROOT, p), encoding='utf-8').read()
S = rd('tour-src/sea1223.js'); A = os.path.join(ROOT, 'tour/assets/art/')
SPK = {'h_snork': 'hnl-snorkeler-front', 'h_mala': 'hnl-malasada-clerk-front', 'h_dinner': 'hnl-sunset-traveler-front'}
SCN = {'hnl_x_snorkel': 'h_snork', 'hnl_malasada': 'h_mala', 'hnl_x_sunset': 'h_dinner'}
SZ = dict([('honolulu-pair-swim-%02d' % i, (1044, 672)) for i in range(1, 17)] + [('honolulu-pair-surprised', (1044, 672))] + [('honolulu-dolphin-%d' % i, (784, 476)) for i in (1, 2, 3)] +
          [('honolulu-fish-' + f, (320, 280)) for f in ('clown-orange', 'yellow-blue', 'pink-purple', 'teal-yellow')] + [('npc/hnl-snorkeler-front', (191, 320)), ('npc/hnl-malasada-clerk-front', (294, 320)), ('npc/hnl-sunset-traveler-front', (212, 320))])
chk('S1 素材24枚は届いたままの寸法', all(Image.open(A + n + '.png').size == s for n, s in SZ.items()), [n for n, s in SZ.items() if Image.open(A + n + '.png').size != s])
chk('S2 ルルの台詞は英語の5文のまま', re.search(r"var LINES=\{(.*?)\};", S).group(1) == "invite:'King! Into the sea!',run:'King, get away!',near:'Uh-oh! Uh-oh!',clear:'We made it, King!',caught:'Ha ha! He took us back!'")
chk('S3 前のちび泳ぎ・前の小魚は使わない', not re.search(r'chibi-swim|fish-(yellow|blue|orange)\.png', S))
srv = serve(ROOT); base = 'http://127.0.0.1:%d' % srv.server_address[1]
ST = "()=>SEA1223.state()"
snap = "()=>{var o={};for(var i=0;i<localStorage.length;i++){var k=localStorage.key(i);o[k]=localStorage.getItem(k)}return JSON.stringify(o)}"
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox', '--autoplay-policy=no-user-gesture-required'])
    # ---------- P 人物 ----------
    pg = page(br, base, init=INIT + 'window.__SEA_MANUAL=1;')
    r = pg.evaluate("(m)=>Object.keys(m).map(function(v){var c=__T.ART[__T.artIdFor({vid:v,d:__T.DLG[v]})],q=c.dep.npcS[m[v]];return {v:v,n:typeof q==='string'?q:q.n,k:c.dep.king.h,l:c.dep.lulu.h}})", SCN)
    chk('P1 3場面の話し相手は専用の絵・ふたりは 298/267px のまま', all(x['n'] == SPK[SCN[x['v']]] and x['k'] == 298 and x['l'] == 267 for x in r), r)
    coat = pg.evaluate("()=>Object.keys(__T.DLG).filter(function(v){var id=null;try{id=__T.artIdFor({vid:v,d:__T.DLG[v]})}catch(e){}var c=id&&__T.ART[id],D=c&&c.dep,q=D&&D.npcS&&D.npcS[__T.DLG[v].sp];q=q&&(q.n||q);return q==='o-front-woman-blonde-coat'})")
    chk('P2 赤いコートの絵(ほかの都市と共通の借り絵)は、ホノルルのどの場面にも出ない', coat == [], coat)
    for v, nm in (('hnl_x_snorkel', '1a-snorkel'), ('hnl_malasada', '1b-malasada'), ('hnl_x_sunset', '1c-sunset')):
        pg.evaluate(START, v); pg.wait_for_timeout(1100); pg.evaluate("()=>{var b=document.querySelector('.btn.go');if(b)b.click()}"); pg.wait_for_timeout(300)
        pg.evaluate("()=>{__T.G.scene.artT0=-100;__T.spk(__T.G.scene.d.sp)}"); pg.wait_for_timeout(350); shot(pg, nm)
    # ---------- G ゲーム(時間を手で進める) ----------
    pg.evaluate("()=>{__T.G.phase='idle'}"); pg.evaluate(START.replace(",'ev')", ")"), 'hnl_x_snorkel'); pg.wait_for_timeout(300); pg.evaluate("()=>__T.fin()"); pg.wait_for_function("()=>SEA1223.state().s==='invite'")
    before = pg.evaluate(snap); s = pg.evaluate(ST); chk('G1 シュノーケルの場面のあと ▶ Swim! / Not now・声は英語', s['opts'] == ['go', 'no'] and s['bub'] == 'King! Into the sea!', s['bub'])
    GO = "(k)=>{var s=SEA1223;s.choose(s.state().opts[0]);s.setKind(k)}"
    pg.evaluate(GO, 0)
    r = pg.evaluate("()=>{var s=SEA1223,y0=s.state().y,L0=s.state().leg,o={};s.step(1/60);s.tap();for(var i=0;i<12;i++)s.step(1/60);o.up=y0-s.state().y;var top=9999,j;for(j=0;j<300;j++){if(j%10===0)s.tap();s.step(1/60);top=Math.min(top,s.state().y)}o.top=top;o.s1=s.state().s;o.fast=s.state().legSec;for(j=0;j<150;j++)s.step(1/60);o.slow=s.state().legSec;o.vy=s.state().vy;o.t=s.state().time;o.sh=s.state().shark;return o}")
    chk('G2 1タップで少し上がる・連打で上がり続けていちばん上(120)で止まる(ゲームオーバーにならない)', 15 < r['up'] < 80 and r['top'] == 120 and r['s1'] == 'swim', r)
    chk('G3 止めると沈む・足は連打で50ミリ秒、止めると110〜130ミリ秒(沈んでいる間も動く)', r['vy'] > 100 and abs(r['fast'] - .05) < .006 and .11 <= r['slow'] <= .13, (r['fast'], r['slow']))
    pg.evaluate("()=>{SEA1223.close();SEA1223.open()}"); pg.wait_for_function("()=>SEA1223.state().s==='invite'")
    SIM = """([kind,rate])=>{var s=SEA1223;s.choose(s.state().opts[0]);s.setKind(kind);var t=0,n=0,see=0,lo=9999,hi=0,hit=0,h0=0,up=9999,dn=0;while(t<90){s.step(1/60);t+=1/60;var q=s.state();if(q.s==='swim'){if(rate>0&&t*rate>n+1){n++;s.tap()}lo=Math.min(lo,q.y);hi=Math.max(hi,q.y);if(!see&&q.shark!=='off'&&q.sx+160>0)see=t}
      else if(q.s==='hit'){if(!hit){hit=t;h0=q.y}s.tap();up=Math.min(up,q.y);dn=Math.max(dn,q.y)}else break}return {s:q.s,t:hit||t,see:see,lo:lo,hi:hi,n:n,up:h0-up,dn:dn,end:t-hit,opts:q.opts}}"""
    slow = [pg.evaluate(SIM, [k, 0]) for k in range(4) for _ in range(3)]
    chk('G4 何もしないと捕まる(10秒より早くは捕まらない)・罰なしで Again / Back', all(x['s'] == 'caught' and x['t'] > 10 and x['opts'] == ['again', 'back'] for x in slow), [round(x['t'], 1) for x in slow])
    chk('G5 サメは最初は見えない(6秒より後に、画面の左から見えてくる)', all(x['see'] > 6 for x in slow), [round(x['see'], 1) for x in slow])
    chk('G6 ぶつかると: 上へはねて(100px以上)、下へ落ちて画面から消えてから浜辺。その間のタップはきかない', all(x['up'] > 100 and x['dn'] > 1500 and 1.5 < x['end'] < 4 for x in slow), [(round(x['up']), round(x['dn']), round(x['end'], 1)) for x in slow[:3]])
    fast = [pg.evaluate(SIM, [0, r]) for r in (3, 4, 5, 8)]
    chk('G7 ふつうの連打(毎秒3〜8回)なら、1回目のサメ(even)から逃げ切る・60秒前後(前の36秒の約1.7倍)', all(x['s'] == 'clear' and 54 <= x['t'] <= 72 for x in fast), [(x['s'], round(x['t'], 1)) for x in fast])
    chk('G8 高さは水の中だけ(120〜1310)', all(x['lo'] >= 119.9 and x['hi'] <= 1310.1 for x in slow + fast))
    # イルカ: 背中に降りる → 運ばれる → 右向きに戻る
    pg.evaluate("()=>{SEA1223.close();SEA1223.open()}"); pg.wait_for_function("()=>SEA1223.state().s==='invite'"); pg.evaluate(GO, 0)
    r = pg.evaluate("""()=>{var s=SEA1223,o={},t=0,q=s.state();s.put({dolAt:[1]});while(t<14){q=s.state();if(!q.ride&&q.dol!=='out'&&q.y+129>q.dy+61-60&&q.dol==='in'&&q.dx+87-q.x>90&&Math.floor(t*60)%11===0)s.tap();if(!q.dol&&q.y>600&&Math.floor(t*60)%14===0)s.tap();s.step(1/60);t+=1/60;q=s.state();if(q.ride)break}
      o.ride=q.ride;o.y0=q.y;for(var i=0;i<60;i++){s.step(1/60);if(i%7===0)s.tap()}q=s.state();o.mid={flip:q.flip,ox:q.x-q.dx,oy:q.y+129-q.dy,ride:q.ride};
      /* 乗っている間は、サメが重なっても捕まらない */s.put({sh:{m:'dash',t:1,x:q.x+20,b:q.y+20,y:q.y+20,n:0}});for(i=0;i<20;i++)s.step(1/60);o.safe=s.state().s;for(i=0;i<240&&s.state().ride;i++)s.step(1/60);q=s.state();o.out={y:q.y,flip:q.flip,s:q.s,sh:q.shark,dol:q.dol};for(i=0;i<150;i++){if(i%30===0)s.tap();s.step(1/60)}q=s.state();o.later={x:q.x,sh:q.shark,s:q.s};return o}""")
    chk('G9 イルカの背中に降りると乗る(左向きになる・乗せ位置は +87/+61)', r['ride'] and r['mid']['ride'] and r['mid']['flip'] and abs(r['mid']['ox'] - 87) < .6 and abs(r['mid']['oy'] - 61) < .6, r['mid'])
    chk('G10 乗っている間は捕まらない・上へ運ばれて、右向きに戻る', r['safe'] == 'swim' and r['out']['s'] == 'swim' and r['out']['y'] <= 200 and r['out']['y'] < r['y0'] - 100 and not r['out']['flip'], (round(r['y0']), r['out']))
    chk('G11 降ろしたあと2.5秒はサメがいない・ふたりは元の横の位置(400)へもどる', r['later']['sh'] == 'off' and r['later']['s'] == 'swim' and abs(r['later']['x'] - 400) < 12, r['later'])
    # ✕ はどの画面でも
    xs = []
    for st in ('invite', 'swim', 'hit', 'caught'):
        pg.evaluate("()=>{SEA1223.close();SEA1223.open()}"); pg.wait_for_function("()=>SEA1223.state().s==='invite'")
        if st != 'invite': pg.evaluate("(w)=>{var s=SEA1223;s.choose('go');s.setKind(0);var t=0;while(s.state().s!==w&&t<60){s.step(1/60);t+=1/60}}", st)
        q = pg.evaluate(ST)['s']; pg.click('#sea1223 .cx'); pg.wait_for_timeout(150); xs.append((q, pg.evaluate("()=>!SEA1223.state().on&&__T.G.view==='map'")))
    chk('G12 ✕ は 招待・泳いでいる間・ぶつかった反応・終わりの浜辺 のどこでも地図へ戻る', [x[0] for x in xs] == ['invite', 'swim', 'hit', 'caught'] and all(x[1] for x in xs), xs)
    chk('G13 保存は1バイトも変わらない・JSエラー0', pg.evaluate(snap) == before and not pg.errs, pg.errs[:2])
    # ---------- 390px の写真 ----------
    def seek(cond, tap="q.y>620", kind=0, dol='[99]', lim=70):
        pg.evaluate("()=>{if(SEA1223.state().on)SEA1223.close();SEA1223.open()}"); pg.wait_for_function("()=>SEA1223.state().s==='invite'")
        return pg.evaluate("([k,dol,lim])=>{var s=SEA1223;s.choose('go');s.setKind(k);s.put({dolAt:dol});var t=0,n=0,q=s.state();while(t<lim){q=s.state();if((%s)&&t>n){s.tap();n=t+.19}s.step(1/60);t+=1/60;q=s.state();if(%s)return [t,q.s]}return ['ng',q.s]}" % (tap, cond), [kind, eval(dol), lim])
    pg.evaluate("()=>SEA1223.open()"); pg.wait_for_function("()=>SEA1223.state().s==='invite'"); shot(pg, '0-invite')
    w = []
    w.append(seek("t>2.5")); shot(pg, '2-start')
    w.append(seek("q.shark==='come'&&q.sx>-70")); shot(pg, '3a-shark-coming')
    w.append(seek("q.shark==='stalk'&&q.sx>120")); shot(pg, '3b-shark-behind')
    w.append(seek("q.ride&&q.y<560", tap="q.dol==='in'?(q.dx+87-q.x>70&&q.y+129>q.dy+61-60):q.y>700", dol='[1.5]')); shot(pg, '4-dolphin')
    w.append(seek("q.s==='hit'&&q.hitT>.25", tap="false||q.y>640&&q.shark!=='x'")); shot(pg, '5a-surprised')
    pg.evaluate("()=>{var s=SEA1223;while(s.state().hitT<.85)s.step(1/60)}"); shot(pg, '5b-hop'); pg.evaluate("()=>{var s=SEA1223;while(s.state().y<1000)s.step(1/60)}"); shot(pg, '5c-fall')
    pg.evaluate("()=>{var s=SEA1223;while(s.state().s==='hit')s.step(1/60);for(var i=0;i<20;i++)s.step(1/60)}"); shot(pg, '6-beach-again')
    chk('W 写真の場面が全部作れた', all(x[0] != 'ng' for x in w), w)
    pg.context.close()
    # ---------- A 波の音(本物の Web Audio。鳴らしはじめた回数を数える) ----------
    CNT = PLAYINIT + "window.__loops=[];(function(){var s=AudioBufferSourceNode.prototype.start;AudioBufferSourceNode.prototype.start=function(){if(this.loop&&this.buffer&&this.buffer.duration>20)window.__loops.push(performance.now());return s.apply(this,arguments)}})();localStorage.setItem('kanpe-set-v1',JSON.stringify({v:1,vmode:'pick'}));"
    pg = page(br, base, init=CNT)
    vids = pg.evaluate("()=>['hnbeach','hnwaikiki'].map(function(k){return [k,__T.PBY[k].v]})"); rv = pg.evaluate("()=>Object.keys(__T.DLG).filter(function(v){return /^hnl_rv_beach_/.test(v)})")
    chk('A1 浜辺の場面(東の浜辺3・ワイキキ4・再訪2)', [len(x[1]) for x in vids] == [3, 4] and len(rv) == 2, (vids, rv))
    PLAY = """async ([pl,v])=>{var T=__T,L0=__loops.length,o={v:v,seen:0,miss:0,other:[],first:0},t0=performance.now();T.G.evCont=null;T.startVid(T.PBY[pl],v);
      for(var i=0;i<1500;i++){await new Promise(function(r){setTimeout(r,50)});var b=document.querySelector('.btn.go');if(b&&b.offsetParent&&!b.disabled)b.click();var j=document.querySelector('.jcard');if(j&&j.offsetParent)j.click();
        var a=document.querySelector('#panel .opt button, .cmdw .opt, .ck-opt, .feel1222 button');if(a&&a.offsetParent)a.click();var n=__AMB.now(),c=__loops.length-L0;
        if(T.G.view!=='scene'&&!(typeof SEA1223!=='undefined'&&SEA1223.state().on)){o.end=T.G.view;break}
        if(SEA1223.state().s==='invite'){o.end='sea';o.now=n;o.starts=c;break}
        o.starts=c;
        if(n==='hnl-sea'){o.seen++;if(!o.first)o.first=Math.round(performance.now()-t0)}else if(o.first){o.miss++;if(o.other.indexOf(n)<0)o.other.push(n)}}
      o.sec=Math.round((performance.now()-t0)/1000);return o}"""
    res = []; seav = []
    for pl, vs in vids:
        for v in (['hnl_x_snorkel', 'hnl_x_beach_relax', 'hnl_x_shower'] if pl == 'hnbeach' else vs) + (rv if pl == 'hnbeach' else []):
            o = pg.evaluate(PLAY, [pl, v]); res.append(o)
            if o['end'] == 'sea':
                L0 = pg.evaluate("()=>__loops.length"); pg.click('#sea1223 .opt button'); q = []
                for i in range(12): pg.mouse.click(200, 600); pg.wait_for_timeout(120); q.append(pg.evaluate("()=>__AMB.now()"))
                if v == 'hnl_x_snorkel':      # この1回は最後(捕まる)まで泳いで、浜辺 → Again → もう一度、までつなぐ
                    pg.evaluate("()=>SEA1223.put({sh:{m:'wind',t:.4,x:70,b:900,y:900,n:1}})")
                    for i in range(400):
                        pg.wait_for_timeout(100); q.append(pg.evaluate("()=>__AMB.now()"))
                        if pg.evaluate("()=>SEA1223.state().s") == 'caught': break
                    pg.wait_for_timeout(1200); q.append(pg.evaluate("()=>__AMB.now()")); e = pg.evaluate("()=>SEA1223.state().s"); pg.click('#sea1223 .opt button'); pg.wait_for_timeout(800); q.append(pg.evaluate("()=>__AMB.now()"))
                    # 設定を変える・ほかのアプリへ行って戻る(画面が隠れている間だけ止まる)
                    pg.evaluate("()=>window.__ambSync()"); pg.wait_for_timeout(200); q.append(pg.evaluate("()=>__AMB.now()")); L1 = pg.evaluate("()=>__loops.length")
                    pg.evaluate("()=>{window.__hid=true;Object.defineProperty(document,'hidden',{configurable:true,get:function(){return window.__hid}});document.dispatchEvent(new Event('visibilitychange'))}"); pg.wait_for_timeout(400); hid = pg.evaluate("()=>__AMB.now()")
                    pg.evaluate("()=>{window.__hid=false;document.dispatchEvent(new Event('visibilitychange'))}"); pg.wait_for_timeout(700); back = pg.evaluate("()=>__AMB.now()")
                    seav.append((v, e, set(q), L1 - L0, hid, back))
                else: seav.append((v, 'swim', set(q), pg.evaluate("()=>__loops.length") - L0, None, 'hnl-sea'))
                pg.click('#sea1223 .cx'); pg.wait_for_timeout(500)
            mp = pg.evaluate("()=>[__T.G.view,__AMB.now()]")
            if mp != ['map', None]: chk('A 地図では波の音は鳴らない(%s のあと)' % v, False, mp)
    chk('A2 浜辺の全場面を最後まで通す間、波の音が一度も切れない・鳴らしはじめは1場面1回', all(o['seen'] > 5 and o['miss'] == 0 and o['starts'] == 1 for o in res), [(o['v'], o['seen'], o['miss'], o['other'], o['starts'], o.get('end'), o['sec']) for o in res])
    chk('A3 東の浜辺の場面は、終わるとそのまま招待へ(場面→招待で鳴り直さない)', sum(o['end'] == 'sea' for o in res) >= 3 and all(o.get('now') == 'hnl-sea' for o in res if o['end'] == 'sea'), [(o['v'], o['end']) for o in res])
    chk('A4 招待→泳ぐ→ぶつかる→浜辺→Again で、波の音は同じものが続く(鳴り直し0回)', seav and all(x[2] == {'hnl-sea'} and x[3] == 0 for x in seav), seav)
    chk('A5 ゲームの途中でほかのアプリへ行くと止まり、戻ると波の音が鳴る', seav and seav[0][4] is None and seav[0][5] == 'hnl-sea', seav[:1])
    g = pg.evaluate("""async ()=>{var T=__T,o={},f=function(){return null},w=function(m){return new Promise(function(r){setTimeout(r,m)})};T.G.evCont=null;T.startVid(T.PBY.hnbeach,'hnl_x_beach_relax');for(var i=0;i<60&&__AMB.now()!=='hnl-sea';i++)await w(100);await w(300);o.vol=__AMB.vol();window.__ambDuck(true);await w(50);o.d=__AMB.duck();o.now=__AMB.now();window.__ambDuck(false);o.u=__AMB.duck();return o}""")
    chk('A6 マイクの合図の間も鳴らしたまま下げる(止めない)・大きさは初期の 0.5', g['d'] is True and g['now'] == 'hnl-sea' and g['u'] is False and abs(g['vol'] - .5) < 1e-6, g)
    chk('A7 JSエラー0', not pg.errs, pg.errs[:3])
    br.close()
if not OUT and SH:
    n = len(SH); cols = 5; w, h = SH[0][1].size; sh = Image.new('RGB', (cols * (w + 6), ((n + cols - 1) // cols) * (h + 6)), (20, 20, 30))
    for i, (k, im) in enumerate(SH): sh.paste(im, ((i % cols) * (w + 6), (i // cols) * (h + 6)))
    b = io.BytesIO(); sh.save(b, 'JPEG', quality=78); print('写真の順', [k for k, _ in SH]); print('SHEET64 seafix', base64.b64encode(b.getvalue()).decode())
print('NG %d %s' % (len(bad), bad) if bad else 'ALL OK'); sys.exit(1 if bad else 0)
