# -*- coding: utf-8 -*-
"""タスク189: エンディングの「旅の内訳ページ」。python3 tour-src/tests/test_money189.py
(1) 精算の1文のあいだに入口ボタン(Where did it go?)が出る  (2) 押さなければ、そのまま One month later. → アルバム(Page one.)へ進み、入口も内訳も残らない
(3) 押すと内訳ページが開く。読み上げは増えない(数字を含む読み上げが無い)  (4) 表示された数字が TRIP.settle() の値と一致(合計・券・いちばん使った日・日ごとの一覧・メトロで得した額・手数料・別切符・タクシー/メトロの回数)
(5) データの無い項目(手数料・別切符・選んだ記録・メトロで得した額・0円の日)は出ない  (6) 記録が1円もないときは入口を出さず従来どおり  (7) ›で閉じると 締めの1文のあと One month later. へ。JSエラーなし。ヘッドレス。"""
import os, sys, json, time
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'flow025'))
from play import *
LEGS = [('HND', 'DOH'), ('DOH', 'NBO'), ('NBO', 'DOH'), ('DOH', 'HEL'), ('HEL', 'RVN'), ('RVN', 'MAD'), ('MAD', 'LIM'), ('LIM', 'CUZ'), ('CUZ', 'LIM'), ('LIM', 'MIA'), ('MIA', 'DFW'), ('DFW', 'HNL'), ('HNL', 'HND')]
def seed(days):
    return {'v': 1, 'trip': 1, 'tk': 'ow', 'day': 17, 'td': 9, 'ph': 'wait', 'bun': 1,
            'legs': [{'i': i, 'fr': a, 'to': b, 'd': None, 'f': 1 if i < 2 else 0, 'l': 1 if i < 2 else 0} for i, (a, b) in enumerate(LEGS)],
            'days': days, 'cur': {'led': [], 'pick': []}}
PH = {'s': 'taxi', 'k': 'day', 'f': 0}
FULL = [{'d': 1, 'td': 1, 'ph': {'s': 'sage', 'k': 'day', 'f': 0}, 'led': [['ticket', 1074300, 'JPY']], 'pick': []},
        {'d': 2, 'td': 2, 'ph': PH, 'led': [['sim', 1000, 'KES'], ['fee', 6, 'USD'], ['sep', 95, 'USD']], 'pick': ['taxi', 'taxi', 'metro']},
        {'d': 3, 'td': 5, 'ph': {'s': 'nap', 'k': 'nap', 'f': 0}, 'led': [], 'pick': ['metro']},
        {'d': 4, 'td': 6, 'ph': PH, 'led': [['coffee', 4, 'USD'], ['tea', 2, 'QAR']], 'pick': []}]
NONE = [FULL[0], {'d': 2, 'td': 2, 'ph': PH, 'led': [['sim', 1000, 'KES']], 'pick': []}]     # 手数料・別切符・選んだ記録なし
EMPTY = [{'d': 1, 'td': 1, 'ph': {'s': 'sage', 'k': 'day', 'f': 0}, 'led': [], 'pick': []}]    # 記録が1円もない
bad = 0; ERR = []
def chk(name, ok, info=''):
    global bad
    print(('OK ' if ok else 'NG ') + name, info)
    if not ok: bad += 1
SPY = "window.__says=[];try{var _s=speechSynthesis.speak;speechSynthesis.speak=function(u){window.__says.push(String(u.text));setTimeout(function(){if(u.onend)u.onend({})},8)}}catch(e){}"
def page(ctx, base, days):
    q = ctx.new_page(); q.on('pageerror', lambda e: ERR.append(str(e)[:160]))
    q.add_init_script("if(!sessionStorage.getItem('s')){sessionStorage.setItem('s','1');localStorage.setItem('kanpe-trip-v1',%s)}" % json.dumps(json.dumps(seed(days))))
    q.add_init_script(SPY)
    q.goto(base + '/tour/ending/'); return q
def has(q, sel): return q.evaluate("(s)=>!!document.querySelector(s)", sel)
def wait(q, fn, sec=20):
    t0 = time.time()
    while time.time() - t0 < sec:
        if q.evaluate(fn): return True
        q.wait_for_timeout(150)
    return False
MSG = "()=>(document.getElementById('msgText')||document.querySelector('.msg')||{}).textContent||''"
def rows(q):
    return q.evaluate("""()=>{var o={days:{}};document.querySelectorAll('.emn [data-k]').forEach(function(r){var k=r.getAttribute('data-k'),v=r.getAttribute('data-v'),t=(r.querySelector('.emn-v,.emn-dv')||{}).textContent||'';
      if(k==='day')o.days[r.getAttribute('data-day')]={v:+v,t:t};else o[k]={v:+v,t:t,l:(r.querySelector('.emn-l')||{}).textContent||''}});return o}""")
if __name__ == '__main__':
    with sync_playwright() as pw:
        srv = serve(ROOT); base = 'http://127.0.0.1:%d' % srv.server_address[1]
        br = pw.chromium.launch(args=['--no-sandbox', '--autoplay-policy=no-user-gesture-required'])
        ctx = br.new_context(viewport={'width': 390, 'height': 780}); ctx.add_init_script(INIT)
        ctx.add_init_script("try{if(!localStorage.getItem('kanpe-set-v1'))localStorage.setItem('kanpe-set-v1',JSON.stringify({v:1,vmode:'pick'}))}catch(e){}")
        # (1)(2) 押さない: 入口が出て、そのまま先へ進む
        q = page(ctx, base, FULL)
        ok = wait(q, "()=>!!document.querySelector('.emn-go')", 10)
        chk('(1) 精算のあいだに入口ボタンが出る', ok and q.evaluate("()=>document.querySelector('.emn-go').textContent") == 'Where did it go?')
        chk('(1b) 入口はボタン1つ', q.evaluate("()=>document.querySelectorAll('.emn-go').length") == 1)
        t0 = time.time(); ok = wait(q, "()=>!!document.querySelector('.trip-ov')", 25)
        chk('(2) 押さなくても One month later. へ進む', ok, round(time.time() - t0, 1))
        chk('(2b) 進んだあと入口は残らない', not has(q, '.emn-go') and not has(q, '.emn'))
        q.click('.trip-ov')
        chk('(2c) アルバム(Page one.)まで進める', wait(q, "()=>/^Page one/.test((document.getElementById('msgText')||document.querySelector('.msg')||{}).textContent||'')", 25))
        q.close()
        # (3)(4)(5) 押す: ページが開く。数字は settle() と一致
        q = page(ctx, base, FULL)
        wait(q, "()=>!!document.querySelector('.emn-go')", 10)
        R = q.evaluate("()=>{var r=TRIP.settle();return {total:r.total,ticket:r.ticket,bestSum:r.bestSum,bestD:r.best&&r.best.d,fee:r.fee,sep:r.sep,picks:r.picks,save:r.save&&r.save.yen,per:r.perDay}}")
        n_say0 = q.evaluate("()=>window.__says.length")
        q.click('.emn-go'); ok = wait(q, "()=>!!document.querySelector('.emn')", 5)
        chk('(3) 押すと内訳ページが開く', ok)
        q.wait_for_timeout(1500)
        says = q.evaluate("()=>window.__says.slice(%d)" % n_say0)
        chk('(3b) 内訳の読み上げは無い(数字を含む読み上げが増えない)', not any(any(ch.isdigit() for ch in s) for s in says if not s.startswith('We spent')), says)
        chk('(3c) 押している間は自動で先へ進まない(8秒待つ)', (q.wait_for_timeout(8000) or True) and has(q, '.emn') and not has(q, '.trip-ov'))
        D = rows(q); print('rows', D)
        chk('(4) 合計', D['total']['v'] == R['total'] == 1074300 + 1200 + 900 + 14250 + 682 and D['total']['t'] == '1,091,332 yen', D['total'])
        chk('(4) 券', D['ticket']['v'] == R['ticket'] == 1074300 and D['ticket']['t'] == '1,074,300 yen', D['ticket'])
        chk('(4) いちばん使った日と金額', D['best']['v'] == R['bestSum'] and ('DAY %d' % R['bestD']) in D['best']['l'] and D['best']['t'] == '{:,} yen'.format(R['bestSum']), (D['best'], R['bestD']))
        pd = {str(x['d']): x['sum'] for x in R['per'] if x['sum'] > 0}
        chk('(4) 日ごとの一覧が settle の perDay と一致(0円の日は出ない)', {k: v['v'] for k, v in D['days'].items()} == pd and all(v['t'] == '{:,} yen'.format(v['v']) for v in D['days'].values()), (D['days'], pd))
        chk('(4) 券+日ごとの合計 = 合計', R['ticket'] + sum(pd.values()) == R['total'], (R['ticket'], sum(pd.values()), R['total']))
        chk('(4) メトロで得した額', D['save']['v'] == R['save'] == 2009 and D['save']['t'] == '2,009 yen', D.get('save'))
        chk('(4) 項目の名前は Metro saved (Doha)', D['save']['l'] == 'Metro saved (Doha)', D['save']['l'])
        PXN = q.evaluate("()=>{var d=document.getElementById('scene').getContext('2d').getImageData(30,34+198,1,1).data;return [d[0],d[1],d[2]]}")
        PXP = q.evaluate("()=>{var d=document.getElementById('scene').getContext('2d').getImageData(160,34+80,1,1).data;return [d[0],d[1],d[2]]}")
        chk('(9) 内訳のあいだ、写真の下の手書きメモは出さない(写真は残る)', PXN != [255, 243, 176] and PXP != [90, 58, 34], (PXN, PXP))
        chk('(4) 手数料・別切符', D['fee']['v'] == R['fee'] == 900 and D['sep']['v'] == R['sep'] == 14250 and D['fee']['t'] == '900 yen' and D['sep']['t'] == '14,250 yen', (D['fee'], D['sep']))
        chk('(4) タクシーとメトロの回数', D['taxi']['v'] == R['picks']['taxi'] == 2 and D['metro']['v'] == R['picks']['metro'] == 2 and D['taxi']['t'] == '2 times', (D['taxi'], D['metro']))
        # settleExtra の文の数字と同じか
        ex = q.evaluate("()=>TRIP.settleExtra(TRIP.settle())")
        chk('(4b) settleExtra の文と数字が同じ(手数料+別切符=15,150 / 2回・2回)', ex == ['Fees and separate tickets cost us 15,150 yen.', 'Taxi 2 times, metro 2 times.'] and D['fee']['v'] + D['sep']['v'] == 15150, ex)
        chk('(4c) 赤・緑の色を使っていない', q.evaluate("()=>{var bad=0;document.querySelectorAll('.emn, .emn *').forEach(function(e){var cs=getComputedStyle(e);[cs.color,cs.backgroundColor].forEach(function(c){var m=c.match(/\\d+/g);if(!m||m.length<3)return;var r=+m[0],g=+m[1],b=+m[2],a=m[3]==null?1:+c.split(',')[3];if(c.indexOf('rgba')===0&&parseFloat(c.split(',')[3])===0)return;if((r>150&&g<90&&b<90)||(g>140&&r<90&&b<110))bad++})});return bad}") == 0)
        q.screenshot(path='/tmp/t189_page_390.png')
        # (7) › で閉じる
        q.click('.emn ~ .row button') if has(q, '.emn ~ .row button') else q.click('.row.cuerow button')
        q.wait_for_timeout(300)
        chk('(7) ›で閉じると 内訳が消え、One month later. へ', wait(q, "()=>!!document.querySelector('.trip-ov')", 15) and not has(q, '.emn'))
        chk('(9b) 閉じたあとはメモが戻る(アルバム側は185のまま)', wait(q, "()=>{var d=document.getElementById('scene').getContext('2d').getImageData(30,34+198,1,1).data;return d[0]===255&&d[1]===243&&d[2]===176}", 3))
        q.close()
        # (5) データの無い項目は出ない
        q = page(ctx, base, NONE); wait(q, "()=>!!document.querySelector('.emn-go')", 10); q.click('.emn-go'); wait(q, "()=>!!document.querySelector('.emn')", 5)
        D = rows(q); print('rows(none)', D)
        chk('(5) 手数料・別切符・メトロで得した額・タクシー/メトロの回数の行が出ない', all(k not in D for k in ['fee', 'sep', 'save', 'taxi', 'metro']) and not has(q, '.emn-items'), list(D.keys()))
        chk('(5b) 合計・券・一番使った日・日の一覧は出る', D['total']['v'] == 1074300 + 1200 and 'ticket' in D and 'best' in D and list(D['days'].keys()) == ['2'], D)
        q.screenshot(path='/tmp/t189_page_none.png'); q.close()
        # (6) 1円も記録がない
        q = page(ctx, base, EMPTY)
        q.wait_for_timeout(1500)
        chk('(6) 記録が1円もないときは入口を出さず、そのまま先へ進む', not has(q, '.emn-go') and wait(q, "()=>!!document.querySelector('.trip-ov')", 15))
        q.close()
        # 小さい画面
        c2 = br.new_context(viewport={'width': 360, 'height': 640}); c2.add_init_script(INIT)
        q = page(c2, base, FULL); wait(q, "()=>!!document.querySelector('.emn-go')", 10); q.screenshot(path='/tmp/t189_entry_360.png'); q.click('.emn-go'); wait(q, "()=>!!document.querySelector('.emn')", 5); q.wait_for_timeout(800)
        q.screenshot(path='/tmp/t189_page_360.png')
        ov = q.evaluate("()=>{var e=document.querySelector('.emn'),r=e.getBoundingClientRect();return {sh:e.scrollHeight,ch:e.clientHeight,top:r.top,bot:r.bottom,vh:innerHeight,ov:document.documentElement.scrollWidth>innerWidth}}"); print('360x640', ov)
        chk('(8) 小さい画面でも内訳が画面内(横にはみ出さない)', ov['bot'] <= ov['vh'] + 1 and not ov['ov'], ov)
        q.close(); c2.close()
        chk('JSエラーなし', not ERR, ERR); br.close()
    print('NG件数', bad); sys.exit(1 if bad else 0)
