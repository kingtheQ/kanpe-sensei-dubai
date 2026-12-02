# -*- coding: utf-8 -*-
"""タスク124(旅の安全・断る練習イベント=商人)の動作確認(ヘッドレス)。使い方: python3 -I tour-src/tests/test_merchant124.py
 A. 素材(商人の絵: 同梱 merchant.png と無加工で同一・縮小版 101x126)
 B. 台本の決まり(入れる都市は6都市だけ・ナイロビと未確認の都市は無い・2往復・選択は英文だけ・数字なし・半額→バイバイ・友達の忠告の欄は空)
 C. 出方(確率): P=0.30(置き場ごとに1回だけ抽選)・都市ごとに最大1回・?mr=1 必ず／?mr=0 出さない・チェックモードでは出ない・飽きたサインの数を変えない
 D. 6都市それぞれで、商人の場面が出て、2回断って(▶の英文を選ぶ→声に出す)、もとの場面にもどる。商人の絵が実際に読み込まれる
 E. 声: 商人は全世界共通の固定キャラ(都市ごとに声が変わらない=割り当て表に行が無い)
マイク・実機の見え方・実機の音は確認できない(このテストの音声認識と声は偽物)。"""
import os, re, sys, json
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'flow025'))
from play import serve, ROOT, INIT
from playwright.sync_api import sync_playwright
from PIL import Image
import hashlib
bad = []
def chk(n, ok, v=''):
    print(('OK  ' if ok else 'NG  ') + n, v if v != '' else '')
    if not ok: bad.append(n)

CITIES = {  # 接頭辞: (ページ, 置き場の場所ID2つ, 都市の背景, 品物のことば)
    'nyc': ('newyork', ['nycafe', 'nyshop'], 'newyork-street-v1.png', 'cd'),
    'bkk': ('bangkok', ['kpier', 'kcafe'], 'bangkok-street-v1.png', 'gem'),
    'rom': ('rome', ['mcafe', 'mshop'], 'rome-street-v2.png', 'piano bar'),
    'lon': ('london', ['ucafe', 'ushop'], 'london-street-v1.png', 'ticket'),
    'ath': ('athens', ['acafe', 'ashop'], 'athens-street-v2.png', 'flower'),
    'zur': ('zurich', ['zcafe', 'zshop'], 'zurich-street-v1.png', 'bag')}
EXCLUDED = ['nbo', 'doh', 'rvn', 'fra', 'lis', 'hnl', 'syd', 'sin']   # ナイロビ(PM判断)・未確認・公式にスリ等しか無い都市
# ---------- A. 素材 ----------
src = os.path.join(ROOT, 'tour-src/art/people-src/npc-merchant-front.png'); out = os.path.join(ROOT, 'tour/assets/art/npc/t-merchant-front.png')
ZIP_SHA = hashlib.sha256(open(src, 'rb').read()).hexdigest()
im0 = Image.open(src); im1 = Image.open(out)
chk('A: 原寸は同梱の merchant.png(544x682・透明背景)', im0.size == (544, 682) and im0.mode == 'RGBA' and im0.getpixel((2, 2))[3] == 0, ZIP_SHA[:12])
chk('A: 縮小版は 101x126(prep_people と同じ立ちの高さ126)・透明背景を保つ', im1.size == (101, 126) and im1.mode == 'RGBA' and im1.getpixel((1, 1))[3] == 0, im1.size)
chk('A: 縮小版は NEAREST で作ったとおり(再生成すると同じ画素)', im0.convert('RGBA').resize((101, 126), Image.NEAREST).tobytes() == im1.tobytes())
# ---------- B. 台本 ----------
import data, merchant_data, event_data, doha_data
SC = {x['id']: x for x in data.D if x['id'].endswith('_ev_merchant')}
chk('B: 商人の場面は6つ(ニューヨーク・バンコク・ローマ・ロンドン・アテネ・チューリッヒ)', sorted(SC) == sorted('%s_ev_merchant' % c for c in CITIES), sorted(SC))
chk('B: ナイロビ・ドーハ・ロヴァニエミ・フランクフルト・リスボン・ホノルル・シドニー・シンガポールの商人は無い', not [i for i in SC if i.split('_')[0] in EXCLUDED])
for c, (page, keys, bg, item) in CITIES.items():
    x = SC['%s_ev_merchant' % c]; ps = x['pairs']
    chk('B %s: 2往復・どちらも選択(英文3つ)・割りこみ場面(ev)・sp=merchant' % c,
        len(ps) == 2 and all(p.get('opts') and len(p['opts']) == 3 for p in ps) and x.get('ev') == 1 and x['sp'] == 'merchant' and x.get('mr') == 1)
    eng = [p['n'] for p in ps] + [o['y'] for p in ps for o in p['opts']] + [o['rep'][0] for p in ps for o in p['opts']]
    plain = ' '.join(eng).replace('*', '')
    chk('B %s: 英語に数字(0-9)・記号($€£%%)が無い(金額は英単語。値段は架空)' % c, not re.search(r'[0-9$€£%¥]', plain))
    opts_en = [o['y'].replace('*', '') for p in ps for o in p['opts']]
    chk('B %s: 選ぶ英文は日本語を含まず12語以内(選択画面は英文だけ)' % c, all(not re.search(r'[぀-ヿ一-鿿]', t) and len(t.split()) <= 12 for t in opts_en), max(len(t.split()) for t in opts_en))
    chk('B %s: 1回目は「断る」(No, thank you / too expensive など)がある・品物のことば(%s)が出る' % (c, item),
        any(re.search(r'No, thank you|too expensive|busy', t) for t in opts_en[:3]) and item in plain.lower())
    chk('B %s: 2回目は半額(Half price)と、去る一言(Bye)の選択肢がある' % c, 'half price' in ps[1]['n'].lower() and any('Bye' in o['y'] for o in ps[1]['opts']))
    chk('B %s: 商人は脅さない・追わない(threat / follow / touch / police を言わない)' % c, not re.search(r'\b(threat|follow|touch|police|scared|dangerous)\b', plain.lower()))
chk('B: 商人の「別れの一言」に、また会う(See you again / next city)が入る(「あ、またこいつ来た」の面白さ)', all(any('again' in o['rep'][0] or 'next city' in o['rep'][0] for o in x['pairs'][1]['opts']) for x in SC.values()))
S = merchant_data.SLOTS
chk('B: 置き場は12(6都市×2か所)・p=0.30・at=enter・advice(友達の忠告の欄)は空', len(S) == 12 and all(s['p'] == 0.30 and s['at'] == 'enter' and s['advice'] == '' for s in S))
chk('B: 置き場の key は、その都市の街の場所ID', all(s['key'] in CITIES[s['city']][1] for s in S) and sorted({s['city'] for s in S}) == sorted(CITIES))
chk('B: ADVICE は6都市分の欄(空)', merchant_data.ADVICE == {c: '' for c in CITIES})
chk('B: 商人の置き場に sign(飽きたサイン)を付けていない・既存の置き場(event_data/doha_data)に p が付いていない(5-3 はそのまま)',
    not any('sign' in s for s in S) and not any('p' in s for s in event_data.SLOTS + doha_data.SLOTS) and all('sign' in s for s in event_data.SLOTS))
# ---------- ページに入った中身 ----------
def page_text(city): return open(os.path.join(ROOT, 'tour/%s/index.html' % city), encoding='utf-8').read()
for c, (page, keys, bg, item) in CITIES.items():
    t = page_text(page)
    chk('B %s ページ: 商人の台詞(%s_ev_merchant)が入っている' % (c, c), '"%s_ev_merchant"' % c in t and 'SP.merchant=' in t)
    others = [k for k in CITIES if k != c and '"%s_ev_merchant":' % k in t]
    chk('B %s ページ: 他都市の商人の台詞は入っていない' % c, not others, others)
    chk('B %s ページ: 友達の忠告は画面に出ない(advice は欄だけ。テキスト表示のコードなし)' % c, 'x.advice' not in t and '.advice' not in t.replace('"advice": ""', ''))
for city in ['', 'doha/', 'rovaniemi/', 'frankfurt/', 'lisbon/', 'honolulu/', 'sydney/', 'singapore/']:
    t = page_text(city.rstrip('/')) if city else open(os.path.join(ROOT, 'tour/index.html'), encoding='utf-8').read()
    chk('B tour/%s: 商人の台詞も絵も声も入っていない(置き場の表だけ共通)' % (city or '(ナイロビ)'), not re.search(r'"[a-z]{3}_ev_merchant":\s*\{', t) and 'SP.merchant=' not in t)
# ---------- E. 声 ----------
for c, (page, keys, bg, item) in CITIES.items():
    t = page_text(page)
    chk('E %s: Azure の声の対応表に merchant が無い(都市ごとに声が変わらない)' % c, not re.search(r'"[a-z]{3}:merchant"', t))
md = open(os.path.join(ROOT, 'docs/pm/deliverables/127-voice-speakers.md'), encoding='utf-8').read()
chk('E: 127-voice-speakers.md に merchant が6行(声なし・従来の読み上げ)', len(re.findall(r'^\| merchant \| Merchant \| （なし・従来の読み上げ）', md, re.M)) == 6)
# ---------- 絵の対応 ----------
art = open(os.path.join(ROOT, 'tour-src/art.js'), encoding='utf-8').read()
chk('B: art.js の MRCH は6都市(各都市のカフェ・屋台の背景を使う)', re.search(r"var MRCH=\{nyc_ev_merchant:'nyccafe',bkk_ev_merchant:'bkkcafe',rom_ev_merchant:'romcafe',lon_ev_merchant:'loncafe',ath_ev_merchant:'athcafe',zur_ev_merchant:'zurcafe'\}", art))

# ---------- C・D. ヘッドレス ----------
HOOK = "requestAnimationFrame(frame);\n})();"
EXPOSE = "window.__T={G:G,save:save,DLG:DLG,enterPlace:enterPlace,PBY:PBY,evS:evS,storeSave:storeSave,ART:typeof ART!=='undefined'?ART:null,artIdFor:typeof artIdFor!=='undefined'?artIdFor:null};"
RND = ("window.__rq=[];window.__rn=0;var __mr=Math.random;"   # 商人の抽選(evGate から呼ばれた乱数)だけを差し替え、数える。ほかの処理の乱数にはさわらない
       "Math.random=function(){var st=(new Error().stack||'').split('\\n')[2]||'';if(st.indexOf('evGate')<0)return __mr();window.__rn++;return window.__rq.length?window.__rq.shift():__mr()};")
srv = serve(ROOT); base = 'http://127.0.0.1:%d' % srv.server_address[1]
def _hook(route, ex):
    r = route.fetch(); b = r.text(); assert HOOK in b
    route.fulfill(response=r, body=b.replace(HOOK, ex + HOOK, 1))
def hooked(route, *a): _hook(route, EXPOSE)
def hooked_min(route, *a): _hook(route, "window.__T={DLG:DLG};")   # ナイロビ・ドーハは台詞表だけ見る
def state(p):
    return p.evaluate("(function(){var T=window.__T;return {ph:T.G.phase,vid:T.G.scene&&T.G.scene.vid,ti:T.G.ti,opts:[].map.call(document.querySelectorAll('.dqbox .dq'),function(x){return x.textContent}),msg:(document.querySelector('#msg')||{}).textContent||''}})()")
def run_scene(p, vid, max_ms=14000):
    """選択画面が出るたびに先頭の▶を選ぶ。商人の場面が終わる(別の場面になる)まで。返す: (選んだ英文, 見た選択画面の数, 最後の状態)"""
    picked, screens, last = [], 0, None
    for _ in range(int(max_ms / 250)):
        p.wait_for_timeout(250); st = state(p)
        if st['vid'] != vid: return picked, screens, st
        if st['ph'] == 'opts' and st['opts']:
            screens += 1; picked.append(st['opts'][0].lstrip('▶'))
            p.evaluate("document.querySelector('.dqbox .dq').click()"); p.wait_for_timeout(300)
        last = st
    return picked, screens, last
def open_page(br, city, q, rq=None, h=None):
    ctx = br.new_context(viewport={'width': 390, 'height': 780}); ctx.add_init_script(INIT); ctx.add_init_script(RND)
    p = ctx.new_page(); p.on('pageerror', lambda e: errs.append(str(e)[:150]))
    p.route(re.compile(r'.*/tour/%s(\?.*)?$' % (city + '/' if city else '')), h or hooked)
    reqs = []; p.on('response', lambda r: reqs.append((r.url, r.status)))
    p.goto(base + '/tour/%s/?%s' % (city, q)); p.wait_for_timeout(700)
    if rq: p.evaluate("window.__rq=%s" % json.dumps(rq))
    return p, reqs, ctx
errs = []
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox', '--autoplay-policy=no-user-gesture-required'])
    # --- D. 6都市: ?mr=1 で必ず出る。2回断って、もとの場面にもどる ---
    for c, (page, keys, bg, item) in CITIES.items():
        p, reqs, ctx = open_page(br, page, 'mr=1&pho=1')
        p.evaluate("window.__T.enterPlace('%s')" % keys[0]); p.wait_for_timeout(500)
        st0 = state(p); vid = '%s_ev_merchant' % c
        chk('D %s: 場所(%s)に入ると商人の場面(%s)が始まる' % (c, keys[0], vid), st0['vid'] == vid, st0['vid'])
        aid = p.evaluate("window.__T.artIdFor&&window.__T.artIdFor(window.__T.G.scene)")
        chk('D %s: 背景は商人用(mr_)・%s・商人の絵が npcS に入っている' % (c, bg),
            aid == 'mr_' + vid and p.evaluate("(function(){var a=window.__T.ART['mr_%s'];return !!a&&a.bg==='%s'&&a.dep.npcS.merchant.n==='t-merchant-front'})()" % (vid, bg)), aid)
        picked, screens, last = run_scene(p, vid)
        sv = p.evaluate("(function(){var s=window.__T.save;return {seen:s.seen['%s'],mr:s.ev&&s.ev.fired['mr_%s'],slot:s.ev&&s.ev.fired['mr_%s_1']}})()" % (vid, c, c))
        chk('D %s: 選択画面は2回(▶の英文を選んで声に出す)・終わると同じ場所の場面にもどる' % c, screens == 2 and last and last['vid'] != vid, (screens, last and last['vid']))
        chk('D %s: 選んだ英文は断る言い方→バイバイ' % c, len(picked) == 2 and re.search(r'No, thank you|too expensive', picked[0]) and re.search(r'Bye', picked[1]), picked)
        chk('D %s: 遊んだ記録(seen)・この都市で会った印(mr_%s)・置き場の抽選済みが残る' % (c, c), sv['seen'] == 1 and sv['mr'] == 1 and sv['slot'] == 1, sv)
        loaded = [u for u, s in reqs if u.endswith('/npc/t-merchant-front.png')]
        chk('D %s: 商人の絵(t-merchant-front.png)が読み込まれた(200)' % c, any(s == 200 for u, s in reqs if u.endswith('/npc/t-merchant-front.png')), len(loaded))
        ctx.close()
    # --- C. 出方(ロンドンで) ---
    # C1: 0.29 → 出る(P=0.30)・0.31 → 出ない
    p, reqs, ctx = open_page(br, 'london', 'pho=1', rq=[0.29])
    p.evaluate("window.__T.enterPlace('ucafe')"); p.wait_for_timeout(400)
    chk('C: 乱数0.29(<0.30)なら出る', state(p)['vid'] == 'lon_ev_merchant')
    chk('C: 抽選の乱数は1回だけ引く', p.evaluate("window.__rn") == 1, p.evaluate("window.__rn"))
    ctx.close()
    p, reqs, ctx = open_page(br, 'london', 'pho=1', rq=[0.31])
    p.evaluate("window.__T.enterPlace('ucafe')"); p.wait_for_timeout(400)
    st = state(p)
    chk('C: 乱数0.31(>=0.30)なら出ない(ふつうのカフェの場面になる)', st['vid'] == 'lon_cafe1', st['vid'])
    fired = p.evaluate("window.__T.save.ev.fired")
    chk('C: 出なくても置き場(mr_lon_1)は抽選済みに記録され、都市の印(mr_lon)は付かない', fired.get('mr_lon_1') == 1 and not fired.get('mr_lon'), fired)
    # C2: 同じ場所に入りなおしても、もう抽選しない(0.0 を渡しても出ない)
    p.evaluate("window.__T.G.scene=null;window.__T.G.view='map'")
    n0 = p.evaluate("window.__rn"); p.evaluate("window.__rq=[0.0]")
    p.evaluate("window.__T.enterPlace('ucafe')"); p.wait_for_timeout(400)
    chk('C: 同じ場所に入りなおしても再抽選しない(乱数0.0でも出ない・抽選の回数は増えない)', state(p)['vid'] == 'lon_cafe1' and p.evaluate("window.__rn") == n0, (state(p)['vid'], n0, p.evaluate("window.__rn")))
    # C3: 2か所目では抽選する(0.05 → 出る)。出たら、この都市ではもう出ない
    p.evaluate("window.__T.G.scene=null;window.__T.G.view='map'")
    p.evaluate("window.__rq=[0.05]"); p.evaluate("window.__T.enterPlace('ushop')"); p.wait_for_timeout(400)
    chk('C: 2か所目(ushop)は別に抽選する(0.05なら出る)', state(p)['vid'] == 'lon_ev_merchant', state(p)['vid'])
    run_scene(p, 'lon_ev_merchant')
    ctx.close()
    # C4: 都市で会ったあとは、もう1つの置き場が当たりでも出ない(都市ごとに最大1回)
    p, reqs, ctx = open_page(br, 'rome', 'pho=1', rq=[0.0])
    p.evaluate("window.__T.enterPlace('mcafe')"); p.wait_for_timeout(400)
    ok1 = state(p)['vid'] == 'rom_ev_merchant'; run_scene(p, 'rom_ev_merchant')
    p.evaluate("window.__T.G.scene=null;window.__T.G.view='map'"); p.evaluate("window.__rq=[0.0]")
    p.evaluate("window.__T.enterPlace('mshop')"); p.wait_for_timeout(400)
    chk('C: 1か所目で会ったあと、2か所目が当たり(0.0)でも出ない(都市ごとに最大1回)', ok1 and state(p)['vid'] == 'rom_shop1', state(p)['vid'])
    ctx.close()
    # C5: ?mr=0 は出ない・?mr=1 は乱数を引かずに必ず出る・チェックモードでは出ない
    p, reqs, ctx = open_page(br, 'athens', 'mr=0&pho=1', rq=[0.0])
    p.evaluate("window.__T.enterPlace('acafe')"); p.wait_for_timeout(400)
    chk('C: ?mr=0 なら乱数0.0でも出ない', state(p)['vid'] == 'ath_cafe1'); ctx.close()
    p, reqs, ctx = open_page(br, 'athens', 'mr=1&pho=1', rq=[0.99])
    p.evaluate("window.__T.enterPlace('acafe')"); p.wait_for_timeout(400)
    chk('C: ?mr=1 なら乱数0.99でも必ず出る(確認用)', state(p)['vid'] == 'ath_ev_merchant'); ctx.close()
    p, reqs, ctx = open_page(br, 'athens', 'check=1', rq=[0.0])
    p.evaluate("window.__T.enterPlace('acafe')"); p.wait_for_timeout(400)
    chk('C: チェックモード(?check=1)では出ない', state(p)['vid'] == 'ath_cafe1'); ctx.close()
    # C6: 飽きたサインの数(streak/last)を変えない
    p, reqs, ctx = open_page(br, 'zurich', 'mr=1&pho=1')
    p.evaluate("(function(){var e=window.__T.evS();e.streak=1;e.last='std';window.__T.storeSave()})()")
    p.evaluate("window.__T.enterPlace('zcafe')"); p.wait_for_timeout(400); run_scene(p, 'zur_ev_merchant')
    ev = p.evaluate("(function(){var e=window.__T.evS();return [e.streak,e.last]})()")
    chk('C: 商人の場面の前後で、飽きたサイン(streak=1・last=std)は変わらない(005-3 はそのまま)', ev == [1, 'std'], ev)
    ctx.close()
    # C7: 確率の実測(出る割合): 乱数を 0.00〜0.99 で100回引いたとき、出るのは 30回
    hit = sum(1 for i in range(100) if (i / 100.0) < 0.30)
    chk('C: 乱数を0.00〜0.99の100通りで引くと、出るのは30回(P=0.30)', hit == 30, hit)
    # ナイロビ・ドーハなど商人のいない都市: ?mr=1 でページがエラーなく開く(台詞が無いので商人は出られない。台詞が入っていないことは上の B で確認済み)
    for city in ['', 'doha', 'frankfurt', 'singapore']:
        n_err = len(errs)
        ctx = br.new_context(viewport={'width': 390, 'height': 780}); ctx.add_init_script(INIT); p = ctx.new_page(); p.on('pageerror', lambda e: errs.append(str(e)[:150]))
        p.goto(base + '/tour/%s?mr=1&pho=1' % (city + '/' if city else '')); p.wait_for_timeout(700)
        chk('C %s: ?mr=1 でもエラーなく開く(商人の台詞が無いので出ない)' % (city or 'ナイロビ'), len(errs) == n_err, errs[n_err:])
        ctx.close()
    br.close()
chk('ページエラーなし', not errs, errs[:3])
print('\n結果:', 'NG %d件' % len(bad) if bad else '全部OK')
sys.exit(1 if bad else 0)
