# -*- coding: utf-8 -*-
"""タスク183(顔なじみの強化: カール・友達13人・商人)の動作確認(ヘッドレス)。使い方: python3 -I tour-src/tests/test_familiar183.py
 A. 友達13人: 決め台詞(SIG)が13人ぜんぶ別の文・友達になる場面の最後の台詞に入る・「Let us keep in touch」の同文が無い・
    返し(3つ×13人)に同じ文が無い・チャットの既定の返し(dflt)が決め台詞・手紙の性格メモにも決め台詞・チャットの別れの一言(bye)が13人ぜんぶ別・各ページにも入っている
 B. 商人: 6都市の台詞が1段ずつ違う(おまけ・顔なじみ・値段が下がる・先に断る・手を振る)・2往復/選択3つ/数字なしの形は変わらない・
    チューリッヒは、アテネかローマで商人に会っていたときだけ「You again」(会っていなければ従来の台詞)
 C. カール: 「場面を進めた数」(save.carl.sc)でも現れる。失敗ゼロ(ルルに言わせない)の人でも、最短の1周(238場面)で3回目(名乗り)まで届く。
    失敗ベースの出方は従来どおり・無声モードは従来どおり来ない・合宿/カールの練習は数えない・同じ場面は1回だけ数える・遭遇のあとに両方0へ戻る
マイク・実際の声・実機の見え方は確認できない(音声認識・声は偽物)。"""
import os, re, sys, json
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'flow025'))
from play import serve, INIT, ROOT
from playwright.sync_api import sync_playwright
bad = []
def chk(n, ok, v=''):
    print(('OK  ' if ok else 'NG  ') + n, v if v != '' else '')
    if not ok: bad.append(n)
def rd(p): return open(os.path.join(ROOT, p), encoding='utf-8').read()
PG = dict(doh='doha', rvn='rovaniemi', ath='athens', rom='rome', zur='zurich', fra='frankfurt', lon='london', lis='lisbon', nyc='newyork', hon='honolulu', syd='sydney', sin='singapore', bkk='bangkok')

# ---------- A. 友達13人の決め台詞 ----------
import data, fr_data as F, letter_data as L, merchant_data as M
SC = dict((x['id'], x) for x in data.D)
sig = dict((c, F.SIG[c][0]) for c in PG)
chk('A1 決め台詞は13人ぶん・ぜんぶ別の文・英文に数字も日本語も無い',
    len(F.SIG) == 13 and len(set(sig.values())) == 13 and not [t for t in sig.values() if re.search(r'\d|[぀-ヿ一-鿿]', t)], sorted(F.SIG))
chk('A2 連絡先を聞く一言(ASK)も13人ぜんぶ別の文', len(set(v[0] for v in F.ASK.values())) == 13 and all(v[1] for v in F.ASK.values()))
last = {}
for c in PG:
    ps = SC['fr_%s_meet' % c]['pairs']; last[c] = ps[-1]
chk('A3 友達になる場面の最後の友達の台詞に、その人の決め台詞が入っている', all(last[c]['n'].startswith(sig[c]) for c in PG), [c for c in PG if not last[c]['n'].startswith(sig[c])])
chk('A4 最後の台詞13本はぜんぶ別の文・旧「Let us keep in touch」の同文が無い',
    len(set(last[c]['n'] for c in PG)) == 13 and not [c for c in PG if 'keep in touch' in last[c]['n'] or 'send you messages' in last[c]['n']])
reps = [o['rep'][0] for c in PG for o in last[c]['opts']]
chk('A5 友達の返し(3つ×13人=39)に同じ文が無い・旧「I will message you soon!」が無い', len(reps) == 39 and len(set(reps)) == 39 and not [r for r in reps if 'message you soon' in r], len(set(reps)))
chk('A6 友達の返しの後ろに、その人の別れの一言(bye)がつく', all(o['rep'][0].endswith(F.CHAT[c]['bye']) for c in PG for o in last[c]['opts']))
byes = [F.CHAT[c]['bye'] for c in PG]
chk('A7 チャットの別れの一言(bye)は13人ぜんぶ別(旧は「Come hungry!」が2人)', len(set(byes)) == 13, byes)
chk('A8 チャットの既定の返し(dflt)は、その人の決め台詞(旧「Ha ha, nice! ...」の同文をやめた)', all(F.CHAT[c]['dflt'] == sig[c] for c in PG) and not [c for c in PG if 'Ha ha, nice' in F.CHAT[c]['dflt']])
chk('A9 手紙の性格メモ(PERSONA)に決め台詞が入る・上限(300字)の内側', all(sig[c] in L.PERSONA[c] and len(L.PERSONA[c]) <= 300 for c in PG), max(len(v) for v in L.PERSONA.values()))
chk('A10 日本語訳がある(場面データの訳にだけ置く)', all(F.SIG[c][1] and F.ASK[c][1] and F.BYE_JP[c] for c in PG))
chk('A11 実在の店名・個人名・値段が無い(数字・$・円・ユーロを入れない)', not [t for t in list(sig.values()) + [v[0] for v in F.ASK.values()] + byes if re.search(r'\d|\$|yen|euro', t, re.I)])
miss = [c for c in PG if sig[c] not in rd('tour/%s/index.html' % PG[c])]
chk('A12 友達になる場面の台詞が、その国のページに入っている(生成が反映されている)', not miss, miss)
chk('A13 チャットのデータ(決め台詞の既定の返し)が、友達が届く国のページに入っている', all(sig[c] in rd('tour/%s/index.html' % PG[F.BY[c]['host']]) for c in PG if F.BY[c]['tr']))

# ---------- B. 商人 ----------
MS = dict((c, SC['%s_ev_merchant' % c]) for c in ['ath', 'rom', 'zur', 'lon', 'nyc', 'bkk'])
t1 = dict((c, MS[c]['pairs'][0]['n']) for c in MS); t2 = dict((c, MS[c]['pairs'][1]['n']) for c in MS)
chk('B1 6都市の商人の口上(1往復目)・半額の言い方(2往復目)がぜんぶ別の文', len(set(t1.values())) == 6 and len(set(t2.values())) == 6)
chk('B2 形は変わらない: 2往復・どちらも選択3つ・割りこみ場面・英文に数字なし',
    all(len(x['pairs']) == 2 and all(len(p['opts']) == 3 for p in x['pairs']) and x.get('ev') == 1 and
        not re.search(r'[0-9$€£%¥]', ' '.join([p['n'] for p in x['pairs']] + [o['y'] + o['rep'][0] for p in x['pairs'] for o in p['opts']])) for x in MS.values()))
chk('B3 ローマ: 半額に、おつまみのおまけがつく(おまけの有無)', 'for free' in t2['rom'] and 'for free' not in ' '.join(t2[c] for c in MS if c != 'rom'), t2['rom'])
chk('B4 ロンドン: 言いながら値段が下がる(値段の言い方)・半額は言い直した値段の半分(七十五)', 'No, no' in t1['lon'] and 'one hundred and fifty' in t1['lon'] and 'seventy-five' in t2['lon'], t1['lon'])
chk('B5 ニューヨーク: 口上が途中で切れて、こちらが先に断れる(口上は「...」で切れる・返しに「I did not even say the price」)',
    t1['nyc'].endswith('...') and any('did not even say' in o['rep'][0] for o in MS['nyc']['pairs'][0]['opts']), t1['nyc'])
chk('B6 バンコク: 何も売らず手を振って去る(半額もなし・値段もなし・手を振る・もう会わない)',
    'No half price' in t2['bkk'] and 'wave' in t2['bkk'] and any('not see you again' in o['rep'][0] for o in MS['bkk']['pairs'][1]['opts']), t2['bkk'])
chk('B7 段はそれぞれ別の条件(おまけ・顔なじみ・値段・先に断る・手を振る)で、アテネは基準のまま(旧と同じ口上)',
    t1['ath'].startswith('Hello, my friend! A flower for you!') and t2['ath'] == 'Okay, okay! Half price, only ten euros! Just one flower!')
V = [v for v in M.VARIANTS]
chk('B8 チューリッヒの「You again」は、アテネかローマで商人に会っていたときだけ(種は2つ・同じ台詞)',
    sorted(v[2] for v in V) == ['ath_ev_merchant', 'rom_ev_merchant'] and all(v[0] == 'zur_ev_merchant' and v[1] == 0 and v[3].startswith('You again') for v in V))
zjs = rd('tour/zurich/index.html')
chk('B9 チューリッヒのページに、持ち越しの台詞(vr)が入っている・ほかの都市の商人には入っていない',
    zjs.count('You again, my friend!') >= 2 and not any('You again, my friend!' in rd('tour/%s/index.html' % PG[c]) for c in ['ath', 'rom', 'lon', 'nyc', 'bkk']))
plain = ' '.join(t1.values()).lower() + ' '.join(t2.values()).lower()
chk('B10 商人は脅さない・追わない(threat / follow / touch / police / scared / dangerous を言わない)', not re.search(r'\b(threat|follow|touch|police|scared|dangerous)\b', plain))

# ---------- C. カール(ヘッドレス) ----------
HOOK = "requestAnimationFrame(frame);\n})();"
EXPOSE = ("window.__T={G:G,save:save,PBY:PBY,PREF:PREF,Snd:Snd,CARLC:CARLC,storeSave:storeSave,carlSv:carlSv,carlScene:carlScene,carlDue:carlDue,carlMove:carlMove,carlDone:carlDone,"
          "carlClose:carlClose,startVid:startVid,finishScene:finishScene,showMap:showMap,lockedPlace:lockedPlace,setRun:function(v){CARL_RUN=v},"
          "get MODE(){return MODE},get MODES(){return MODES},get CE(){return CE},get CARL(){return CARL}};")
def hooked(route):
    r = route.fetch(); body = r.text()
    if HOOK not in body: route.fulfill(response=r); return
    route.fulfill(response=r, body=body.replace(HOOK, EXPOSE + HOOK, 1))
def mkctx(br, carl=None):
    ctx = br.new_context(viewport={'width': 390, 'height': 780}, permissions=['microphone'])
    ctx.add_init_script(INIT)
    sv = {'seen': {'nbo_immig1': 1}, 'ticket': 'ow'}
    if carl: sv['carl'] = carl
    ctx.add_init_script("if(!localStorage.getItem('__s')){localStorage.setItem('__s','1');localStorage.setItem('kanpe-set-v1',JSON.stringify({v:1,vmode:'pick'}));localStorage.setItem('kanpe-tour-save-v1',%s)}" % json.dumps(json.dumps(sv)))
    ctx.route(re.compile(r'^https?://(?!127\.0\.0\.1).*'), lambda r: r.abort())
    ctx.route(re.compile(r'.*/tour/(.*/)?index\.html.*'), hooked)
    return ctx
def open_map(p, url):
    p.goto(url); p.wait_for_timeout(1500)
    for i in range(6):
        if p.evaluate("()=>window.__T&&__T.G.view==='map'&&!document.querySelector('.trip-ov')"): break
        p.mouse.click(4, 450); p.wait_for_timeout(700)
def dest_of(p):
    return p.evaluate("()=>{var L=(__T.MODES[__T.MODE].p||[]).filter(function(q){return q.x!=null&&!__T.lockedPlace(q.id)}).map(function(q){return q.id});return L[0]}")

srv = serve(ROOT); base = 'http://127.0.0.1:%d/' % srv.server_address[1]
errs = []
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox', '--autoplay-policy=no-user-gesture-required'])
    ctx = mkctx(br); p = ctx.new_page(); p.on('pageerror', lambda e: errs.append(str(e)[:150]))
    open_map(p, base + 'tour/athens/index.html?ev=off&mr=0')
    d = dest_of(p)
    c0 = p.evaluate("()=>__T.carlSv()")
    chk('C1 最初の save.carl: 場面の数 sc=0・目安 sth=45(失敗ベースの lu=0・th=5 はそのまま)', c0['sc'] == 0 and c0['sth'] == 45 and c0['lu'] == 0 and c0['th'] == 5, c0)
    # 数え方
    r = p.evaluate("""()=>{var S={d:{},vid:'t1'};__T.carlScene(S);__T.carlScene(S);var a=__T.carlSv().sc;
      __T.carlScene({d:{camp78:1},vid:'camp_demo1'});__T.carlScene({d:{},vid:'camp_x'});var b=__T.carlSv().sc;
      __T.G.camp=1;__T.carlScene({d:{},vid:'t2'});__T.G.camp=0;var c=__T.carlSv().sc;
      __T.setRun({n:0});__T.carlScene({d:{},vid:'t3'});__T.setRun(null);var e=__T.carlSv().sc;
      __T.carlScene({d:{},vid:'t4'});return [a,b,c,e,__T.carlSv().sc]}""")
    chk('C2 同じ場面は1回だけ数える(1)・合宿の場面と合宿中(camp)・カールの練習の最中は数えない(1,1,1)・ふつうの場面は数える(2)', r == [1, 1, 1, 1, 2], r)
    # 本物の finishScene で数える(ふつうの場面と割りこみ場面)
    p.evaluate("()=>{__T.carlSv().sc=0;__T.storeSave()}")
    pl = p.evaluate("()=>{var q=(__T.MODES[__T.MODE].p||[]).filter(function(q){return q.v&&q.v.length})[0];return q&&q.id}")
    vid = p.evaluate("(id)=>__T.PBY[id].v[0]", pl)
    p.evaluate("([id,v])=>{__T.startVid(__T.PBY[id],v,null)}", [pl, vid]); p.wait_for_timeout(800)
    p.evaluate("()=>{__T.finishScene()}"); p.wait_for_timeout(600)
    n1 = p.evaluate("()=>__T.carlSv().sc")
    chk('C3 本物の finishScene で場面が1つ数えられる(sc=1)', n1 == 1, (pl, vid, n1))
    # 目安: 失敗ゼロの人。sc が目安(45)に届くまで来ない・届いた次の移動で来る
    p.evaluate("()=>{var c=__T.carlSv();c.sc=0;c.lu=0;__T.storeSave()}")
    p.evaluate("()=>{for(var i=0;i<44;i++)__T.carlScene({d:{},vid:'s'+i})}")
    chk('C4 場面44(目安45の手前)では、移動してもカールは来ない・carlDue=false', p.evaluate("()=>[__T.carlDue(),__T.carlMove(%r)]" % d) == [False, False])
    p.evaluate("()=>{__T.carlScene({d:{},vid:'s44'})}")
    r = p.evaluate("(d)=>[__T.carlDue(),__T.carlMove(d),!!__T.CE]", d)
    chk('C5 場面45(目安)に届くと、失敗ゼロでも次の移動でカールが現れる(1回目=おじいさん)', r == [True, True, True] and p.evaluate("()=>__T.CE.n") == 0, r)
    p.evaluate("()=>{__T.carlClose()}")
    # 無声モードは従来どおり来ない
    p.evaluate("()=>{__T.PREF.silent=true}")
    r = p.evaluate("(d)=>[__T.carlDue(),__T.carlMove(d),!!__T.CE]", d)
    chk('C6 無声モードでは、場面の数が届いていても来ない(現行維持)', r == [True, False, False], r)
    p.evaluate("()=>{__T.PREF.silent=false}")
    # 失敗ベースは従来どおり(sc が少なくても lu が目安に届けば来る)
    p.evaluate("()=>{var c=__T.carlSv();c.sc=0;c.lu=c.th;__T.storeSave()}")
    r = p.evaluate("(d)=>[__T.carlDue(),__T.carlMove(d)]", d)
    chk('C7 失敗ベース(ルルに言わせた回数が目安)は従来どおり: 場面の数が0でも来る', r == [True, True], r)
    p.evaluate("()=>{__T.carlClose()}")
    ctx.close()

    # 失敗ゼロの人が最短の1周(238場面)を通す想定: 場面を1つ終えるたびに移動する。遭遇は「読む」(carlDone)で数をリセット
    ctx = mkctx(br); p = ctx.new_page(); p.on('pageerror', lambda e: errs.append(str(e)[:150]))
    open_map(p, base + 'tour/athens/index.html?ev=off&mr=0')
    d = dest_of(p)
    enc = []
    for i in range(1, 239):
        p.evaluate("(i)=>{__T.carlScene({d:{},vid:'sim'+i})}", i)
        if p.evaluate("(d)=>__T.carlMove(d)", d):
            n = p.evaluate("()=>__T.CE.n")
            enc.append((i, n))
            p.evaluate("()=>{var c=__T.CE;__T.carlClose();__T.setRun({n:c.n,sc:c.sc,dest:null});__T.carlDone()}")
            for _ in range(200):
                if not p.evaluate("()=>{if(__T.CE&&__T.CE.tap)__T.CE.tap();return !!__T.CE}"): break
                p.wait_for_timeout(60)
            p.evaluate("()=>{__T.showMap()}")
    st = p.evaluate("()=>__T.carlSv()")
    chk('C8 失敗ゼロの人(ルルに言わせない)が最短の1周(238場面)を通すと、カールに3回以上会う', len(enc) >= 3, enc)
    chk('C9 3回目(名乗り)は、遅くても165場面目まで(目安 45+60+60)・1周の7割より手前', len(enc) >= 3 and enc[2][0] <= 165 and enc[2][0] <= 238 * 0.7, enc)
    chk('C10 3回目の遭遇のあと、名前が分かる(named=1・「おじいさん」→「カール」)', st['n'] >= 3 and st['named'] == 1, st)
    gaps = [enc[0][0]] + [enc[k][0] - enc[k - 1][0] for k in range(1, len(enc))]
    chk('C11 遭遇の間隔は 1回目45・2回目以降50〜60場面(遭遇のあとに両方0へ戻る)', gaps[0] == 45 and all(50 <= g <= 60 for g in gaps[1:]), gaps)
    chk('C12 遭遇のあと lu=0・sc=0・目安が引き直される', st['lu'] == 0 and 50 <= st['sth'] <= 60 and 4 <= st['th'] <= 6, st)
    chk('C13 エラーなし', p.evaluate("()=>window.__errs") == [] and not errs, (p.evaluate("()=>window.__errs"), errs))
    ctx.close()
    br.close()

print('\n失敗:', bad if bad else 'なし')
sys.exit(1 if bad else 0)
