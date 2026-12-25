# -*- coding: utf-8 -*-
"""2026-12-25 キング: 24時間ルールの説明のあと、黄色いチケットが下へ広がって、ちびルルと日本語の合いの手(文字だけ)が出る。
(1) 14都市: 都市名・いまの時刻・出発できる時刻が記録の値から出る／チケットの上の端と大きい時刻が動かない／タップで段だけ閉じる(幅390px)
(2) 出発できる時刻を過ぎていたら「もう次の国へ行けるよ」(ニューヨークの次は同じ国なので「町」)
(3) 時刻の言い方(夜中・朝・お昼・夕方・夜)  (4) 一度断られたあとに押すと、スタッフなしのチケットだけになり、合いの手はそこにも付く(2026-12-25。test_depclock1225_ui.py)
使い方: python3 tour-src/tests/test_aizu1225.py  (写真を残すときは AIZU_SHOTS=フォルダ)"""
import os, sys, re
HERE = os.path.dirname(os.path.abspath(__file__))
# 記録の作り方・断る場面の開き方は test_stayref196 と同じものを使う
exec(open(os.path.join(HERE, 'test_stayref196.py'), encoding='utf-8').read().split('srv = serve(ROOT)')[0])
import stayref_data
JA_NAME = {'NBO': 'ナイロビ', 'DOH': 'ドーハ', 'RVN': 'ロヴァニエミ', 'ATH': 'アテネ', 'FCO': 'ローマ', 'ZRH': 'チューリッヒ', 'FRA': 'フランクフルト', 'LON': 'ロンドン',
           'LIS': 'リスボン', 'JFK': 'ニューヨーク', 'HNL': 'ホノルル', 'SYD': 'シドニー', 'SIN': 'シンガポール', 'BKK': 'バンコク'}
T = r'(?:(?:夜中|朝|夕方|夜)の|お昼の?)\d{1,2}:\d\d'
SHOTS = os.environ.get('AIZU_SHOTS', '')
BOX = "s=>{var r=document.querySelector(s).getBoundingClientRect();return [Math.round(r.top),Math.round(r.height),Math.round(r.right)]}"
srv = serve(ROOT); base = 'http://127.0.0.1:%d' % srv.server_address[1]
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    ctx = br.new_context(viewport={'width': 390, 'height': 780}); ctx.add_init_script(INIT)
    for code, (landed, days) in CASES.items():
        tour = {'seen': {k: 1 for k in ['nbo_immig1', 'nbo_bag1', 'nbo_sim1', 'nbo_taxi1']}, 'ticket': 'star'} if code == 'NBO' else None
        q = page(ctx, base, URL[code], seed('star', days[0][0], days[0][0], 'day', landed), tour=tour)
        dep(q)
        before = (q.evaluate(BOX, '.sr-tk'), q.evaluate(BOX, '.sr-tk-dt'), q.evaluate("()=>!!document.querySelector('.sr-aizu')"))
        if SHOTS: q.screenshot(path=os.path.join(SHOTS, code + '-a.png'))
        q.wait_for_selector('.sr-aizu.on', timeout=15000); q.wait_for_timeout(700)
        if SHOTS: q.screenshot(path=os.path.join(SHOTS, code + '-b.png'))
        tk, dt = q.evaluate(BOX, '.sr-tk'), q.evaluate(BOX, '.sr-tk-dt')
        text = q.evaluate("()=>document.querySelector('.sr-aizu-t').textContent")
        to = '町' if code == 'JFK' else '国'
        want = '^%sは今、%s。(今日の|明日の)%sを過ぎたら、次の%sへ行けるよ$' % (JA_NAME[code], T, T, to)
        chk('%s 合いの手の文: %s' % (code, text), bool(re.match(want, text)), want)
        chk('%s 開く前は無い → 開くと下へ伸びる・上の端と大きい時刻は動かない・画面の中' % code,
            not before[2] and tk[0] == before[0][0] and tk[1] > before[0][1] and dt[0] == before[1][0] and tk[2] <= 390, (before, tk, dt))
        img = q.evaluate("()=>{var i=document.querySelector('.sr-aizu-f img');return [i.complete&&i.naturalWidth>0,document.querySelector('.sr-aizu-f').offsetWidth]}")
        chk('%s ちびルルの顔の絵が読めている(幅96px)' % code, img == [True, 96], img)
        q.click('.sr-aizu'); q.wait_for_timeout(600)
        st = q.evaluate("()=>[document.querySelector('.sr-aizu').offsetHeight,!!document.querySelector('.sr-ov')]")
        chk('%s タップで合いの手の段だけ閉じる' % code, st == [0, True] and q.evaluate(BOX, '.sr-tk')[0] == tk[0], st)
        if code in ('DOH', 'JFK'):
            past = q.evaluate("c=>TRIP.aizuText({code:c,until:Date.now()-60000})", code)
            chk('%s 時刻を過ぎたら「もう次の%sへ行けるよ」: %s' % (code, to, past), bool(re.match('^%sは今、%s。もう次の%sへ行けるよ$' % (JA_NAME[code], T, to), past)), past)
        if code == 'DOH':
            # ドーハ(UTC+3)の各時刻
            got = q.evaluate("()=>[[0,14],[3,59],[4,0],[10,59],[11,0],[12,42],[13,5],[15,59],[16,0],[18,59],[19,0],[23,59]].map(function(x){return TRIP.jaClock('DOH',Date.UTC(2026,11,25,x[0]-3,x[1]))})")
            exp = ['夜中の0:14', '夜中の3:59', '朝の4:00', '朝の10:59', 'お昼の11:00', 'お昼12:42', 'お昼の1:05', 'お昼の3:59', '夕方の4:00', '夕方の6:59', '夜の7:00', '夜の11:59']
            chk('時刻の言い方', got == exp, got)
            q.click('.sr-ov'); q.wait_for_timeout(200)
            for _ in range(3):
                if ov(q): tap(q)
            q.evaluate("()=>document.querySelectorAll('[class*=w242],.sr-ov').forEach(function(e){e.remove()})")
            q.evaluate("()=>{var w=document.getElementById('wait242');if(w)w.remove()}")
            dep(q); q.wait_for_timeout(1500)
            chk('2回目からはチケットと合いの手だけ(スタッフなし)', q.evaluate("()=>!!document.querySelector('.sr-aizu.on')&&!document.querySelector('.sr-staff')"))
        q.close()
    br.close()
chk('ページのエラーなし', not ERR, ERR[:3])
print('失敗 %d' % bad if bad else '全部OK'); sys.exit(1 if bad else 0)
