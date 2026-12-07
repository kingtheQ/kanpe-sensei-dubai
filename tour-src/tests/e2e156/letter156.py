# -*- coding: utf-8 -*-
"""タスク156 (e) 友達からの手紙のスモーク確認。使い方: python3 tour-src/tests/e2e156/letter156.py [--out DIR]
本番の中継(Worker)の POST /letter へは「最大1回」だけ通す(2回目以降・ほかの外部通信はすべて止めて記録)。
チェックモード(保存は chk1: の専用キー。通常のセーブは触らない)で:
 1 アテネで友達に会う(fr_ath_meet) → その友達の host 国ローマのページを開いたときの事前生成で POST /letter(1回)
 2 host の次の国チューリッヒのホテルのフロント(zur_ltfront)で手紙を受け取る(手紙の画面)
 3 スマホの「手紙入れ」から読み直す"""
import os, sys, json, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as H
from harness import *
from drive import STATE, step
OUT = sys.argv[sys.argv.index('--out') + 1] if '--out' in sys.argv else '/tmp/e156letter'
os.makedirs(OUT, exist_ok=True)
CNT = {'n': 0}
SENT = os.path.join(OUT, 'letter_request_sent.flag')   # 実リクエストは通算1回まで(この印があれば二度と通さない)
DRY = '--dry' in sys.argv or '--mock' in sys.argv
MOCK = '--mock' in sys.argv
MOCKTXT = ('Dear King,\n\nOpa! I still think about our little plates at the taverna. Athens is warm today, and the old stones shine in the sun. '
           'I hope your trip is going well and that you are eating well, too. Write to me when you can!\n\nYour friend')
def allow(u, m):
    if m == 'POST' and u.rstrip('/').endswith('/letter') and CNT['n'] == 0 and not DRY and not os.path.exists(SENT):
        CNT['n'] += 1; open(SENT, 'w').write(time.strftime('%Y-%m-%d %H:%M:%S')); return True
    return False
H.EXPOSE = H.EXPOSE + "window.__T=Object.assign(window.__T,{get frLetters(){try{return frLetters}catch(e){return null}},get LT(){return window.LT}});"
CHKPREF = "try{if(!sessionStorage.getItem('__pf')){sessionStorage.setItem('__pf','1');localStorage.setItem('chk1:kd_prefs_v1',JSON.stringify({bgm:70,beat:80,voice:100,rate:1,silent:1,big:0,pitch:1.6,mode:0}))}}catch(e){}"
R = {'steps': []}
def note(k, v): R['steps'].append([k, v]); print(k, '=>', json.dumps(v, ensure_ascii=False)[:400], flush=True)
def jump(q, base, page, vid):
    q.goto(base + '/' + page + '?check=1'); q.wait_for_timeout(1800); q.mouse.click(4, 450); q.wait_for_timeout(300)
    q.evaluate("()=>document.getElementById('chkBtn').click()"); q.wait_for_timeout(250)
    return q.evaluate("(v)=>{var b=[].filter.call(document.querySelectorAll('#chkPan button'),function(b){var t=b.textContent.trim();return t===v||(t.indexOf('['+v+']')>=0&&t.indexOf('→')<0)})[0];if(!b)return false;b.click();return true}", vid)
def play(q, vid, secs=200, until=None):
    t0 = time.time()
    while time.time() - t0 < secs:
        s = q.evaluate(STATE)
        if until and until(q, s): return True
        if s.get('view') == 'map' and s.get('vid') is None and time.time() - t0 > 5: return True
        step(q); q.wait_for_timeout(300)
    return False
LS = "(k)=>localStorage.getItem(k)"
with sync_playwright() as pw:
    srv = serve(); base = 'http://127.0.0.1:%d' % srv.server_address[1]
    br = launch(pw); ctx = new_context(br, extra_init=[CHKPREF])
    pr = Probe(base, lambda: 'letter', allow_external=allow, mock=(lambda u, m: json.dumps({'letter': MOCKTXT}) if MOCK and m == 'POST' and u.rstrip('/').endswith('/letter') else None)); pr.attach(ctx)
    q = ctx.new_page()
    note('1 fr_ath_meet を開いた', jump(q, base, 'tour/athens/', 'fr_ath_meet')); q.wait_for_timeout(600)
    note('1 会話を終えて地図へ', play(q, 'fr_ath_meet'))
    q.screenshot(path=os.path.join(OUT, '1_after_meet.png'))
    note('1 友達の記録', q.evaluate(LS, 'kanpe-friends-v1'))
    # 事前生成: host 国(ローマ)のページを開いたとき LT.tick。応答を最大25秒待つ
    q.goto(base + '/tour/rome/?check=1'); q.wait_for_timeout(2500)
    for _ in range(50):
        lt = json.loads(q.evaluate(LS, 'kanpe-letters-v1') or 'null') or {}
        if (lt.get('gen') or {}).get('ath') or (lt.get('try') or {}).get('ath'): break
        q.wait_for_timeout(500)
    note('1 /letter への外部通信', [e for e in pr.external if 'letter' in e[2]])
    note('1 手紙の保存', lt)
    # ローマのフロントで受け取る
    note('2 zur_ltfront を開いた', jump(q, base, 'tour/zurich/', 'zur_ltfront')); q.wait_for_timeout(600)
    got = {'v': False}
    def seen_overlay(qq, s):
        if qq.evaluate("()=>!!document.querySelector('.ltv .ltt')"):
            got['v'] = True; return True
        return False
    note('2 手紙の画面が出た', play(q, 'zur_ltfront', 150, seen_overlay) and got['v'])
    q.wait_for_timeout(800); q.screenshot(path=os.path.join(OUT, '2_letter_overlay.png'))
    note('2 画面の本文(先頭)', q.evaluate("()=>{var t=document.querySelector('.ltv .ltt');return t?t.textContent.slice(0,160):null}"))
    q.evaluate("()=>{var x=document.querySelector('.ltv .ltx');if(x)x.click()}"); q.wait_for_timeout(800)
    lt2 = json.loads(q.evaluate(LS, 'kanpe-letters-v1') or 'null') or {}
    note('2 受け取り後の保存(at・read)', [{k: r.get(k) for k in ('c', 'at', 'read', 'fb')} for r in lt2.get('list', [])])
    # 手紙入れで読み直す(チェックモードではスマホのボタンが出ないため、手紙入れの関数を直接開く)
    q.reload(); q.wait_for_timeout(2000)
    op = q.evaluate("()=>{var f=__T.frLetters;if(!f)return 'no frLetters';f();return 'opened'}"); q.wait_for_timeout(800)
    rows = q.evaluate("()=>[].map.call(document.querySelectorAll('.ltrow'),function(b){return b.textContent})")
    note('3 手紙入れ(読み直し)を開いた', [op, rows])
    q.evaluate("()=>{var b=document.querySelector('.ltrow');if(b)b.click()}"); q.wait_for_timeout(700)
    q.screenshot(path=os.path.join(OUT, '3_letterbox.png'))
    note('3 読み直しの本文(先頭)', q.evaluate("()=>{var b=[].filter.call(document.querySelectorAll('.frm.f'),function(x){return x.textContent.length>40})[0];return b?b.textContent.slice(0,160):null}"))
    R['external'] = pr.external; R['letter_requests'] = CNT['n']
    R['errors'] = [c[1] for c in pr.console] + [c[1] for c in pr.pageerr]; R['failed'] = pr.failed
    note('エラー', R['errors']); note('/letter 実リクエスト回数', CNT['n'])
    json.dump(R, open(os.path.join(OUT, 'letter.json'), 'w'), ensure_ascii=False, indent=1, default=str)
    br.close()
