# -*- coding: utf-8 -*-
"""休養日の廃止(キング決定 2026-12-24)。python3 tour-src/tests/test_rest032.py   ヘッドレス。
もとはタスク032 項目2(020-7)「休養日は入口を出さない・知らせだけ」のテスト。休養日そのものをなくしたので、同じ記録(ナイロビ・旧5日目=休養日)を開いて、
ふつうの1日になること(知らせだけで終わらない・場所が開いている・夜の1枚で強制終了しない)を確かめる形に書き直した。合宿の入口が無いこと(167)は残す。"""
import os, sys, json
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'flow025'))
from play import *
LEGS = [('HND', 'DOH'), ('DOH', 'NBO'), ('NBO', 'DOH'), ('DOH', 'HEL'), ('HEL', 'RVN'), ('RVN', 'MAD'), ('MAD', 'LIM'), ('LIM', 'CUZ'), ('CUZ', 'LIM'), ('LIM', 'MIA'), ('MIA', 'DFW'), ('DFW', 'HNL'), ('HNL', 'HND')]
ARR = {'nbo_immig1': 1, 'nbo_bag1': 1, 'nbo_sim1': 1, 'nbo_taxi1': 1}
def seed(tk, td, day, ph):
    return {'v': 1, 'trip': 1, 'tk': tk, 'day': day, 'td': td, 'ph': ph, 'bun': 1,
            'legs': [{'i': i, 'fr': a, 'to': b, 'd': None, 'f': 1 if i < 2 else 0, 'l': 1 if i < 2 else 0} for i, (a, b) in enumerate(LEGS)],
            'days': [], 'cur': {'led': [], 'pick': []}}
OV = "()=>{var o=document.querySelector('.trip-ov');return o?o.innerText.replace(/\\s+/g,' ').slice(0,160):null}"
LK = "()=>({booth:!document.getElementById('boothBtn'),lk:['market','safari'].map(function(i){return TRIP.lockedPlace(i)}),ph:TRIP.state().ph,td:TRIP.state().td,day:TRIP.state().day,code:(TRIP.state().c||{}).code})"
def page(ctx, base, sd):
    q = ctx.new_page(); q.on('pageerror', lambda e: ERR.append(str(e)[:160]))
    q.add_init_script("localStorage.setItem('kanpe-trip-v1',%s);localStorage.setItem('kanpe-tour-save-v1',%s)" % (json.dumps(json.dumps(sd)), json.dumps(json.dumps({'seen': ARR, 'ticket': 'ow'}))))
    q.goto(base + '/tour/'); q.wait_for_timeout(1500); return q
ERR = []; bad = 0
def chk(name, ok, info=''):
    global bad
    print(('OK ' if ok else 'NG ') + name, info)
    if not ok: bad += 1
if __name__ == '__main__':
    with sync_playwright() as pw:
        srv = serve(ROOT); base = 'http://127.0.0.1:%d' % srv.server_address[1]
        br = pw.chromium.launch(args=['--no-sandbox', '--autoplay-policy=no-user-gesture-required'])
        ctx = br.new_context(viewport={'width': 390, 'height': 780}); ctx.add_init_script(INIT)
        # A. 旧5日目(休養日)の朝の記録: ふつうの朝の1枚 → 地図(街が開いている)
        q = page(ctx, base, seed('ow', 5, 4, 'morning'))
        o = q.evaluate(OV); chk('朝の1枚は DAY 5(DAY は下がらない)・休養日の知らせ(NOTICE)ではない', bool(o) and 'DAY 5' in o and 'NOTICE' not in o and 'slow morning' not in o, o)
        q.evaluate("()=>document.querySelector('.trip-ov').click()"); q.wait_for_timeout(900)
        o = q.evaluate(OV); chk('朝のあと 夜の1枚は来ない', o is None, o)
        s = q.evaluate(LK); chk('ふつうの1日: 市場とサファリに入れる・日は続く', s['lk'] == [False, False] and s['ph'] == 'day' and s['code'] == 'NBO', s)
        chk('合宿ボタンは無いまま(タスク167)', s['booth'] is True)
        chk('地図に 🌙／☀ だけの丸いボタンが無い', q.evaluate("()=>!document.getElementById('omday')&&!/[🌙☀]/u.test([].map.call(document.querySelectorAll('button'),function(b){return b.offsetParent?b.textContent:''}).join(''))") is True); q.close()
        # B. 旧5日目の途中(朝の1枚のあと閉じて開き直し)
        q = page(ctx, base, seed('ow', 5, 5, 'day'))
        o = q.evaluate(OV); s = q.evaluate(LK); chk('開き直し: すぐ地図・市場とサファリに入れる・DAY 5 のまま', o is None and s['lk'] == [False, False] and s['day'] == 5, [o, s]); q.close()
        # C. 表に休養日の行が無い・公開の口(restToday)も無い
        q = page(ctx, base, seed('ow', 5, 5, 'day'))
        r = q.evaluate("()=>['ow','star'].map(function(k){return TRIP.ROWS[k].filter(function(r){return r[2]==='rest'}).length}).concat([typeof TRIP.restToday])")
        chk('両方の券の表に休養日が無い・restToday は無い', r == [0, 0, 'undefined'], r); q.close()
        chk('JSエラーなし', not ERR, ERR)
        br.close()
    print('NG件数', bad); sys.exit(1 if bad else 0)
