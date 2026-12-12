# -*- coding: utf-8 -*-
"""タスク193(サファリの餌やりを3択の出来事にする)の恒常テスト。使い方: python3 -I tour-src/tests/test_feed193.py
決定(186 判断待ち4 へのキング決定 2026-12-12): 規則が先に立つ「スタッフが断る → ルルが餌やりたがる → キングが▶で3つから選ぶ」。
  A. 台本: 旧カード(Did you feed them?)がどの生成ページにも残っていない／ラウンジ(nbo_lounge2)は餌やりに触れない／新しい出来事の形(4番・▶3つ・話す人の切り替え)
  B. 最初に規則を言う(We cannot feed the animals)・餌やりを「普通にできること」にしない(選ぶ前に餌やり可の台詞がない)
  C. 3つの枝がそれぞれ最後まで進み(詰まらない)、枝ごとの台詞が出る(諦める=穏やか／餌やりしたい=秘密裏に今回だけ／勝手にやる=怒られる＋ルルの反応)
  D. 枝の前後で進行データに差が出ない(3つの枝を遊んだあとの保存データがすべて同じ)。追加の保存キーなし
  E. 置き場: サファリのあとに1回だけ出る固定の出会い(sign=0)・遊ぶと元の流れにもどる
  F. 選んだ枝は、その場面の中だけで完結する(終わったあと、ほかの場面の台詞が変わらない=持ち越しの印が保存データにない)
マイク・実機の見え方・声は確認できない(音声認識は、カンペの文をそのまま返す偽物)。"""
import os, sys, json, re
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'flow025'))
from play import *

bad = []; ERR = []
def chk(name, ok, val=''):
    print(('OK  ' if ok else 'NG  ') + name, val if val != '' else '')
    if not ok: bad.append(name)
def rd(p): return open(os.path.join(ROOT, p), encoding='utf-8').read()

PAGES = ['tour/index.html', 'tour/doha/index.html', 'world/index.html', 'dubai/index.html', 'guam/index.html']
H = {p: rd(p) for p in PAGES if os.path.isfile(os.path.join(ROOT, p))}
ALL = '\n'.join(H.values())

# ---------------- A/B. 台本(ページの文字列と、ビルド元) ----------------
chk('A1 旧カード「Did you feed them?」がどの生成ページにも出ない', 'Did you feed them' not in ALL and 'Did you feed them' not in rd('tour-src/data.py'))
chk('A2 旧カードの選択肢(あげた/見ただけ・Yes! They were very gentle の 🥕)が残っていない', "card:\"あげた\"" not in ALL and '🥕' not in rd('tour-src/data.py').split("d('nbo_lounge2'")[1].split("d('nbo_duty1'")[0])
ev = rd('tour-src/event_data.py')
body = ev.split("ev(D, 'nbo_ev_feed'")[1].split('# ---- 顔なじみ')[0]
chk('A3 ラウンジ(nbo_lounge2)は餌やりに触れない', not re.search(r'\bfeed\b|えさ|餌', rd('tour-src/data.py').split("d('nbo_lounge2'")[1].split("d('nbo_duty1'")[0]))
chk('A4 出来事 nbo_ev_feed が生成ページ(ナイロビ本編)にある', 'nbo_ev_feed' in H['tour/index.html'])
i_rule = body.index('We cannot feed the animals')
i_opts = body.index('OT(')
chk('B1 規則が先に出る(「We cannot feed the animals here.」が、選ぶ番(OT)より前)', i_rule < i_opts, (i_rule, i_opts))
pre = body[:i_opts]
chk('B2 選ぶ前の台詞に「餌やりできる」意味の文(You can feed / Please feed / feed them)がない', not re.search(r'You can feed|Please feed|feed them|feed her', pre), '')
chk('B3 罰・報酬の仕組みを作らない(ev に save/gold/pay/score/point の操作なし)', not re.search(r"save\.|gold|pay\s*=|score|point", body.split('inter=')[0]), '')

with sync_playwright() as pw:
    srv = serve(ROOT); base = 'http://127.0.0.1:%d' % srv.server_address[1]
    br = pw.chromium.launch(args=['--no-sandbox', '--autoplay-policy=no-user-gesture-required'])
    ctx = br.new_context(viewport={'width': 430, 'height': 900}); ctx.add_init_script(INIT)
    HOOK = "requestAnimationFrame(frame);\n})();"
    def hooked(route):
        r = route.fetch(); b = r.text(); assert HOOK in b
        hk = ("window.__T={G:G,save:save,PBY:PBY,DLG:DLG,OUT:OUT,startVid:startVid,EVSLOTS:EVSLOTS,TOUR_IDS:TOUR_IDS,storeSave:storeSave};")
        route.fulfill(response=r, body=b.replace(HOOK, hk + HOOK, 1))
    LEGS = [('HND', 'DOH'), ('DOH', 'NBO'), ('NBO', 'DOH'), ('DOH', 'HEL'), ('HEL', 'RVN'), ('RVN', 'MAD'), ('MAD', 'LIM'), ('LIM', 'CUZ'), ('CUZ', 'LIM'), ('LIM', 'MIA'), ('MIA', 'DFW'), ('DFW', 'HNL'), ('HNL', 'HND')]
    tr0 = {'v': 1, 'trip': 1, 'tk': 'ow', 'day': 3, 'td': 3, 'ph': 'day', 'bun': 1,
           'legs': [{'i': i, 'fr': a, 'to': b, 'd': None, 'f': 1 if i < 2 else 0, 'l': 1 if i < 2 else 0} for i, (a, b) in enumerate(LEGS)], 'days': [], 'cur': {'led': [], 'pick': []}}
    SV0 = {'seen': {}, 'ticket': 'ow'}
    OBS = ("()=>{if(window.__obs)return;window.__obs=1;var t=setInterval(function(){var m=document.getElementById('msgText');if(m){clearInterval(t);"
           "new MutationObserver(function(){window.__txt.push(m.textContent)}).observe(m,{childList:true,characterData:true,subtree:true})}},50)}")
    SNAP = ("()=>{var G=__T.G,S=G.scene,m=document.getElementById('msgText');return {ti:G.ti,ph:G.phase,dq:document.querySelectorAll('.dqbox .dq').length,"
            "msg:m?m.textContent:'',sp:(S&&S.ctx&&S.ctx.sp)||'',who:(S&&S.ctx&&S.ctx.who)||'',n:S&&S.turns?S.turns.length:0}}")
    def newpage():   # 枝ごとに新しい文脈(保存領域も空)から始める。同じ文脈を使い回すと、遊んだ回数の記録(carl.sc)が積み上がって枝の比較にならない
        c2 = br.new_context(viewport={'width': 430, 'height': 900}); c2.add_init_script(INIT)
        q = c2.new_page(); q.on('pageerror', lambda e: ERR.append(str(e)[:160]))
        q.add_init_script("if(!localStorage.getItem('__seeded')){localStorage.setItem('__seeded','1');localStorage.setItem('kanpe-trip-v1',%s);localStorage.setItem('kanpe-tour-save-v1',%s)}" % (json.dumps(json.dumps(tr0)), json.dumps(json.dumps(SV0))))
        q.route(re.compile(r'/tour/index\.html(\?.*)?$'), hooked)
        q.goto(base + '/tour/index.html'); q.wait_for_timeout(1800)
        q.evaluate("()=>{document.querySelectorAll('.trip-ov').forEach(function(o){o.remove()})}")
        return q
    def run_branch(pick):
        """出来事を最初から最後まで遊ぶ。pick=▶の何番目を選ぶか。戻り値: 番ごとの状態・全メッセージ・選択画面の文・終了時の保存データ"""
        q = newpage()
        q.evaluate("()=>{__T.save.seen={};__T.save.ev={fired:{},streak:0,last:''};window.__txt=[];__T.startVid(__T.PBY.safari,'nbo_ev_feed','ev')}")
        q.evaluate(OBS)
        trace = {}; opts = []; picked = False; done = False
        for i in range(700):
            q.wait_for_timeout(100)
            s = q.evaluate(SNAP)
            if q.evaluate("()=>{var b=document.querySelector('.btn.go');if(b&&b.offsetParent){b.click();return 1}return 0}"): continue
            if s['dq'] and not picked:
                opts = q.evaluate("()=>[].map.call(document.querySelectorAll('.dqbox .dq'),function(b){return b.textContent})")
                trace['opts_state'] = s
                q.evaluate("(i)=>{document.querySelectorAll('.dqbox .dq')[i].click()}", pick); picked = True; q.wait_for_timeout(300)
            if s['ph'] == 'cue' and s['ti'] not in trace: trace[s['ti']] = s
            if q.evaluate("()=>__T.save.seen.nbo_ev_feed>0"): q.wait_for_timeout(500); done = True; break
        msgs = q.evaluate("()=>window.__txt")
        sv = q.evaluate("()=>JSON.parse(JSON.stringify(__T.save))")
        view = q.evaluate("()=>[__T.G.view,__T.G.phase]")
        q.context.close()
        return dict(trace=trace, msgs=msgs, opts=opts, save=sv, done=done, view=view)
    names = ['giveup', 'ask', 'sneak']
    R = [run_branch(i) for i in range(3)]
    def has(r, line): return any(m.strip() == line or (len(m.strip()) >= 12 and line.startswith(m.strip())) for m in r['msgs'])
    # ---------------- C. 3つの枝 ----------------
    chk('C1 ▶の選択肢は3つ(英文だけ・日本語なし)', all(len(r['opts']) == 3 for r in R) and not any(re.search(r"[぀-ヿ㐀-鿿]", o) for o in R[0]['opts']), R[0]['opts'])
    chk('C2 選択肢の先頭に▶が付く(世界マップの搭乗ゲートと同じ形)', all(o.startswith('▶') for o in R[0]['opts']), R[0]['opts'])
    for r, n in zip(R, names):
        chk('C3 枝[%s]: 最後まで進み(save.seen=1)・元の流れ(地図)にもどる' % n, r['done'] and r['save']['seen'].get('nbo_ev_feed') == 1, r['view'])
        chk('C4 枝[%s]: 4つの番すべてに到達(詰まらない)' % n, all(k in r['trace'] for k in (0, 1, 2, 3)), sorted(k for k in r['trace'] if isinstance(k, int)))
    # 話す人: レンジャー → ルル → レンジャー → ルル
    tr = R[0]['trace']
    chk('C5 話す人がレンジャー→ルル→レンジャー→ルルの順に切りかわる', [tr[k]['sp'] for k in (0, 1, 2, 3)] == ['safari_guide', 'lulu', 'safari_guide', 'lulu'], [tr[k]['sp'] for k in (0, 1, 2, 3) if k in tr])
    chk('C6 規則の台詞が最初に出る', has(R[0], 'Look, the giraffes are coming close! But please remember one rule. We cannot feed the animals here.'), '')
    chk('C7 ルルが葉っぱを持って「どうしよう」と聞く(選ぶ前)', has(R[0], 'King, look at her big eyes! I have a green leaf here. What should we do?'), '')
    SEC = 'Hmm... A rule is a rule. But today is special. Shh! Just this once. It is our secret. One small leaf only.'
    SCOLD = 'Hey, stop! Please do not feed the animals. It is the rule. You are not in big trouble. But please remember.'
    chk('C8 枝[諦める]: 穏やかに終わる(秘密も叱りも出ない)', has(R[0], 'Thank you for understanding. The animals stay wild and healthy. Now, let\'s enjoy the view.') and not has(R[0], SEC) and not has(R[0], SCOLD), '')
    chk('C9 枝[餌やりしたい]: レンジャーが「秘密裏に今回だけ」を出し、小さな餌やりが起き、特別な思い出で終わる', has(R[1], SEC) and has(R[1], 'She took the leaf! Her tongue is so long and so soft! It is our special secret, King.') and not has(R[1], SCOLD), '')
    chk('C10 枝[勝手にやる]: レンジャーに叱られ(怖くしない)、ルルの反応が入る', has(R[2], SCOLD) and has(R[2], 'Oh no... I am sorry, Mr. Ranger. But her tongue was so long!') and not has(R[2], SEC), '')
    chk('C11 3つの枝の台詞は互いにちがう(別々の台詞が出ている)', len(set(json.dumps(r['msgs']) for r in R)) == 3, '')
    # ---------------- D/F. 進行データの差 ----------------
    def norm(sv):
        s = json.loads(json.dumps(sv))
        return s
    S0, S1, S2 = [norm(r['save']) for r in R]
    chk('D1 3つの枝を遊んだあとの保存データ(seen・ev・gold・ticket など全部)がまったく同じ', S0 == S1 == S2, [k for k in S0 if S0.get(k) != S1.get(k) or S0.get(k) != S2.get(k)])
    chk('D2 保存キーの追加なし(枝の印・お金・点数のキーがない)', set(S0.keys()) == set(S1.keys()) == set(S2.keys()) and not [k for k in S0 if re.search(r'feed|pick|branch|penalt|gold2|money', k, re.I)], sorted(S0.keys()))
    chk('D3 お金(gold)・進行(seen)が枝で変わらない', len(set(json.dumps([s.get('gold'), s.get('seen'), s.get('ev')], sort_keys=True) for s in (S0, S1, S2))) == 1, '')
    chk('F1 持ち越しの印がない(保存データに枝の名前 giveup/ask/sneak が入っていない)', not any(re.search(r'"(giveup|ask|sneak)"', json.dumps(s)) for s in (S0, S1, S2)), '')
    # ---------------- E. 置き場 ----------------
    q = newpage()
    slots = q.evaluate("()=>__T.EVSLOTS.filter(function(s){return s.vid==='nbo_ev_feed'})")
    chk('E1 置き場: サファリのあと(after/safari)・決まった出会い(sign=0)・1つだけ', [(s['at'], s['key'], s['sign']) for s in slots] == [('after', 'safari', 0)], slots)
    q.evaluate("()=>{__T.save.seen={};__T.save.ev={fired:{},streak:0,last:''};__T.startVid(__T.PBY.safari,'nbo_safari',null)}")
    vids = []
    for i in range(700):
        q.wait_for_timeout(100)
        v = q.evaluate("()=>__T.G.scene&&__T.G.scene.vid")
        if v and (not vids or vids[-1] != v): vids.append(v)
        q.evaluate("()=>{var b=document.querySelector('.btn.go');if(b&&b.offsetParent)b.click()}")
        c = q.evaluate("()=>document.querySelectorAll('.jcard').length")
        if c: q.evaluate("()=>document.querySelectorAll('.jcard')[0].click()"); q.wait_for_timeout(300)
        if q.evaluate("()=>document.querySelectorAll('.dqbox .dq').length"): q.evaluate("()=>document.querySelectorAll('.dqbox .dq')[0].click()"); q.wait_for_timeout(300)
        if q.evaluate("()=>__T.save.seen.nbo_ev_feed>0"): q.wait_for_timeout(600); break
    q.wait_for_timeout(1200)
    chk('E2 サファリを終えると、餌やりの出来事が自動で始まる(nbo_safari→nbo_ev_feed)・終わると元の流れ(地図)にもどる', vids[:2] == ['nbo_safari', 'nbo_ev_feed'] and q.evaluate("()=>[__T.G.view,__T.G.phase]") == ['map', 'idle'], vids)
    chk('E3 1回きり: 出たことが記録される(save.ev.fired.feed)', q.evaluate("()=>__T.save.ev.fired.feed") == 1, '')
    q.context.close()
    chk('H JSエラーなし', not ERR, ERR[:3])
    br.close()
print('\nNG:', bad if bad else 'なし')
sys.exit(1 if bad else 0)
