# -*- coding: utf-8 -*-
"""タスク192 の確認。使い方: python3 -I tour-src/tests/test_cards192.py [--quick] [--first]
単語カードは「初めての種類の選択」だけ出し、同じ種類の2回目以降は出さない。カードの文字は英語の短い単語。
 A. 台本データ(ブラウザなし): 全245か所(208で先生30か所を追加)に種類(ck)と英語ラベル(en)がある・英字の1〜3語・日本語なし・種類ごとの最初の場面(登場順)でだけカードが出る数え方になる
 B. 組み上がったページ(tour/*/index.html): ck・en が入っている・カードの文字に日本語(o.card)を使っていない
 C. ヘッドレスで実際に遊ぶ(tour/index.html): 初めての種類はカード(英語)・2回目以降は▶の英文選択(カードなし)・どちらも最後まで進む・
    裏の反応時間(forkNote)はカードの場面だけ・端末に記録され(save.ck)再読み込みしても2回目扱い・登場順に全部遊ぶと、カードが出るのは各種類の最初の場面だけ
 --quick: C16 を最初の6場面だけにする。--first: 種類ごとの最初の場面の一覧を /tmp/first192.json に書く(報告用)。
 マイク・実機の音は確認できない(音声認識と声は偽物)。"""
import os, sys, re, json, glob
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.dirname(HERE)
sys.path.insert(0, SRC); sys.path.insert(0, os.path.join(HERE, 'flow025'))
bad = []
def chk(name, ok, val=''):
    print(('OK  ' if ok else 'NG  ') + name, val if val != '' else '', flush=True)
    if not ok: bad.append(name)
JP = re.compile(r"[぀-ヿ㐀-鿿！-｠]")
QUICK = '--quick' in sys.argv

# ================= A. 台本データ =================
import data, cardlabel_data as C
C.apply(data.D)
rows = []   # (場面ID, 番, 種類, 選択肢)
for x in data.D:
    for i, p in enumerate(x['pairs']):
        if isinstance(p, dict) and p.get('cards'): rows.append((x['id'], i, p['ck'], p['opts']))
chk('A1 カードを出す番は245か所(数えた)', len(rows) == 245, len(rows))
chk('A2 全部に種類(ck)があり、種類の一覧(KINDS)にある', all(r[2] in C.KINDS for r in rows))
chk('A3 全部の選択肢に英語ラベル(en)がある', all(o.get('en') for r in rows for o in r[3]))
chk('A4 英語ラベルは英字の1〜3語で、日本語が混ざらない', all(re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9 ,'?!.+-]*", o['en']) and len(o['en'].split()) <= 3 and not JP.search(o['en']) for r in rows for o in r[3]))
chk('A5 使われていない種類は無い(一覧の全種類が1か所以上で使われる)', set(C.KINDS) == set(r[2] for r in rows), sorted(set(C.KINDS) - set(r[2] for r in rows)))
chk('A6 同じ番の選択肢のラベルはたがいに違う(押し間違えない)', all(len(set(o['en'] for o in r[3])) == len(r[3]) for r in rows))
chk('A7 答えの文(y)は変えていない(星つきの英文が全部ある)', all(o['y'] for r in rows for o in r[3]))
order = json.load(open(os.path.join(SRC, 'play_order.json'), encoding='utf-8'))
pos = {}
for i, (v, g) in enumerate(order['chain']): pos.setdefault(v, i)
for j, v in enumerate(order['isolated']): pos.setdefault(v, 10000 + j)
rows_o = sorted(rows, key=lambda r: (pos.get(r[0], 99999), r[1]))
seen, FIRST = set(), []
for r in rows_o:
    if r[2] not in seen: seen.add(r[2]); FIRST.append(r)
chk('A8 登場順に遊ぶと、カードが出るのは種類ごとの最初の1回だけ(種類の数と同じ)', len(FIRST) == len(C.KINDS), '%d か所' % len(FIRST))
for r in FIRST: print('     最初:', r[2], r[0] + ':' + str(r[1]), [o['en'] for o in r[3]])
if '--first' in sys.argv: json.dump([[r[2], r[0], r[1], [o['en'] for o in r[3]]] for r in FIRST], open('/tmp/first192.json', 'w'), ensure_ascii=False)

# ================= B. 組み上がったページ =================
tot_ck = 0; jp_lb = 0
for f in sorted(glob.glob(os.path.join(os.path.dirname(SRC), 'tour', '**', 'index.html'), recursive=True)):
    s = open(f, encoding='utf-8').read()
    n_cards = len(re.findall(r'"cards": 1', s)); n_ck = len(re.findall(r'"ck": "[a-z]+"', s))
    tot_ck += n_ck
    if n_cards != n_ck: chk('B 台本の cards と ck の数が合う ' + os.path.relpath(f, os.path.dirname(SRC)), False, '%d≠%d' % (n_cards, n_ck))
    if "el('span','lb',o.card)" in s: jp_lb += 1
chk('B1 組み上がった全ページで、カード1つ1つに ck がある(合計245)', tot_ck == 245, tot_ck)
chk('B2 カードの文字に日本語(o.card)を使うコードが無い', jp_lb == 0, jp_lb)
chk('B3 カードの文字は英語ラベル(o.en)', "el('span','lb',o.en||'')" in open(os.path.join(SRC, 'cards.js'), encoding='utf-8').read())

# ================= C. ヘッドレスで遊ぶ =================
from play import *
from playwright.sync_api import sync_playwright
HOOK = "requestAnimationFrame(frame);\n})();"
def hooked(route):
    r = route.fetch(); body = r.text(); assert HOOK in body
    hk = ("var __fn0=forkNote;forkNote=function(){window.__fkn=(window.__fkn||0)+1;return __fn0.apply(this,arguments)};"
          "window.__T={OUT:OUT,G:G,save:save,startVid:startVid,PBY:PBY,DLG:DLG,get PAYFX(){return typeof PAYFX!=='undefined'?PAYFX:null}};")
    route.fulfill(response=r, body=body.replace(HOOK, hk + HOOK, 1))
ERR = []
LEGS = [('HND', 'DOH'), ('DOH', 'NBO'), ('NBO', 'DOH'), ('DOH', 'HEL'), ('HEL', 'RVN'), ('RVN', 'MAD'), ('MAD', 'LIM'), ('LIM', 'CUZ'), ('CUZ', 'LIM'), ('LIM', 'MIA'), ('MIA', 'DFW'), ('DFW', 'HNL'), ('HNL', 'HND')]
def tseed():
    return {'v': 1, 'trip': 1, 'tk': 'ow', 'td': 6, 'day': 6, 'ph': 'day', 'bun': 1,
            'legs': [{'i': i, 'fr': a, 'to': b, 'd': None, 'f': 1 if i < 2 else 0, 'l': 1 if i < 2 else 0} for i, (a, b) in enumerate(LEGS)],
            'days': [], 'cur': {'led': [], 'pick': []}}
SAVE0 = json.dumps(json.dumps({'seen': {}, 'ticket': 'ow'}))
def newpage(ctx, base):
    q = ctx.new_page(); q.on('pageerror', lambda e: ERR.append(str(e)[:160]))
    q.route('**/tour/index.html*', hooked); q.goto(base + '/tour/index.html'); q.wait_for_timeout(1500)
    return q
def start(q, vid):
    q.evaluate("()=>{document.querySelectorAll('.trip-ov').forEach(function(o){o.remove()})}")
    q.evaluate("(v)=>{var T=__T,pl=null;for(var k in T.PBY){var p=T.PBY[k];if(p&&p.v&&p.v.indexOf(v)>=0){pl=p;break}}T.save.missed=[];T.save.wrec={};window.__fkn=0;if(!pl)pl=T.PBY.bag||T.PBY[Object.keys(T.PBY)[0]];T.startVid(pl,v,'ev')}", vid)
    q.wait_for_timeout(350)
def run(q, vid, pick=0, cap=700):
    """場面 vid を最後まで進める。最初に出た選択の画面の種類(cards=カード / arrows=▶の英文)と中身を記録して返す。
    割りこみの場面(別の場面)の選択や、すでに選んだあとの選択は、先頭を押して進める"""
    out = {'kind': None, 'labels': None, 'n_card': 0, 'n_dq': 0, 'done': False, 'fk': 0, 'tapped': False}
    for i in range(cap):
      try:
        q.wait_for_timeout(50)
        st = q.evaluate("()=>({v:__T.G.view,ph:__T.G.phase,me:!!(__T.G.scene&&__T.G.scene.vid===%s),jc:document.querySelectorAll('.jcard').length,dq:document.querySelectorAll('.dq').length,go:!!document.querySelector('.btn.go')&&document.querySelector('.btn.go').offsetParent!==null})" % json.dumps(vid))
        if (st['jc'] or st['dq']) and (out['tapped'] or not st['me']):
            q.wait_for_timeout(150); q.evaluate("()=>{var b=document.querySelector('.jcard')||document.querySelector('.dq');if(b)b.click()}"); continue
        if st['jc'] and not out['tapped']:
            out['kind'] = 'cards'; out['n_card'] = st['jc']
            out['labels'] = q.evaluate("()=>[].map.call(document.querySelectorAll('.jcard .lb'),function(x){return x.textContent})")
            q.wait_for_timeout(120); out['fk0'] = q.evaluate("()=>window.__fkn||0"); q.evaluate("(i)=>document.querySelectorAll('.jcard')[i].click()", min(pick, st['jc'] - 1)); out['tapped'] = True; continue
        if st['dq'] and not out['tapped']:
            out['kind'] = 'arrows'; out['n_dq'] = st['dq']
            out['labels'] = q.evaluate("()=>[].map.call(document.querySelectorAll('.dq'),function(x){return x.textContent})")
            q.wait_for_timeout(120); out['fk0'] = q.evaluate("()=>window.__fkn||0"); q.evaluate("(i)=>document.querySelectorAll('.dq')[i].click()", min(pick, st['dq'] - 1)); out['tapped'] = True; continue
        if st['go'] and st['v'] == 'scene' and st['ph'] in ('intro', 'ready', 'idle', None, ''):
            q.evaluate("()=>{var b=document.querySelector('.btn.go');if(b)b.click()}")
        if st['v'] == 'map' and i > 6: out['done'] = True; break
      except Exception as e:
        if out['tapped'] and ('navigation' in str(e) or '__T is not defined' in str(e)):
            out['done'] = True; out['nav'] = True; break
        raise
    out['fk'] = q.evaluate("()=>window.__fkn||0")
    return out
with sync_playwright() as pw:
    srv = serve(ROOT); base = 'http://127.0.0.1:%d' % srv.server_address[1]
    br = pw.chromium.launch(args=['--no-sandbox', '--autoplay-policy=no-user-gesture-required'])
    ctx = br.new_context(viewport={'width': 390, 'height': 780}); ctx.add_init_script(INIT); ctx.add_init_script('window.__CARDALL=0;window.__SCH_OFF=1')   # 既存テストの共通 INIT は __CARDALL=1。ここは種類ごとの出し分けを確かめるので切る
    # タスク210: 先生の場面のあとの「Change teacher?」(会話の直後に聞く)は、ここではカードの出し分けだけを見るので出さない(__SCH_OFF。問いそのものは test_school208.py・test_stay210.py)
    ctx.add_init_script("if(localStorage.getItem('kanpe-tour-save-v1')===null){localStorage.setItem('kanpe-tour-save-v1',%s);localStorage.setItem('kanpe-trip-v1',%s)}" % (SAVE0, json.dumps(json.dumps(tseed()))))
    q = newpage(ctx, base)
    # ---- C1 支払い(pay)の最初: nbo_sim1 → カード(英語)・反応時間を測る ----
    start(q, 'nbo_sim1'); o = run(q, 'nbo_sim1', 0)
    chk('C1 初めての種類(pay)の最初の場面 nbo_sim1 はカードが出る(3枚)', o['kind'] == 'cards' and o['n_card'] == 3, o['kind'])
    chk('C2 カードの文字は英語(Card / Cash / M-Pesa)で日本語なし', o['labels'] == ['Card', 'Cash', 'M-Pesa'] and not any(JP.search(x) for x in o['labels']), o['labels'])
    chk('C3 カードの場面は最後まで進む', o['done'])
    chk('C4 カードの場面では裏の反応時間(forkNote)が記録される', o['fk'] >= 1 and o['fk0'] == 0, '前%s 後%s' % (o['fk0'], o['fk']))
    ck = q.evaluate("()=>JSON.stringify(__T.save.ck||null)")
    chk('C5 選んだ種類が端末に記録される(save.ck.pay)', ck == '{"pay":1}', ck)
    # ---- C6 同じ種類の2回目: nbo_taxi1 → カードなし・▶の英文 ----
    start(q, 'nbo_taxi1'); o = run(q, 'nbo_taxi1', 0)
    chk('C6 同じ種類(pay)の2回目 nbo_taxi1 はカードが出ない', o['kind'] == 'arrows' and o['n_card'] == 0, o['kind'])
    chk('C7 代わりに▶の英文の選択(2つ・英文だけ)', o['n_dq'] == 2 and all(re.search(r'[A-Za-z]', x) and not JP.search(x) for x in o['labels']), o['labels'])
    chk('C8 カードの無い場面でも最後まで進む(詰まらない)', o['done'])
    chk('C9 カードの無い場面では反応時間(forkNote)を測らない', o['fk'] == 0, o['fk'])
    # ---- C10 3回目(支払いの演出つき・M-Pesa) ----
    start(q, 'nbo_java1'); o = run(q, 'nbo_java1', 2)
    chk('C10 3回目 nbo_java1 もカードなし(▶・3つ)で、M-Pesa(then)を選んでも最後まで進む', o['kind'] == 'arrows' and o['n_dq'] == 3 and o['done'], '%s %s' % (o['kind'], o['n_dq']))
    # ---- C11 別の種類(doc)は、まだ初めてなのでカードが出る ----
    start(q, 'nbo_immig1'); o = run(q, 'nbo_immig1', 1)
    chk('C11 別の種類(doc)の最初 nbo_immig1 はカードが出る(Phone / Paper)', o['kind'] == 'cards' and o['labels'] == ['Phone', 'Paper'], o['labels'])
    chk('C12 その場面も最後まで進む', o['done'])
    # ---- C13 再読み込みしても記録が残る ----
    q.close(); q = newpage(ctx, base)
    ck = q.evaluate("()=>JSON.stringify(__T.save.ck||null)")
    chk('C13 再読み込み後も種類の記録が残る(pay と doc)', ck == '{"pay":1,"doc":1}', ck)
    start(q, 'nbo_sim1'); o = run(q, 'nbo_sim1', 0)
    chk('C14 再読み込み後は nbo_sim1 もカードなし(▶)で、最後まで進む', o['kind'] == 'arrows' and o['done'], o['kind'])
    # ---- C15 記録が壊れていても落ちない(読み戻しで捨てる) ----
    q.evaluate("()=>{localStorage.setItem('kanpe-tour-save-v1',JSON.stringify({seen:{},ticket:'ow',ck:{pay:1,'<b>x':1,doc:2,'..':1}}))}"); q.reload(); q.wait_for_timeout(1500)
    ck = q.evaluate("()=>JSON.stringify(__T.save.ck||null)")
    chk('C15 save.ck の読み戻しは、英小文字の種類名で値が1のものだけ', ck == '{"pay":1}', ck)
    # ---- C16 登場順に、このページの全部のカードの場面を遊ぶ ----
    q.evaluate("()=>{localStorage.setItem('kanpe-tour-save-v1',JSON.stringify({seen:{},ticket:'ow'}))}"); q.goto(base + '/tour/index.html?ev=off'); q.wait_for_timeout(1800)
    inpage = q.evaluate("()=>Object.keys(__T.DLG).filter(function(k){return (__T.DLG[k].lines||[]).some(function(l){return l&&l.cards})})")
    mine = [r for r in rows_o if r[0] in inpage]
    ids = []
    for r in mine:
        if r[0] not in ids: ids.append(r[0])
    if QUICK: ids = ids[:6]
    if os.environ.get('ONLY'): ids = os.environ['ONLY'].split(',')
    shown, expect, seenk, fails = {}, {}, set(), []
    for vid in ids:
        for r in [r for r in mine if r[0] == vid]:
            expect.setdefault(vid, []).append(r[2] not in seenk); seenk.add(r[2])
        o = None
        for attempt in (0, 1):
            try:
                start(q, vid); o = run(q, vid, 0, cap=900)
                break
            except Exception as e:
                print('NAV/ERR', vid, attempt, str(e)[:100].replace('\n', ' '), flush=True)
                q.wait_for_timeout(2500); q.goto(base + '/tour/index.html?ev=off'); q.wait_for_timeout(1800)
        if o is None: o = {'kind': 'err', 'done': False}
        if o.get('nav'):
            q.wait_for_timeout(2500); q.goto(base + '/tour/index.html?ev=off'); q.wait_for_timeout(1800)
        shown[vid] = o['kind']
        if not o['done']: print('STUCK', vid, q.evaluate("()=>JSON.stringify({v:__T.G.view,ph:__T.G.phase,sc:__T.G.scene&&__T.G.scene.vid,ov:document.querySelectorAll('.trip-ov').length,btn:[].map.call(document.querySelectorAll('button'),function(b){return b.offsetParent?b.textContent.slice(0,12):null}).filter(Boolean).slice(0,8),url:location.pathname})"), flush=True)
        if not o['done']: fails.append(vid)
    want = dict((v, 'cards' if any(e) else 'arrows') for v, e in expect.items())
    diff = [(v, shown[v], want[v]) for v in ids if shown[v] != want[v]]
    chk('C16 登場順に遊ぶと、カードが出る場面は種類の最初の場面だけ(%d場面)' % len(ids), not diff, diff[:6])
    chk('C17 全部の場面が最後まで進む(詰まらない)', not fails, fails[:6])
    nc = sum(1 for v in ids if shown[v] == 'cards')
    print('     このページの場面 %d・カードが出た場面 %d・▶の場面 %d' % (len(ids), nc, len(ids) - nc))
    chk('C18 ページのエラーなし', not ERR, ERR[:3])
    br.close()
print('\nNG: %d' % len(bad)); print('\n'.join(bad)); sys.exit(1 if bad else 0)
