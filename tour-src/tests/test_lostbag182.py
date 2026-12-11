# -*- coding: utf-8 -*-
"""タスク182(荷物ロストの回収)の恒常テスト。使い方: python3 -I tour-src/tests/test_lostbag182.py
 決まり(キング判断済み 2026-12-11): 荷物ロストの出来事は全編で1回だけ(ニューヨーク)。次の都市ホノルルのホテルで届く。
 A. 台本: ロストはニューヨーク1場面だけ／ローマ・リスボン・ホノルルは別の小さな困りごと(5往復・選択1回・語5つ・数字なし)／台本の総量(往復・語数)は減っていない
 B. 手がかり: ニューヨークのホテル(nyc_hotel1)の最後の1行が、nyc_bag1 を遊んだ人にだけ「まだ届いていない」に差しかわる(出来事の中で言う)
 C. 回収: ホノルルのホテルの場所に入るとき、nyc_bag1 を遊んだ人にだけ1回、フロントが「届いた」。遊んでいない人には出ない・2回目は出ない・友達の手紙より先
 D. 既存の持ち越しと矛盾しない(リボン k／f1 の置き場・need の使い方は同じ型・ID の重複なし)
 マイク・実機の見え方・実機の音は確認できない(ブラウザの音声は偽物に差しかえて進める)。"""
import os, sys, re, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, 'flow025'))
sys.path.insert(0, os.path.dirname(HERE))
from play import serve, ROOT, INIT
from playwright.sync_api import sync_playwright

bad = []
def chk(name, ok, val=''):
    print(('OK  ' if ok else 'NG  ') + name, val if val != '' else '')
    if not ok: bad.append(name)

os.chdir(os.path.dirname(HERE))
import data, lost_bag_data, letter_data, event_data, doha_data
D = {x['id']: x for x in data.D}

def text_of(x):
    t = []
    for p in x['pairs']:
        if isinstance(p, dict):
            t += ([p.get('n', '')] + [q.get('y', '') for q in p['opts']] + [q['rep'][0] for q in p['opts'] if q.get('rep')]) if p.get('opts') else [p.get('n', ''), p.get('y', '')]
        else:   # 古い形(タプル)の場面は、文字列の要素だけを集める(全場面の数え上げ用)
            t += [e for e in p if isinstance(e, str)]
    return ' '.join(t).replace('*', '')

BAGS = ['rom_bag1', 'lis_bag1', 'nyc_bag1', 'hnl_bag1']
LOST = re.compile(r"not come out|not coming out|did not come out|has not come out|is missing|are missing|not here\b|is not here|baggage service office|baggage desk|baggage office|trace your bag", re.I)

# ---------- A. 台本 ----------
lost_scenes = [i for i in BAGS if LOST.search(text_of(D[i]))]
chk('A ロストの場面は全編でニューヨークの1つだけ(ローマ・リスボン・ホノルルは届け出の言葉を使わない)', lost_scenes == ['nyc_bag1'], lost_scenes)
all_lost = sorted(k for k, x in D.items() if not x.get('ev') and re.search(r"(bag|suitcase)[^.?!]{0,40}(not come out|not coming out|missing)|(missing|not coming out)[^.?!]{0,40}(bag|suitcase)", text_of(x), re.I))
chk('A 全場面を数えても、荷物が出ない・見つからない場面はニューヨーク1つだけ', all_lost == ['nyc_bag1'], all_lost)
for i in ['rom_bag1', 'lis_bag1', 'hnl_bag1']:
    x = D[i]; forks = [p for p in x['pairs'] if p.get('opts')]
    chk('A %s: 5往復・flow2・conv・語5つ・選択1回(カード式・2択)・fork の語は単語表にある・数字なし' % i,
        len(x['pairs']) == 5 and x.get('flow2') == 1 and x.get('conv') == 1 and len(x['words']) == 5 and len(forks) == 1 and forks[0].get('cards') == 1
        and len(forks[0]['opts']) == 2 and all(w in [a for a, b in x['words']] for w in forks[0]['fork']['tw']) and not re.search(r'[0-9]', text_of(x)))
x = D['nyc_bag1']
chk('A nyc_bag1: ロストの流れは残る(belt・screen・baggage office・tag・not coming out)で、届け先は「次のホテル」・ハワイへ行くと言う',
    all(s in text_of(x).lower() for s in ['belt', 'screen', 'baggage office', 'tag', 'not coming out', 'your next hotel', 'hawaii']) and len(x['pairs']) == 5)
chk('A リスボンの出発は「荷物の札はニューヨーク。向こうで受け取る」のまま(ロストの前ふり)', 'tag says new york' in text_of(D['lis_dep_checkin1']).lower())
# 総量: 4つのbag1の往復・英語の語数は、変更前(往復20・語572。この数え方=相手の台詞・自分の台詞・選択肢とその返事を全部)より減らさない。届いた場面を足すので全体は増える
words = lambda t: len(re.findall(r"[A-Za-z']+", t))
rounds = sum(len(D[i]['pairs']) for i in BAGS) + len(D['hnl_ev_bag']['pairs'])
w = sum(words(text_of(D[i])) for i in BAGS + ['hnl_ev_bag'])
chk('A 台本の総量が減っていない(変更前は往復20・英語の語572=この数え方。いまは往復%d・語%d)' % (rounds, w), rounds >= 20 and w >= 572, (rounds, w))

dv = D['hnl_ev_bag']
dt = text_of(dv)
chk('A 届いた場面 hnl_ev_bag: 出来事(ev・auto)・短い場面(short)・2往復・ホテルのフロント(h_front)・数字なし・日本語の訳つき・「ニューヨークから届いた」',
    dv.get('ev') == 1 and dv.get('auto') == 1 and dv.get('kind') == 'short' and len(dv['pairs']) == 2 and dv['sp'] == 'h_front' and dv['bg'] == 'hnhotel'
    and 'new york' in dt.lower() and 'has come' in dt.lower() and not re.search(r'[0-9]', dt) and all(p['njp'] and p['yjp'] for p in dv['pairs']))
chk('A 個人名・店名・航空会社名を入れていない', not re.search(r"\b(mr|mrs|ms|united|airlines?|airways)\b", dt, re.I))

# ---------- B. 手がかり(nyc_hotel1) ----------
hint = [v for v in lost_bag_data.VARIANTS if v[0] == 'nyc_hotel1']
chk('B 手がかりは nyc_hotel1 の最後の相手の台詞(4)を、nyc_bag1 を遊んだ人にだけ差しかえる(1か所)', len(hint) == 1 and hint[0][1] == 4 and hint[0][2] == 'nyc_bag1', hint)
chk('B 手がかりの文は「まだ届いていない(not here yet)」・届いたらハワイへ送る・数字なし', 'not here yet' in hint[0][3].lower() and 'hawaii' in hint[0][3].lower() and not re.search(r'[0-9]', hint[0][3]) and hint[0][4])
html_nyc = open(os.path.join(ROOT, 'tour/newyork/index.html'), encoding='utf-8').read()
chk('B 生成物: ニューヨークのページの nyc_hotel1 に vr(種=nyc_bag1)が入っている', re.search(r'"s":\s*"nyc_bag1"[^}]*not here yet', html_nyc) is not None)
chk('B 元の台詞は残る(nyc_bag1 を遊んでいない人は今までどおり)', "Call the front desk any time. Welcome to New York!" in html_nyc)

# ---------- C. 回収(ホノルルのホテル) ----------
sl = [s for s in lost_bag_data.SLOTS if s['vid'] == 'hnl_ev_bag']
chk('C 置き場: ホノルルのホテル(hnhotel)に入るとき・nyc_bag1 を遊んだ人だけ・決まった出会い(sign=0)', len(sl) == 1 and sl[0]['at'] == 'enter' and sl[0]['key'] == 'hnhotel' and sl[0]['need'] == 'nyc_bag1' and sl[0]['sign'] == 0, sl)
html_hnl = open(os.path.join(ROOT, 'tour/honolulu/index.html'), encoding='utf-8').read()
m = re.search(r'var EVSLOTS=(\[.*?\]);\n', html_hnl, re.S)
slots = json.loads(m.group(1)) if m else []
ids = [s['id'] for s in slots]
chk('C 生成物: EVSLOTS に bagback があり、友達の手紙(lt_*)より前にある', 'bagback' in ids and all(ids.index('bagback') < ids.index(i) for i in ids if i.startswith('lt_')), ids[:6])
chk('C 回収の場面はホノルルのページにだけある(ほかの都市の台本には入らない)', '"hnl_ev_bag"' in html_hnl and all('"hnl_ev_bag"' not in open(os.path.join(ROOT, 'tour/%s/index.html' % c), encoding='utf-8').read().split('var EVSLOTS=')[0] for c in ['newyork', 'lisbon', 'rome', 'sydney']))
chk('C 友達の手紙(lt_lis)はホノルルのホテルに残っている(荷物→手紙の順に続けて開く)', letter_data.PAGES['lis'] == 'hon' and any(s['id'] == 'lt_lis' for s in letter_data.SLOTS))

# ---------- D. 既存の持ち越しと矛盾しない ----------
allslots = lost_bag_data.SLOTS + letter_data.SLOTS + event_data.SLOTS + doha_data.SLOTS
idl = [s['id'] for s in allslots]
chk('D 置き場の ID に重複がない(リボン f1・k／手紙 lt_*／bagback)', len(idl) == len(set(idl)), [i for i in idl if idl.count(i) > 1])
rib = [s for s in allslots if s['id'] in ('f1', 'k')]
chk('D リボンの置き場(f1=ナイロビ機内 sign=0／k=ドーハのゲート need=doh_bag2)は変えていない', {s['id']: (s['vid'], s.get('need')) for s in rib} == {'f1': ('nbo_ev_f1_ribbon', None), 'k': ('doh_ev_k_ribbon', 'doh_bag2')})
chk('D need に使う nyc_bag1 は実在する場面(遊ぶと save.seen に入る通常の場面)', 'nyc_bag1' in D and not D['nyc_bag1'].get('ev'))
chk('D 赤いリボン・落とし物(hnd_return)の場面は変えていない(台詞が残っている)', 'my ribbon is still on' in text_of(D['doh_ev_k_ribbon']).lower() and 'hnd_return' in D)

# ---------- E. ブラウザ(ホノルル) ----------
HOOK = "requestAnimationFrame(frame);\n})();"
def hooked(route):
    r = route.fetch(); b = r.text(); assert HOOK in b
    route.fulfill(response=r, body=b.replace(HOOK, "window.__T={G:G,PBY:PBY,DLG:DLG,save:save,enterPlace:enterPlace,storeSave:storeSave};" + HOOK, 1))
srv = serve(ROOT); base = 'http://127.0.0.1:%d' % srv.server_address[1]
ERR = []
def fresh(br, seen):
    ctx = br.new_context(viewport={'width': 390, 'height': 780}); ctx.add_init_script(INIT)
    q = ctx.new_page(); q.on('pageerror', lambda e: ERR.append(str(e)[:160]))
    q.route(re.compile(r'/tour/honolulu/(index\.html)?(\?.*)?$'), hooked)
    q.goto(base + '/tour/honolulu/index.html'); q.wait_for_timeout(1800)
    q.evaluate("(s)=>{var T=window.__T;T.save.seen=s;T.save.ev=T.save.ev||{};T.save.ev.fired={};T.storeSave()}", seen)
    return ctx, q
def enter(q):
    q.evaluate("()=>{window.__T.enterPlace('hnhotel')}"); q.wait_for_timeout(1200)
    return q.evaluate("()=>{var T=window.__T;return {vid:T.G.scene&&T.G.scene.vid,fired:Object.keys(T.save.ev.fired)}}")
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox', '--autoplay-policy=no-user-gesture-required'])
    ctx, q = fresh(br, {'nyc_bag1': 1}); r = enter(q)
    chk('E1 nyc_bag1 を遊んだ人がホテルに入ると、最初に「荷物が届いた」場面(hnl_ev_bag)が開き、置き場が使用済みになる', r['vid'] == 'hnl_ev_bag' and 'bagback' in r['fired'], r)
    shown = q.evaluate("()=>document.getElementById('msg')?document.getElementById('msg').textContent:''")
    chk('E1b 画面に出る最初の文は荷物の知らせで、日本語の地の文は出ない', 'A bag has come for you' in shown and not re.search(r'[぀-ヿ㐀-鿿]', shown), shown[:80])
    q.evaluate("()=>{window.__T.G.scene=null}")
    r2 = enter(q)
    chk('E2 同じ人が2回目に入っても「荷物が届いた」は出ない(1回だけ)', r2['vid'] != 'hnl_ev_bag', r2)
    ctx.close()
    ctx, q = fresh(br, {}); r = enter(q)
    chk('E3 nyc_bag1 を遊んでいない人には「荷物が届いた」は出ない(ロストが無かった人に届かない)', r['vid'] != 'hnl_ev_bag' and 'bagback' not in r['fired'], r)
    ctx.close()
    br.close()
chk('E JSエラーなし', not ERR, ERR)
print('\n%d 失敗' % len(bad)); sys.exit(1 if bad else 0)
