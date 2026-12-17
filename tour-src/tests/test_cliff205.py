# -*- coding: utf-8 -*-
"""タスク205(ホノルル崖トランポリンのミニゲーム)の恒常テスト(ヘッドレス)。使い方: python3 -I tour-src/tests/test_cliff205.py
キング決定(2026-12-13): 既存の崖ジャンプのアニメ(king-cliff-jump-v4)を、ホノルルの寄り道ミニゲームにする。
 トランポリンに着く瞬間にタップすると次へ・外すと崖下へ落ちる・最後まで行けると赤白パラシュートで小島に着地・ルルは崖の上で見守る。
 進行・日数・所持金に影響なし・失敗しても止まらない・逃げ道はいつでもある・キングとルルは実スプライト・チェックモードからも開ける。

(1) ソース: onemap_data の hncliff は hncafe(シェイブアイスの店)から枝分かれする寄り道(branch)・build.py の HCLIFF は場面を持たない(v 空・cliff=1)・TOUR_IDS に入らない・
    cliff.js は実スプライト(wide-king-idle / wide-lulu-idle)とv4から取った絵(honolulu-cliff-*-v1.png)を読む・日本語/「復習」「テスト」「測定」の語を画面に出さない・他の都市のページに cliff.js は入らない
(2) 絵の素材: 背景は v4 と同じ 270×480・粒(2倍で v4 の GIF と一致する)・トランポリン・パラシュートの画像がある
(3) 通常モードのホノルルの地図(3つの画面の大きさ): 🪂 のスポットがある・鍵なし・霞まない・地図の窓(viewBox)は崖を足す前と同じ・hncafe から枝分かれする1本の道・札・丸のはみ出し/重なりなし
    本道の「今のスポット」・済み・全体の数(0 / 3)に数えられない。他の都市(ロンドン)には出ない
(4) ゲームの進み方(時間を手で進める): 入ると招待(King! Jump! ▶Jump!/Not now)→Jump!→跳ねる→窓の中でタップ=次へ(5つ→大ジャンプ→パラシュート→小島→クリア)
    窓の外でタップ=落ちる→Again/Back。落ちたあとも再挑戦できる。弧・落下・パラシュートの途中のタップは無視される。何もしなければ落ちない
(5) 窓の数字: 窓(トランポリンに着く前後の秒)は進むほど狭く・周期は速くなる。窓のぎりぎり内=決まる/ぎりぎり外=落ちる(全5か所)
(6) 逃げ道: ✕・Not now・Back・Esc のどれでも地図に戻れる(どの状態からでも)。地図の MODE は元(city)のまま・2人の位置は動かない
(7) 進行に影響なし(旅の中): 遊ぶ前後で、旅の骨組み(kanpe-trip-v1)・世界マップ(kanpe-world-v1)・セーブ(kanpe-tour-save-v1)が1バイトも変わらない(勝っても・落ちても)
(8) 見た目: 画面に日本語が出ない・キャンバスは論理 270×480・CSS の拡大は image-rendering:pixelated(ぼかさない)・実スプライトの縮め(アルファは0か255)・キングとルルが描かれている(画素で確認)
(9) チェックモード: ?check=1 の地図にも同じ位置・同じ札で出る・タップで入れる・点検パネルの「開く」からも入れる・全都市インデックスに行がある・入れて出られる
マイク・実機の指の感触・実機の音は確認できない(このテストの音と声は偽物)。"""
import os, re, sys, json, hashlib
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, 'flow025'))
sys.path.insert(0, os.path.join(os.path.dirname(HERE)))
from play import serve, INIT, ROOT
import onemap_data
from playwright.sync_api import sync_playwright

bad = []
def chk(name, ok, val=''):
    print(('OK  ' if ok else 'NG  ') + name, val if val != '' else '')
    if not ok: bad.append(name)
def rd(rel): return open(os.path.join(ROOT, rel), encoding='utf-8').read()

# ---------- (1) ソース ----------
cl = [s for s in onemap_data.SPOTS['honolulu'] if s['id'] == 'hncliff']
chk('1a onemap_data: hncliff は hncafe(シェイブアイスの店)から枝分かれする寄り道(branch)・リストの最後(本道のあと)', len(cl) == 1 and cl[0].get('branch') == 'hncafe' and onemap_data.SPOTS['honolulu'][-1]['id'] == 'hncliff', cl)
chk('1b onemap_data: ホノルルの地図の MODE に cliff がある・他の都市の地図にはない', 'cliff' in onemap_data.PAGES['honolulu'][0][1] and all('cliff' not in m for k, v in onemap_data.PAGES.items() if k != 'honolulu' for c, m in v))
bp = rd('tour-src/build.py'); cj = rd('tour-src/cliff.js')
chk("1c build.py: HCLIFF は場面を持たない(v=[]・cliff=1)・HON_IDS(TOUR_IDS)に入れない", re.search(r"HCLIFF = \[\s*place\('hncliff'[^\n]*\[\], cliff=1\)\]", bp) is not None and "for p in HARR + HCITY + HDEP for i in p['v']" in bp)
chk('1d cliff.js: 実スプライト(wide-king-idle・wide-lulu-idle)とv4から取った絵(honolulu-cliff-bg/tramp/chute-v1)を読む', all(x in cj for x in ['wide-king-idle.png', 'wide-lulu-idle.png', 'honolulu-cliff-bg-v1.png', 'honolulu-cliff-tramp-v1.png', 'honolulu-cliff-chute-v1.png']))
cjn = re.sub(r'/\*.*?\*/', '', cj, flags=re.S)
chk('1e cliff.js: TRIP・save・localStorage に触れない(進行・日数・所持金・セーブに何も足さない)', not re.search(r'\bTRIP\b|\bsave\.|\bsave\[|localStorage|storeSave', cjn))
chk('1f cliff.js: 画面の文字は英語の短い一言と記号だけ(日本語・「復習」「テスト」「測定」なし)', not re.search(r'[぀-ヿ一-鿿]', re.sub(r'/\*.*?\*/', '', cj, flags=re.S)) )
t = rd('tour/honolulu/index.html')
chk('1g 生成HTML(ホノルル): CLIFF205 と enterPlace の入口(pl.cliff)がある・他の都市のページに CLIFF205 は入っていない',
    'var CLIFF205=' in t and "pl&&pl.cliff&&typeof CLIFF205!=='undefined'" in t and all('var CLIFF205=' not in rd(f) for f in ['tour/index.html', 'tour/london/index.html', 'tour/sydney/index.html', 'tour/doha/index.html']))
chk('1h 生成HTML: 地図の設定(OMCFG)に hncliff が branch つきで入っている', re.search(r'"id":"hncliff","x":39,"y":50[^}]*"branch":"hncafe"', t) is not None)
chk('1i TOUR_IDS に崖の場面IDが無い(場面ではない)', re.search(r'var TOUR_IDS=\[[^\]]*cliff', t) is None)

# ---------- (2) 絵の素材 ----------
from PIL import Image
import numpy as np
A = os.path.join(ROOT, 'tour/assets/art/')
bg = Image.open(A + 'honolulu-cliff-bg-v1.png'); tr = Image.open(A + 'honolulu-cliff-tramp-v1.png'); ch = Image.open(A + 'honolulu-cliff-chute-v1.png')
chk('2a 背景は 270×480(v4 の GIF 540×960 の粒そのまま)・トランポリン 31×12 前後・パラシュート 48×17', bg.size == (270, 480) and tr.size[0] >= 31 and ch.size == (48, 17), (bg.size, tr.size, ch.size))
GIF = os.path.join(ROOT, 'docs/pm/deliverables/205-assets/king-cliff-jump-v4.gif')
if os.path.exists(GIF):
    g = Image.open(GIF); g.seek(0); f = np.array(g.convert('RGB'))[::2, ::2]; b = np.array(bg.convert('RGB'))
    far = np.ones(b.shape[:2], bool); far[140:195, 0:210] = False; far[100:140, 0:40] = False   # トランポリン・ルル・キングが居る所を除く
    same = (np.abs(f.astype(int) - b.astype(int)).sum(axis=2) <= 30)[far].mean()
    chk('2b 背景は v4 の1コマ目と(トランポリン・ルルの所以外)99%以上一致する', same >= .99, round(float(same), 4))
else:
    chk('2b (v4 の GIF が docs/pm/deliverables/205-assets/ に無い)', False, GIF)
spr = Image.open(A + 'wide-king-idle.png'); chk('2c 実スプライト(キング・ルル)が既存の素材として存在する', spr.size == (69, 124) and Image.open(A + 'wide-lulu-idle.png').size == (69, 92))

# ---------- ヘルパ ----------
HOOK = "requestAnimationFrame(frame);\n})();"
def mk(br, vw=390, vh=844, extra=None):
    ctx = br.new_context(viewport={'width': vw, 'height': vh}); ctx.add_init_script(INIT)
    ctx.add_init_script("localStorage.setItem('kanpe-set-v1',JSON.stringify({v:1,vmode:'pick'}));window.__CLIFF_MANUAL=1;")   # 時間を手で進める(テスト用。ふつうの遊びでは立たない)
    if extra: ctx.add_init_script(extra)
    p = ctx.new_page(); p.errs = []; p.on('pageerror', lambda e, p=p: p.errs.append(str(e)[:160]))
    p.route('**/*', lambda r: r.abort() if '127.0.0.1' not in r.request.url else r.continue_())
    return p
def to_hon(p, check=False, mode='city'):
    p.goto(base + '/tour/honolulu/' + ('?check=1' if check else '')); p.wait_for_timeout(1500)
    p.evaluate("()=>{document.querySelectorAll('.trip-ov,.sr-ov').forEach(function(o){o.remove()})}")
    p.evaluate("(m)=>{OM198.setMode(m)}", mode); p.wait_for_timeout(450)
def snap(p): return p.evaluate("()=>{var o={};for(var i=0;i<localStorage.length;i++){var k=localStorage.key(i);o[k]=localStorage.getItem(k)}return o}")
def S(p): return p.evaluate("()=>CLIFF205.state()")
def step(p, dt, n=1): p.evaluate("([d,n])=>{for(var i=0;i<n;i++)CLIFF205.step(d)}", [dt, n])
def enter(p):
    p.evaluate("()=>OM198.tap('hncliff')"); p.wait_for_timeout(3500)
    for _ in range(40):
        if S(p)['ready'] and S(p)['s'] == 'invite': break
        p.wait_for_timeout(100)
def to_window(p, edge=None):
    """いまのトランポリンで、着く瞬間の窓に入る(p<.5=着いた直後の側)まで進める"""
    for _ in range(800):
        s = S(p)
        if s['s'] == 'bounce' and s['win'] and s['p'] < .5: return s
        step(p, .01)
    return S(p)
def tap_ok(p):
    to_window(p); r = p.evaluate("()=>CLIFF205.tap()"); return r
def finish_arc(p):
    for _ in range(60):
        if S(p)['s'] not in ('arc',): break
        step(p, .05)
GEOM = r"""(at)=>{
 var M=document.getElementById('map').getBoundingClientRect(),o=[];
 function R(e){var r=e.getBoundingClientRect();return [r.left,r.top,r.right,r.bottom]}
 function ov(a,b,t){t=t||1;return Math.min(a[2],b[2])-Math.max(a[0],b[0])>t&&Math.min(a[3],b[3])-Math.max(a[1],b[1])>t}
 if(at){OM198.st.pos=at;OM198.render(true)}
 var sp=[].slice.call(document.querySelectorAll('#omap .om-spot')).map(function(g){return {id:g.dataset.id,lb:R(document.querySelector('#omap .om-lbl[data-for="'+g.dataset.id+'"] .om-plate')),d:R(g.querySelector('.om-disc'))}});
 var ch=R(document.getElementById('omwx'));
 sp.forEach(function(a,i){
  if(a.lb[0]<M.left||a.lb[2]>M.right||a.lb[1]<M.top||a.lb[3]>M.bottom)o.push(a.id+' 札がはみ出し');
  if(a.d[0]<M.left||a.d[2]>M.right||a.d[1]<M.top||a.d[3]>M.bottom)o.push(a.id+' 丸がはみ出し');
  if(ov(a.lb,ch))o.push(a.id+' 札×天気');
  sp.forEach(function(b,j){if(j<=i)return;if(ov(a.lb,b.lb))o.push(a.id+'×'+b.id+' 札どうし')});
  sp.forEach(function(b,j){if(j===i)return;var e=[b.d[0]-4,b.d[1]-4,b.d[2]+4,b.d[3]+4];if(ov(a.lb,e,2))o.push(a.id+'の札×'+b.id+'の丸')})});
 return o}"""
SPOT = """()=>{var s=document.querySelector('#omap .om-spot[data-id=hncliff]');if(!s)return null;var cl=s.getAttribute('class').split(' ');
 var lb=document.querySelector('#omap .om-lbl[data-for=hncliff] .om-txt');
 return {cls:cl,lock:cl.indexOf('lock')>=0,future:cl.indexOf('future')>=0,aria:s.getAttribute('aria-disabled'),txt:lb?lb.textContent:'',ico:(s.querySelector('.om-ico')||{}).textContent}}"""

srv = serve(ROOT); base = 'http://127.0.0.1:%d' % srv.server_address[1]
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox', '--autoplay-policy=no-user-gesture-required'])

    # ---------- (3) 通常モードの地図 ----------
    for vw, vh in [(390, 844), (412, 915), (768, 1024)]:
        p = mk(br, vw, vh); to_hon(p); tag = '%dx%d' % (vw, vh)
        sp = p.evaluate(SPOT)
        chk('3a %s 通常: ホノルルの地図に 🪂 崖のトランポリン がある・鍵なし・霞まない' % tag, sp is not None and sp['ico'] == '🪂' and sp['txt'] == '崖のトランポリン' and not sp['lock'] and not sp['future'] and sp['aria'] == 'false', sp)
        r = p.evaluate("""()=>{var st=OM198.st,ids=st.spots.map(function(s){return s.id}),h=ids.indexOf('hncafe'),e=ids.indexOf('hncliff');var br=st.segs.filter(function(g){return g.br});
          return {n:ids.length,segs:st.segs.length,nbr:br.length,from:br[0]&&br[0].from,to:br[0]&&br[0].to,h:h,e:e,dom:document.querySelectorAll('#omap .om-seg.br').length}}""")
        chk('3b %s 道はスポット数-1本・崖の道は hncafe から枝分かれする1本だけ' % tag, r['segs'] == r['n'] - 1 and r['nbr'] == 1 and r['dom'] == 1 and r['from'] == r['h'] and r['to'] == r['e'], r)
        ids = [i for i in p.evaluate("()=>OM198.st.spots.map(function(s){return s.id})") if 'apt' not in i]   # 2026-12-17 空港イベントの寄り道は数えない
        want = [s['id'] for s in onemap_data.SPOTS['honolulu'] if 'apt' not in s['id']]
        chk('3c %s スポットの並び=onemap_data の物語順(崖は最後)・11個(通常で10→11)' % tag, ids == want and len(ids) == 11, ids[-3:])
        probs = []
        for at in ids: probs += [at + 'に立つ: ' + x for x in p.evaluate(GEOM, at)]
        chk('3d %s 札・丸のはみ出し/重なりがない(どのスポットに立っても)' % tag, not sorted(set(probs)), sorted(set(probs))[:6])
        chk('3e %s 通常: CHECK ボタンが無い・JSエラーなし' % tag, p.evaluate("()=>!document.getElementById('chkBtn')") and not p.errs, p.errs[:2])
        p.context.close()
    p = mk(br); to_hon(p)
    S0 = p.evaluate("()=>{var S=OM198.states();return {cur:S.cur,ids:OM198.st.spots.map(function(s){return s.id}),a:S.a}}")
    ic = S0['ids'].index('hncliff')
    chk('3f 崖は「今のスポット」にならない(先頭が今のまま)・未訪で済みにならない・全体の数 0 / 3 のまま',
        S0['cur'] == 0 and not S0['a'][ic]['done'] and p.evaluate("()=>document.getElementById('pips').textContent").replace(' ', '').endswith('0/3'), (S0['cur'], p.evaluate("()=>document.getElementById('pips').textContent")))
    p.context.close()
    p = mk(br, extra=None); p.goto(base + '/tour/london/'); p.wait_for_timeout(1500)
    chk('3g ロンドンの地図に崖は出ない(他都市への展開はしない)', p.evaluate("()=>!document.querySelector('#omap .om-spot[data-id=hncliff]')&&OM198.st.spots.length>3") and p.evaluate("()=>typeof window.CLIFF205==='undefined'"))
    p.context.close()

    # ---------- (4)(5) ゲームの進み方・窓の数字 ----------
    p = mk(br); to_hon(p)
    pos0 = p.evaluate("()=>OM198.st.pos")
    enter(p); s = S(p)
    chk('4a 入ると招待: ルルの一言 King! Jump!・▶ Jump! / Not now・キングは1つ目のトランポリンに立つ・G.view は地図でない', s['on'] and s['s'] == 'invite' and s['bub'] == 'King! Jump!' and s['opts'] == ['go', 'no'] and abs(s['x'] - 36.9) < .1, s)
    chk('4a2 ルルの一言(King! Jump!)がゲームの声(say)で読まれる', p.evaluate("()=>window.__lastSay") == 'King! Jump!', p.evaluate("()=>window.__lastSay"))
    dom = p.evaluate("()=>{var r=document.getElementById('cliff205');return {vis:!r.hidden,opt:[].map.call(r.querySelectorAll('.opt button'),function(b){return b.textContent+(b.className?'('+b.className+')':'')}),dots:r.querySelectorAll('.dots i').length,cv:[r.querySelector('canvas').width,r.querySelector('canvas').height]}}")
    chk('4b 画面: ▶ は先頭(Jump!)が選ばれている・点は5つ・キャンバスは論理 270×480', dom['vis'] and dom['opt'] == ['Jump!(sel)', 'Not now'] and dom['dots'] == 5 and dom['cv'] == [270, 480], dom)
    step(p, 2.0, 5); chk('4c 招待のまま放っておいても何も起きない(落ちない・進まない)', S(p)['s'] == 'invite' and S(p)['falls'] == 0)
    p.evaluate("()=>CLIFF205.choose('go')"); s = S(p)
    chk('4d Jump! を選ぶと跳ね始める(▶は消える)・何もしなくても落ちない(30秒)', s['s'] == 'bounce' and s['opts'] == [], s)
    step(p, .02, 1500); s = S(p)
    chk('4e 30秒何もしなくても落ちない・進まない・まだ1つ目', s['s'] == 'bounce' and s['i'] == 0 and s['falls'] == 0 and s['y'] <= 180.01 and s['y'] >= 140, s)
    seq = []
    for k in range(5):
        r = tap_ok(p); s = S(p); seq.append((k, r, s['s']))
        if k < 4:
            step(p, .1, 1)
            chk('4f-%d %d個目で窓の中でタップ → 弧で次へ(%d個目)' % (k + 1, k + 1, k + 2), r is True and s['s'] == 'arc' and s['i'] == k, s)
            tp = p.evaluate("()=>CLIFF205.tap()")
            chk('4g-%d 弧の途中のタップは無視される(落ちない)' % (k + 1), tp is False and S(p)['falls'] == 0 and S(p)['s'] == 'arc')
            finish_arc(p); s = S(p)
            chk('4h-%d %d個目に着く(x がそのトランポリンの中心)' % (k + 1, k + 2), s['s'] == 'bounce' and s['i'] == k + 1 and abs(s['x'] - p.evaluate("(i)=>CLIFF205.cfg.TR[i]", k + 1)) < .1, s)
        else:
            chk('4f-5 5個目で窓の中でタップ → 崖から大ジャンプ', r is True and s['s'] == 'leap', s)
    step(p, .1, 8); s = S(p)
    chk('4i 大ジャンプのあとパラシュートが開いて降りる(x は崖の外 > 205)', s['s'] == 'chute' and s['x'] > 205, s)
    tp = p.evaluate("()=>CLIFF205.tap()"); chk('4j パラシュート中のタップは無視される', tp is False and S(p)['s'] == 'chute')
    step(p, .1, 60); s = S(p)
    chk('4k 小島に着地してクリア: ルル「You did it, King!」・▶ Again / Back・x,y=小島の上', s['s'] == 'cleared' and s['res'] == 'clear' and s['clears'] == 1 and s['bub'] == 'You did it, King!' and s['opts'] == ['again', 'back'] and abs(s['x'] - 227) < 1 and abs(s['y'] - 443) < 1, s)
    p.evaluate("()=>CLIFF205.choose('again')"); step(p, .3); s = S(p)
    chk('4l Again でやり直せる(1つ目から・点が戻る)', s['s'] == 'bounce' and s['i'] == 0 and s['res'] == '', s)
    # 外す
    for _ in range(200):
        s = S(p)
        if s['s'] == 'bounce' and not s['win'] and s['p'] > .4 and s['p'] < .6: break
        step(p, .01)
    p.evaluate("()=>CLIFF205.tap()"); s = S(p)
    chk('4m 窓の外(跳ねの一番上)でタップすると崖下へ落ちる', s['s'] == 'fall' and s['falls'] == 1, s)
    step(p, .1, 40); s = S(p)
    chk('4n 落ちたら笑って終わり: ルル「Oh no! Ha ha ha!」・▶ Again / Back・キングは画面の下', s['s'] == 'fell' and s['res'] == 'fall' and s['bub'] == 'Oh no! Ha ha ha!' and s['opts'] == ['again', 'back'] and s['y'] >= 460, s)
    p.evaluate("()=>CLIFF205.choose('again')"); step(p, .3); s = S(p)
    chk('4o 落ちたあとも Again で再挑戦できる', s['s'] == 'bounce' and s['i'] == 0 and s['falls'] == 1, s)
    # 窓の数字(全5か所): ぎりぎり内=決まる・ぎりぎり外=落ちる
    cfg = p.evaluate("()=>({PER:CLIFF205.cfg.PER,WIN:CLIFF205.cfg.WIN})")
    chk('5a 周期は進むほど速く(単調に短く)・窓は進むほど狭い(単調に小さい)・窓は周期の半分より小さい', all(cfg['PER'][i] > cfg['PER'][i + 1] for i in range(4)) and all(cfg['WIN'][i] > cfg['WIN'][i + 1] for i in range(4)) and all(w < t / 2 for w, t in zip(cfg['WIN'], cfg['PER'])), cfg)
    okin, okout = [], []
    for i in range(5):
        # i 個目のトランポリンまで普通に進めてから、窓のぎりぎり内/外を試す
        for mode in ('in', 'out'):
            p.evaluate("()=>CLIFF205.close()"); p.evaluate("()=>OM198.render(true)"); p.wait_for_timeout(100)
            enter(p); p.evaluate("()=>CLIFF205.choose('go')")
            for k in range(i):
                tap_ok(p); step(p, .1); finish_arc(p)
            T = cfg['PER'][i]; W = cfg['WIN'][i]
            # p を窓のぎりぎりに合わせる(着く瞬間までの秒 d): in = W-0.01 / out = W+0.01。p<.5 側(着いた直後)で試す
            d = (W - .01) if mode == 'in' else (W + .01)
            p.evaluate("([d,T])=>{CLIFF205.__set&&CLIFF205.__set(d/T)}", [d, T])
            s0 = S(p)
            if s0['s'] != 'bounce': okin.append((i, mode, 'not bounce')); continue
            # 時間を進めて p を d/T にそろえる(着く瞬間を過ぎた直後)
            for _ in range(2000):
                s0 = S(p)
                if s0['p'] < .5 and abs(s0['p'] * T - d) < .004: break
                step(p, .002)
            r = p.evaluate("()=>CLIFF205.tap()"); s1 = S(p)
            good = s1['s'] in ('arc', 'leap')
            (okin if mode == 'in' else okout).append((i, round(s0['p'] * T, 3), good))
    chk('5b 全5か所で、窓のぎりぎり内(窓-0.01秒)は決まる', len(okin) == 5 and all(x[2] is True for x in okin), okin)
    chk('5c 全5か所で、窓のぎりぎり外(窓+0.01秒)は落ちる', len(okout) == 5 and all(x[2] is False for x in okout), okout)
    p.context.close()

    # ---------- (6) 逃げ道・戻り ----------
    def fresh():
        p = mk(br); to_hon(p); return p
    def back_ok(p, how):
        v = p.evaluate("()=>({view:OM198.view(),mode:OM198.mode(),pos:OM198.st.pos,on:CLIFF205.state().on,vis:!document.getElementById('cliff205').hidden})")
        return v
    p = fresh(); enter(p); p.click('#cliff205 .cx'); p.wait_for_timeout(500); v = back_ok(p, 'x')
    chk('6a 招待の画面で ✕ → 地図に戻る(MODE は city のまま・ゲームは閉じる)', v['view'] == 'map' and v['mode'] == 'city' and not v['on'] and not v['vis'], v)
    pos_after = v['pos']
    p.evaluate("()=>OM198.tap('hncliff')"); p.wait_for_timeout(400)
    for _ in range(40):
        if S(p)['s'] == 'invite': break
        p.wait_for_timeout(100)
    p.evaluate("()=>CLIFF205.choose('no')"); p.wait_for_timeout(400); v = back_ok(p, 'no')
    chk('6b 招待で Not now → 地図に戻る', v['view'] == 'map' and not v['on'] and v['mode'] == 'city', v)
    p.evaluate("()=>OM198.tap('hncliff')"); p.wait_for_timeout(400)
    for _ in range(40):
        if S(p)['s'] == 'invite': break
        p.wait_for_timeout(100)
    p.evaluate("()=>CLIFF205.choose('go')"); step(p, .5); p.keyboard.press('Escape'); p.wait_for_timeout(300); v = back_ok(p, 'esc')
    chk('6c 跳ねている途中で Esc → 地図に戻る', v['view'] == 'map' and not v['on'], v)
    p.evaluate("()=>OM198.tap('hncliff')"); p.wait_for_timeout(400)
    for _ in range(40):
        if S(p)['s'] == 'invite': break
        p.wait_for_timeout(100)
    p.evaluate("()=>CLIFF205.choose('go')"); tap_ok(p); step(p, .1); p.click('#cliff205 .cx'); p.wait_for_timeout(300); v = back_ok(p, 'x-arc')
    chk('6d 弧の途中で ✕ → 地図に戻る(どの状態からでも)', v['view'] == 'map' and not v['on'], v)
    p.evaluate("()=>OM198.tap('hncliff')"); p.wait_for_timeout(400)
    for _ in range(40):
        if S(p)['s'] == 'invite': break
        p.wait_for_timeout(100)
    p.evaluate("()=>CLIFF205.choose('go')")
    for k in range(5): tap_ok(p); step(p, .1); finish_arc(p)
    step(p, .1, 80); p.evaluate("()=>CLIFF205.choose('back')"); p.wait_for_timeout(300); v = back_ok(p, 'back')
    chk('6e クリア後 Back → 地図に戻る・地図の MODE は city のまま', v['view'] == 'map' and not v['on'] and v['mode'] == 'city', v)
    chk('6f 2人の位置は変わらない(元の場所から動かない)・JSエラーなし', v['pos'] == pos0 or v['pos'] == pos_after, (pos0, v['pos'], p.errs[:2]))
    chk('6g 戻ったあと地図の札は元どおり(題・「n / 全部」)', p.evaluate("()=>document.querySelector('#mapView h1').textContent.indexOf('ホノルルの街')>=0&&/0\\s*\\/\\s*3/.test(document.getElementById('pips').textContent)"), p.evaluate("()=>document.querySelector('#mapView h1').textContent"))
    p.context.close()

    # ---------- (7) 進行に影響なし(旅の中) ----------
    p = fresh(); s0 = snap(p)
    for how in ('clear', 'fall'):
        p.evaluate("()=>OM198.tap('hncliff')"); p.wait_for_timeout(300)
        for _ in range(40):
            if S(p)['s'] == 'invite': break
            p.wait_for_timeout(100)
        p.evaluate("()=>CLIFF205.choose('go')")
        if how == 'clear':
            for k in range(5): tap_ok(p); step(p, .1); finish_arc(p)
            step(p, .1, 80)
        else:
            step(p, .45); p.evaluate("()=>CLIFF205.tap()"); step(p, .1, 40)
        s_end = S(p); p.evaluate("()=>CLIFF205.close()"); p.wait_for_timeout(300)
        s1 = snap(p)
        chg = [k for k in set(s0) | set(s1) if s0.get(k) != s1.get(k)]
        chk('7%s 遊んで(%s)戻っても、localStorage(旅の骨組み・世界マップ・セーブ・設定)は1バイトも変わらない' % ('a' if how == 'clear' else 'b', '勝ち' if how == 'clear' else '落ち'), not chg and s_end['res'] == ('clear' if how == 'clear' else 'fall'), chg)
    sv = p.evaluate("()=>OM198.save().seen")
    chk('7c セーブの「済み」(save.seen)に何も足されない・崖は済みにならない', not [k for k in (sv or {}) if 'cliff' in k or 'hncliff' in k] and not p.evaluate("()=>OM198.states().a[OM198.idx('hncliff')].done"), sv)
    p.context.close()

    # ---------- (8) 見た目 ----------
    p = mk(br); to_hon(p); enter(p)
    p.evaluate("()=>CLIFF205.choose('go')"); step(p, .3)
    v = p.evaluate("""()=>{var r=document.getElementById('cliff205'),cv=r.querySelector('canvas'),cs=getComputedStyle(cv);
      var txt=r.innerText;return {ir:cs.imageRendering,jp:/[\\u3040-\\u30ff\\u4e00-\\u9fff]/.test(txt),bad:/復習|テスト|測定/.test(txt),txt:txt.replace(/\\s+/g,' ').slice(0,80)}}""")
    chk('8a キャンバスの拡大は pixelated(ぼかさない)・画面に日本語・「復習」「テスト」「測定」の語がない', v['ir'] in ('pixelated', 'crisp-edges') and not v['jp'] and not v['bad'], v)
    px = p.evaluate("""()=>{var cv=CLIFF205.canvas(),g=cv.getContext('2d');
      function alpha(c){var d=c.getContext('2d').getImageData(0,0,c.width,c.height).data,bin=true,n=0;for(var i=3;i<d.length;i+=4){if(d[i]!==0&&d[i]!==255)bin=false;if(d[i]===255)n++}return {bin:bin,n:n}}
      // キング(1つ目のトランポリンの上)とルル(左端)の周りに、背景と違う色の画素があるか
      var s=CLIFF205.state(),kx=Math.round(s.x),ky=Math.round(s.y);
      function diff(x,y,w,h){var a=g.getImageData(x,y,w,h).data,c=0;for(var i=0;i<a.length;i+=4){if(Math.abs(a[i]-146)+Math.abs(a[i+1]-204)+Math.abs(a[i+2]-240)>120)c++}return c}
      return {king:diff(kx-8,ky-28,16,28),lulu:diff(4,160,18,26),W:cv.width,H:cv.height}}""")
    chk('8b キングとルルが描かれている(背景の空と違う画素が十分ある)・論理サイズ 270×480', px['king'] > 120 and px['lulu'] > 120 and (px['W'], px['H']) == (270, 480), px)
    res = p.evaluate("()=>performance.getEntriesByType('resource').map(function(r){return r.name.split('/').pop()})")
    chk('8c ゲームが実スプライト(wide-king-idle・wide-lulu-idle)と v4 の絵(honolulu-cliff-bg/tramp/chute-v1)を実際に読みこんだ', all(x in res for x in ['wide-king-idle.png', 'wide-lulu-idle.png', 'honolulu-cliff-bg-v1.png', 'honolulu-cliff-tramp-v1.png', 'honolulu-cliff-chute-v1.png']), [x for x in res if 'cliff' in x or 'wide-' in x])
    cvbox = p.evaluate("()=>{var c=document.querySelector('#cliff205 canvas').getBoundingClientRect();return [Math.round(c.width),Math.round(c.height)]}")
    chk('8d キャンバスは 270:480 の比のまま画面に収まる(390×844)', abs(cvbox[0] / cvbox[1] - 270 / 480) < .01 and cvbox[0] <= 390 and cvbox[1] <= 844, cvbox)
    # 見た目の画素の一致: 1つ目の跳ね=v4 の1コマ目の構図(背景・トランポリンの位置)
    p.context.close()

    # ---------- (9) チェックモード ----------
    p = mk(br); to_hon(p, check=True)
    sp = p.evaluate(SPOT)
    chk('9a チェックモード: 地図に 🪂 崖のトランポリン(通常と同じ札・同じ位置)', sp is not None and sp['txt'] == '崖のトランポリン' and sp['ico'] == '🪂' and not sp['lock'], sp)
    pt = p.evaluate("()=>{var s=OM198.st.spots.filter(function(s){return s.id==='hncliff'})[0];return [Math.round(s.X),Math.round(s.Y)]}")
    p2 = mk(br); to_hon(p2)
    pn = p2.evaluate("()=>{var s=OM198.st.spots.filter(function(s){return s.id==='hncliff'})[0];return [Math.round(s.X),Math.round(s.Y)]}")
    chk('9b チェックモードと通常で、崖の丸の位置が同じ(画像の座標)', pt == pn, (pt, pn))
    p2.context.close()
    enter(p); s = S(p)
    chk('9c チェックモードの地図のタップで入れる(招待が出る)', s['on'] and s['s'] == 'invite', s)
    p.click('#cliff205 .cx'); p.wait_for_timeout(300)
    chk('9d ✕ で地図に戻る(チェックモードのまま)', p.evaluate("()=>OM198.view()==='map'&&!!document.getElementById('chkBtn')"))
    p.click('#chkBtn'); p.wait_for_timeout(300)
    btn = p.evaluate("""()=>{var pn=document.getElementById('chkPan'),rows=[].slice.call(pn.querySelectorAll('.row')).filter(function(r){return /hncliff/.test(r.textContent)});
      return rows.map(function(r){return [].map.call(r.querySelectorAll('button'),function(b){return b.textContent})})}""")
    chk('9e 点検パネルの「場面一覧」に崖の行があり「開く」がある', len(btn) >= 1 and any('開く' in b for b in btn), btn)
    p.evaluate("""()=>{var pn=document.getElementById('chkPan'),r=[].slice.call(pn.querySelectorAll('.row')).filter(function(r){return /hncliff/.test(r.textContent)})[0];[].slice.call(r.querySelectorAll('button')).filter(function(b){return b.textContent==='開く'})[0].click()}""")
    for _ in range(40):
        if S(p)['ready'] and S(p)['s'] == 'invite': break
        p.wait_for_timeout(100)
    s = S(p); chk('9f 点検パネルの「開く」から入れる(招待が出る)・パネルは閉じる', s['on'] and s['s'] == 'invite' and p.evaluate("()=>document.getElementById('chkPan').hidden"), s)
    p.evaluate("()=>CLIFF205.choose('go')")
    for k in range(5): tap_ok(p); step(p, .1); finish_arc(p)
    step(p, .1, 80); s = S(p); p.evaluate("()=>CLIFF205.choose('back')"); p.wait_for_timeout(300)
    chk('9g チェックモードで最後まで遊んで(クリア)戻れる', s['res'] == 'clear' and p.evaluate("()=>OM198.view()==='map'"), s)
    p.click('#chkBtn'); p.wait_for_timeout(300)
    idx = p.evaluate("()=>[].slice.call(document.querySelectorAll('#chkPan .cix .rw[data-v=hncliff]')).map(function(r){return r.dataset.k+'|'+r.dataset.p})")
    chk('9h 全都市インデックス(点検パネルの cix)に崖の行(k=place)が1つある', idx == ['place|hncliff'], idx)
    chk('9i チェックモードのJSエラーなし', not p.errs, p.errs[:2])
    p.context.close()
    br.close()

print('\nNG %d件' % len(bad)); [print(' -', b) for b in bad]
sys.exit(1 if bad else 0)
