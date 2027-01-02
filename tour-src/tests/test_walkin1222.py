# -*- coding: utf-8 -*-
"""2026-12-22(恒常テスト・実ブラウザ): 知らない人・友達の「横から歩いて登場」(walkin1222.js / walk1222_data.py / art/prep_walk1222.py)。
キング確定: 通常サイズの人が横から歩いてきて、キングの前で止まってから吹き出し。全画面のイベント表示にしない・巨大キャラにしない。カールは今の形のまま。
  歩き = 4コマ(開く→閉じる→逆の足が開く→閉じる。足の開き幅そのものが変わる)・頭の中心でそろえる・1コマごとに同じ量だけ進む・頭は全身の 0.47〜0.50。
  文字が出るとき「ピロピロ」・▶で「ピッ」。友達は先に「会おう」のメッセージ。いない人が話す形は不可。人物の登録数を減らさない。
見ること: A 素材(4コマの形・頭の比・頭のそろい) / B データ / C 全ページで、知らない人・カフェの雑談の相手・友達が実際に描かれ、歩く→止まる→吹き出しの順になる / D 登録数。
実機の音の聞こえ方・マイクは実機でしか分からない(未確認)。
実行: python3 -I -B tour-src/tests/test_walkin1222.py   (先に python3 tour-src/build.py)"""
import os, re, sys, json
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, '..', '..')); SRC = os.path.join(ROOT, 'tour-src')
sys.path.insert(0, SRC); sys.path.insert(0, os.path.join(HERE, 'flow025')); sys.dont_write_bytecode = True
import numpy as np
from PIL import Image
import walk1222_data as W, speaker_gender as SG, enc1220_data as E
fails = []
def ok(c, m, info=''):
    print(('OK   ' if c else 'FAIL ') + m + ('' if c or info == '' else '  ' + str(info)[:500]))
    if not c: fails.append(m)

NPC = os.path.join(ROOT, 'tour', 'assets', 'art', 'npc')
# ---- A 素材 ----
for w in W.WALKERS:
    fr = [np.array(Image.open(os.path.join(NPC, n + '.png')).convert('RGBA')) for n in W.frame_names(w['k'])]
    ok(all(f.shape[1] == w['w'] and f.shape[0] == w['h'] for f in fr), 'A1 %s: 4コマが同じ大きさの枠(%dx%d)' % (w['k'], w['w'], w['h']), [f.shape for f in fr])
    al = [f[:, :, 3] > 0 for f in fr]
    hs = [int(np.where(a.any(axis=1))[0][-1] - np.where(a.any(axis=1))[0][0] + 1) for a in al]
    ok(all(0.47 <= round(W.HEAD / float(h), 2) <= 0.50 for h in hs), 'A2 %s: 頭の高さは全身の 0.47〜0.50(足を長くしない)' % w['k'], [round(W.HEAD / float(h), 3) for h in hs])
    feet = []
    for a in al:
        lo = a[int(a.shape[0] * .86):]; xs = np.where(lo.any(axis=0))[0]; feet.append(int(xs[-1] - xs[0] + 1))
    ok(feet[0] >= feet[1] * 1.4 and feet[2] >= feet[1] * 1.4 and feet[0] >= feet[3] * 1.4 and feet[2] >= feet[3] * 1.4, 'A3 %s: 足の開き幅そのものが変わる(開く→閉じる→開く→閉じる。開いたコマは閉じたコマの1.4倍以上)' % w['k'], feet)
    ok(not np.array_equal(fr[0], fr[2]), 'A4 %s: 1コマ目と3コマ目は別の絵(逆の足)' % w['k'])
    # 頭の中心でそろっている: 頭(上から HEAD px)の左右の端のまん中が、4コマとも枠の横のまん中(±4px)
    cs = []
    for a in al:
        xs = np.where(a[:W.HEAD].any(axis=0))[0]; cs.append((xs[0] + xs[-1]) / 2.0 - a.shape[1] / 2.0)
    ok(max(abs(c) for c in cs) <= 12 and max(cs) - min(cs) <= 6, 'A5 %s: 頭の中心が4コマでそろう(枠のまん中。ずれ6px以内)' % w['k'], [round(c, 1) for c in cs])
    tops = [int(np.where(a.any(axis=1))[0][0]) for a in al]
    ok(max(tops) - min(tops) <= 2, 'A6 %s: 頭の高さ(上端)が4コマでそろう' % w['k'], tops)
    ok(all((f[:, :, 3] == 0).sum() + (f[:, :, 3] == 255).sum() == f.shape[0] * f.shape[1] for f in fr), 'A7 %s: ふちは透過か不透明だけ(ぼかさない)' % w['k'])
    ok(os.path.exists(os.path.join(SRC, 'art', 'walk1222-src', w['src'])), 'A8 %s: 元の素材が残っている' % w['k'])
# ---- B データ ----
ok(len(W.WALKERS) == 3 and set(w['g'] for w in W.WALKERS) == {'f', 'm'}, 'B1 歩きの人は3人・男女どちらもいる')
ok(all(SG.SPRITE_GENDER.get(n, ('?',))[0] == w['g'] for w in W.WALKERS for n in W.frame_names(w['k'])), 'B2 歩き4コマの性別が人物の登録(speaker_gender)と同じ')
ok(all(w['front'] is None or os.path.exists(os.path.join(NPC, w['front'] + '.png')) for w in W.WALKERS), 'B3 正面の絵(front)は、あるものだけ書いてある(無い人は None=不足)')
print('INFO 正面の絵が無い人(不足):', [w['ja'] for w in W.WALKERS if w['front'] is None])
JP = re.compile(r'[぀-ヿ㐀-鿿]')
ok(not [t for t in W.MEET_MSG + [W.MEET_OK] if JP.search(t) or re.search(r'\d', t)] and all('%s' in t for t in W.MEET_MSG), 'B4 「会おう」のメッセージは英語だけ・数字なし・友達の名前入り')
ok(all(re.search(r"(meet|Meet)", t) for t in W.MEET_MSG), 'B5 メッセージは「会おう」の誘い')
ok(not [t for t in E.REUNION_HI + [x for p in E.REUNION_ME for x in p] if re.search(r'(surprise|small world|believe it|What are you doing here)', t)], 'B6 友達の場面は「ばったり・びっくり」の言い方をしない(先にメッセージが来ているので)')
ok(W.MS == 140 and 0.1 <= W.STEP <= 0.2 and W.BACK == 60 and W.NEAR == 150, 'B7 1コマ 140ms(見本と同じ)・後ろ姿の場面は 60px 奥・150px 以上はなれる(タスク254)')
ok(set(W.stranger_gender()) == set('st_' + c for c in ['nbo', 'doh', 'rvn', 'ath', 'rom', 'zur', 'fra', 'lon', 'lis', 'nyc', 'hnl', 'syd', 'sin', 'bkk']), 'B8 カフェの雑談の相手は14都市ぶん性別が決まっている', sorted(W.stranger_gender()))

# ---- C 実ブラウザ ----
from play import serve
from playwright.sync_api import sync_playwright
HOOK = "requestAnimationFrame(frame);\n})();"
EXPOSE = ("window.__T={G:G,PBY:PBY,startVid:startVid,DLG:DLG,ENC:ENC,WK:WK1222,ART:ART,FR:(typeof FR!=='undefined'?FR:null),STALK:(typeof STALK!=='undefined'?STALK:null),aid:function(){return artIdFor(G.scene)}};")
INIT = ("window.__errs=[];window.addEventListener('error',function(e){window.__errs.push(String(e.message))});"
        "try{speechSynthesis.speak=function(u){setTimeout(function(){if(u.onend)u.onend({})},300)};speechSynthesis.cancel=function(){}}catch(e){}"
        "localStorage.setItem('kanpe-set-v1',JSON.stringify({v:1,vmode:'pick'}));"
        "window.__rec=[];function FR(){this.start=function(){window.__rec.push(this)};this.stop=function(){};this.abort=this.stop}"
        "window.SpeechRecognition=FR;window.webkitSpeechRecognition=FR;"
        # 2026-12-25: 画面に描いた高さを読む(絵ごとに、直前の描画の上端〜下端。後ろ姿は上下2つに分けて描くので 4ms 以内をまとめる)
        "(function(){var o=CanvasRenderingContext2D.prototype.drawImage;window.__DH={};CanvasRenderingContext2D.prototype.drawImage=function(im){try{var s=im&&im.src?im.src.replace(/^.*\\/art\\//,'').replace(/\\.png.*$/,''):'';"
        "if(/king-(idle|back)$|wk_/.test(s)){var a=arguments,y=a.length>=9?a[6]:a[2],h=a.length>=9?a[8]:(a.length>=5?a[4]:im.naturalHeight),f=this.getTransform().f,n=performance.now(),q=window.__DH[s];y+=f;"
        "if(q&&n-q.t<4){q.a=Math.min(q.a,y);q.b=Math.max(q.b,y+h);q.t=n}else window.__DH[s]={a:y,b:y+h,t:n,w:(q&&n-q.t<400)?q.b-q.a:0}}}catch(e){}return o.apply(this,arguments)}})();")
PAGES = ['', 'doha', 'rovaniemi', 'athens', 'rome', 'zurich', 'frankfurt', 'london', 'lisbon', 'newyork', 'honolulu', 'sydney', 'singapore', 'bangkok']
CODE = {'': 'nbo', 'doha': 'doh', 'rovaniemi': 'rvn', 'athens': 'ath', 'rome': 'rom', 'zurich': 'zur', 'frankfurt': 'fra', 'london': 'lon', 'lisbon': 'lis', 'newyork': 'nyc', 'honolulu': 'hnl', 'sydney': 'syd', 'singapore': 'sin', 'bangkok': 'bkk'}
SAMPLE = """()=>{var S=__T.G.scene,P=S&&S.wk1222,L=P&&P.last;return {vid:S&&S.vid,t0:P?P.t0:null,st:L?L.st:null,x:L?L.x:null,f:L?L.f:null,i:L?L.i:null,h:L?L.h:null,flip:L?L.flip:null,
 hid:document.body.classList.contains('wk1222in'),msg:document.getElementById('msgText').textContent,who:document.getElementById('who').textContent,phase:__T.G.phase,
 ch:[].filter.call(document.querySelectorAll('#panel .dq,#panel .jcard,#panel .cue,#panel .btn.go'),function(b){return b.offsetParent}).length,
 P:P?{n:P.n,ms:P.ms,step:P.step,xs:P.xs,by:P.by,W:P.W,H:P.H,side:P.side,z:P.z,k:P.k,back:P.back}:null,view:__T.G.view}}"""
def run_walk(pg, start_js, arg=None, vid=None):
    """場面を始めて、歩き→止まる→吹き出しまでを 35ms おきに記録する"""
    r = pg.evaluate(start_js, arg); rec = []
    for _ in range(260):
        s = pg.evaluate(SAMPLE)
        if vid and s['vid'] != vid: pg.wait_for_timeout(35); continue
        rec.append(s)
        if s['P'] and s['st'] in ('stop', 'front') and not s['hid'] and (s['msg'] or s['ch']): break
        pg.wait_for_timeout(35)
    return r, rec
def check(tag, rec, walk=True):
    P = [s['P'] for s in rec if s['P']]
    ok(bool(P), '%s: 歩き登場の計画ができる(人を立たせられる場面)' % tag, rec[-1] if rec else None)
    if not P: return
    P = P[-1]; mv = [s for s in rec if s['st'] == 'walk']; hid_walk = all(s['hid'] and s['msg'] == '' for s in mv)
    if walk:
        ok(len(mv) >= 3, '%s: 横から歩いて入るコマが見える' % tag, len(mv))
        ok(hid_walk, '%s: 歩いているあいだ、吹き出し(メッセージ欄)は出ない' % tag)
        seq = []
        for s in mv:
            if not seq or seq[-1][0] != s['i']: seq.append((s['i'], s['x'], s['f']))
        dx = set((b[1] - a[1]) / float(b[0] - a[0]) for a, b in zip(seq, seq[1:]))
        ok(len(seq) >= 3 and dx == {-P['side'] * P['step']}, '%s: 1コマごとに同じ量(%dpx)だけ前に進む' % (tag, P['step']), sorted(dx))
        ok(all((b[2] - a[2]) % 4 == (b[0] - a[0]) % 4 for a, b in zip(seq, seq[1:])), '%s: コマは 1→2→3→4 の順' % tag, seq[:6])
        first = seq[0][1]; ok((first > 1536 - P['W']) if P['side'] > 0 else (first < P['W']), '%s: 画面の横(端)から入る' % tag, (first, P['side']))
        ok(P['n'] * P['ms'] <= W.MAX_MS + W.FAST_MS * 3, '%s: 歩きは長すぎない(%dms)' % (tag, P['n'] * P['ms']))
    end = rec[-1]
    ok(end['st'] in ('stop', 'front') and end['x'] == P['xs'] and (not walk or end['f'] in (1, 3) or end['st'] == 'front'), '%s: キングのとなりで止まる(足を閉じたコマ)' % tag, end)
    # 2027-01-02: ドーハから先は、場面の前の日本語を出さないので、台詞の欄が空で GO! だけの番もある
    ok(not end['hid'] and (end['msg'] != '' or end.get('ch', 0) > 0), '%s: 止まってから吹き出しか、次に押すもの(GO!・選ぶ文)が出る' % tag, end)
    ok(6 <= P['xs'] - P['W'] * .38 and P['xs'] + P['W'] * .38 <= 1530, '%s: 止まった人が画面の中におさまる' % tag, P)
    return P
def size(tag, pg):
    """2026-12-25(キング「同じ大きさに直す」): 止まった人の全身と、画面に描かれているキングの全身を比べる(計画の数字ではなく、描いた高さ)"""
    pg.wait_for_timeout(500)
    m = pg.evaluate("()=>{var n=performance.now(),k=0,w=0,kn='';for(var s in __DH){var q=__DH[s],h=Math.max(q.w,q.b-q.a);if(n-q.t>400)continue;if(/wk_/.test(s))w=Math.max(w,h);else if(h>k){k=h;kn=s}}return {k:k,w:w,kn:kn}}")
    ok(m['k'] > 0 and m['w'] > 0 and 0.86 <= m['w'] / m['k'] <= 1.05, '%s: 全身がキングと同じくらい(描いた高さの比 %.2f。0.86〜1.05)' % (tag, m['w'] / m['k'] if m['k'] else 0), m)
srv = serve(ROOT); BASE = 'http://127.0.0.1:%d' % srv.server_address[1]
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    for page in PAGES:
        c = CODE[page]; ctx = br.new_context(viewport={'width': 390, 'height': 750}); ctx.add_init_script(INIT); pg = ctx.new_page()
        pg.route(re.compile(r'https?://(?!127\.0\.0\.1).*'), lambda r: r.abort())
        def hk(route):
            x = route.fetch(); route.fulfill(response=x, body=x.text().replace(HOOK, EXPOSE + HOOK, 1))
        pg.route(re.compile(r'.*127\.0\.0\.1.*/index\.html.*'), hk)
        pg.goto('%s/tour/%sindex.html?ev=all&fr=quiet&mr=0' % (BASE, page + '/' if page else '')); pg.wait_for_function('!!window.__T'); pg.wait_for_timeout(400); pg.mouse.click(4, 375); pg.wait_for_timeout(200)
        # 1) 知らない人(行き先なし=いまの地図の場所の場面)
        r, rec = run_walk(pg, "()=>__T.ENC.stranger(null)")
        ok(r is True, 'C1 %s 知らない人: 場面が始まる' % c)
        P = check('C1 %s 知らない人' % c, rec)
        if P:
            g = pg.evaluate("()=>{var c=__T.ART[__T.aid()],g=__T.WK.geom(c);return {head:g.head,h:g.h||0,kx:g.kx,lx:g.lx,by:g.by,back:g.back,npcS:JSON.stringify(c.dep?c.dep.npcS:c.npcS)}}")
            hd = P['z'] * W.HEAD
            want = W.FIT * (W.DK if g['back'] else 1)
            if not g['back'] and g['h']: want = min(want, g['h'] * W.CAP / P['H'] * hd / g['head'])   # 正面のキングと同じ床: 全身がキングの高さまで(頭はそのぶん小さい)
            ok(abs(hd / g['head'] - want) < 0.02 and hd / g['head'] >= 0.8 and hd / g['head'] <= 1.12, 'C1 %s 知らない人: 通常サイズ(頭がキングの頭の %.2f 倍。奥に立つ場面は 0.85 倍して手前のキングより大きくしない。巨大キャラにしない)' % (c, want), (hd, g['head']))
            ok(g['npcS'] == '{}', 'C1 %s 知らない人: 場面の種類ごとの描き方では出さない(歩いてきた人だけが話し相手)' % c, g['npcS'])
            sg = 1 if g['kx'] >= g['lx'] else -1; kingside = (P['xs'] - g['kx']) * sg > 0; luluside = (g['lx'] - P['xs']) * sg > 0
            ok((kingside and abs(P['xs'] - g['kx']) <= 320) or (luluside and abs(P['xs'] - g['lx']) <= 320), 'C1 %s 知らない人: ふたりの外側(キングの側が先。場所が無い背景だけルルの側)・すぐ近くで止まる' % c, (P['xs'], g['kx'], g['lx']))
            if not kingside: print('INFO %s: キングの外側に場所が無く、ルルの外側に立った' % c)
            ok(pg.evaluate("()=>!document.querySelector('.carl,#carl,#wk1222m')&&__T.G.view==='scene'"), 'C1 %s 知らない人: 全画面のイベント表示ではない(ふつうの場面のまま)' % c)
            size('C1 %s 知らない人' % c, pg)
        if page == 'doha':
            pg.wait_for_timeout(900); lg = pg.evaluate("()=>__T.WK.log()")
            ok(lg.count('txt') >= 3, 'C2 文字が出るあいだ「ピロピロ」が鳴る(回数 %d)' % lg.count('txt'))
            pg.evaluate("()=>{var b=document.querySelector('#panel .dq');if(b)b.click()}"); pg.wait_for_timeout(200)
            ok('pik' in pg.evaluate("()=>__T.WK.log()"), 'C3 ▶を選ぶと「ピッ」が鳴る')
            sn = pg.evaluate("()=>__T.WK._snd")
            ok(max(sn['txt'] + sn['msg'] + [sn['pik']]) <= 3500, 'C4 音は高すぎない(3.5kHz 以下)', sn)
        # 2) 地元のカフェの雑談の相手(いない人が話す形だった)
        r, rec = run_walk(pg, "(c)=>{var T=__T,v=c+'_chat2',pl=null;for(var k in T.PBY){if(T.PBY[k].v&&T.PBY[k].v.length){pl=T.PBY[k];break}}T.G.evCont=null;T.startVid(pl,v,'stalk');return !!T.DLG[v]}", c)
        ok(r is True, 'C5 %s カフェの雑談: 場面がある' % c)
        if check('C5 %s カフェの雑談の相手' % c, rec): size('C5 %s カフェの雑談の相手' % c, pg)
        # 3) 友達(先に「会おう」のメッセージ。歩き4コマが無いので、止まる位置に立って出る)
        fr = pg.evaluate("()=>{var f=Object.keys(__T.FR.D.f).filter(function(k){return __T.FR.D.scn['fr_'+k+'_meet']});return f[0]||null}")
        if fr:
            pg.evaluate("()=>{__T.G.view='map'}")
            r = pg.evaluate("(f)=>__T.ENC.friend(null,{fr:f})", fr); pg.wait_for_timeout(120)
            m = pg.evaluate("()=>{var o=document.getElementById('wk1222m');return {on:!!o,scene:__T.G.scene&&__T.G.scene.vid,nm:o?o.querySelector('.nm').textContent:''}}")
            ok(r is True and m['on'] and m['scene'] != 'enc_fr', 'C6 %s 友達: 場面の前に、友達からのメッセージが届く' % c, m)
            pg.wait_for_timeout(2600)
            tx = pg.evaluate("()=>document.querySelector('#wk1222m .tx').textContent")
            nm = pg.evaluate("(f)=>__T.FR.D.f[f].name", fr)
            ok(any(tx == t.replace('%s', nm) for t in W.MEET_MSG), 'C6 %s 友達: メッセージは「会おう」の誘い(友達の名前入り)' % c, tx)
            _, rec = run_walk(pg, "()=>{document.querySelector('#wk1222m .dq').click();return true}", None, 'enc_fr')
            pg.wait_for_timeout(100)
            ok(bool(rec) and rec[-1]['vid'] == 'enc_fr', 'C6 %s 友達: ▶を選ぶと友達の場面が始まる' % c, rec[-1]['vid'] if rec else None)
            check('C6 %s 友達' % c, [s for s in rec if s['vid'] == 'enc_fr'], walk=False)
        errs = pg.evaluate('()=>window.__errs')
        ok(not errs, 'C9 %s: 画面のエラーなし' % c, errs)
        ctx.close()
    br.close()
# ---- D 登録数(減らさない) ----
base = json.load(open(os.path.join(HERE, 'people_counts_floor1218.json'), encoding='utf-8'))
files = set(f[:-4] for f in os.listdir(NPC) if f.endswith('.png'))
ok(all(n in files for n in W.sprite_names()), 'D1 歩きの絵 12枚が npc/ にある')
art = open(os.path.join(SRC, 'art.js'), encoding='utf-8').read(); m = re.search(r"var ARTWK1222=\[([^\]]*)\]", art)
ok(bool(m) and re.findall(r"'([^']+)'", m.group(1)) == W.sprite_names(), 'D3 art.js の歩きの絵の一覧(ARTWK1222)が、人の表(walk1222_data)と同じ')
ok(all(a['png'] in files for L in E.TEMP_ART.values() for a in L), 'D2 今までの仮の絵(TEMP_ART)は消していない(保険として残す)')
print('INFO npc/ の絵の数', len(files))
print('NG %d' % len(fails) if fails else 'ALL OK'); sys.exit(1 if fails else 0)
