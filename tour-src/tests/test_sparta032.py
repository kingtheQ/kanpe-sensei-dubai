# -*- coding: utf-8 -*-
"""タスク032 項目4(020-8): スパルタ時間の置き場所(2026-12-24 から: 着いた次の日の★。休養日は廃止・滞在の決まりが両方の券に効くので、この日も朝の1枚だけでは終わらない)。python3 tour-src/tests/test_sparta032.py
枠だけ: (1) 表の置き方(着いた日のあと・出発の前の★) (2) 入口(174: 通常モードでは朝の1枚のあと フォニックス画面は開かない)
(3) 朝の1枚を閉じると街が開いた1日(夜の1枚は都市の真夜中を過ぎてから)。滞在のない記録では従来どおり その日が終わる (3b) チェックモードではフォニックス画面に今までどおり届く
(4) ふつうの日・休養日・ほかの合宿の入り方は 変わらない (5) 記録(kanpe-trip-v1)の互換。中身は いまある強化合宿のまま。ヘッドレス。"""
import os, sys, json, time
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'flow025'))
from play import *
LEGS = [('HND', 'DOH'), ('DOH', 'NBO'), ('NBO', 'DOH'), ('DOH', 'HEL'), ('HEL', 'RVN'), ('RVN', 'MAD'), ('MAD', 'LIM'), ('LIM', 'CUZ'), ('CUZ', 'LIM'), ('LIM', 'MIA'), ('MIA', 'DFW'), ('DFW', 'HNL'), ('HNL', 'HND')]
def seed(landed, ph, td, day):
    return {'v': 1, 'trip': 1, 'tk': 'ow', 'day': day, 'td': td, 'ph': ph, 'bun': 1,
            'legs': [{'i': i, 'fr': a, 'to': b, 'd': None, 'f': 1 if i < landed else 0, 'l': 1 if i < landed else 0} for i, (a, b) in enumerate(LEGS)],
            'days': [], 'cur': {'led': [], 'pick': []}}
bad = 0; ERR = []
def chk(name, ok, info=''):
    global bad
    print(('OK ' if ok else 'NG ') + name, info)
    if not ok: bad += 1
OV = "()=>{var o=document.querySelector('.trip-ov');return o?o.innerText.replace(/\\s+/g,' ').slice(0,160):null}"
VIEWS = "()=>[].filter.call(document.querySelectorAll('[id$=View]'),function(x){return !x.hidden}).map(function(x){return x.id})"
def page(ctx, base, sd, url='/tour/'):
    q = ctx.new_page(); q.on('pageerror', lambda e: ERR.append(str(e)[:160]))
    q.add_init_script("localStorage.setItem('kanpe-trip-v1',%s);localStorage.setItem('kanpe-tour-save-v1','{\"seen\":{},\"ticket\":\"ow\"}');localStorage.setItem('kd_prefs_v1','{\"silent\":1}')" % json.dumps(json.dumps(sd)))
    q.goto(base + url); q.wait_for_timeout(1500); return q
if __name__ == '__main__':
    with sync_playwright() as pw:
        srv = serve(ROOT); base = 'http://127.0.0.1:%d' % srv.server_address[1]
        br = pw.chromium.launch(args=['--no-sandbox', '--autoplay-policy=no-user-gesture-required'])
        ctx = br.new_context(viewport={'width': 390, 'height': 780}); ctx.add_init_script(INIT)
        q = page(ctx, base, seed(12, 'morning', 24, 23), '/tour/')
        # (1) 置き方
        r = q.evaluate("()=>TRIP.spartaRule()"); chk('置き方: oneworld 13日目・スター 23日目は 着いた日のあと・出発の前の★の日', r == {'ow': True, 'star': True}, r)
        chk('スパルタの日の判定 TRIP.isSparta(13)', q.evaluate("()=>[TRIP.isSparta(13),TRIP.isSparta(12),TRIP.isSparta(14)]") == [True, False, False])
        # (2) 入口: 朝の1枚 → タップ → 強化合宿(いまある合宿の画面)が開く
        o = q.evaluate(OV); print('朝', o); chk('朝の1枚 DAY 24(174: ルルの計画を予告しない文)', bool(o) and 'DAY 24' in o and 'A day by the sea' in o and 'plan' not in o, o)
        q.evaluate("()=>document.querySelector('.trip-ov').click()"); q.wait_for_timeout(1800)
        v = q.evaluate(VIEWS); chk('174: タップのあと フォニックス画面(phoView)は開かない', 'phoView' not in v and 'campView' not in v, v)
        night = q.evaluate(OV)
        print('朝のあと', night, v); chk('朝の1枚を閉じても夜の1枚は来ない(街が開いた1日)', night is None, night)
        t = q.evaluate("()=>JSON.parse(localStorage.getItem('kanpe-trip-v1'))"); chk('旧24日目の記録は 新しい表の13日目(ホノルルの海の日。2026-12-28。前は15)・DAY 24 のまま続く', t['ph'] == 'day' and t['td'] == 13 and t['day'] == 24 and t['c']['code'] == 'HNL', [t['ph'], t['td'], t['day'], t.get('c')])
        q.close()
        # (4a) スパルタの日に 合宿を2回やっても その日の終わりは1回だけ(spartaDone は2回目は何もしない)
        old = seed(0, 'day', 15, 15); old['legs'] = []; old['ow2'] = 1   # 滞在の都市がない記録(念のための道)
        q = page(ctx, base, old); r = q.evaluate("()=>{var a=TRIP.spartaDone(function(){}),b=TRIP.spartaDone(function(){});return [a,b]}")
        chk('spartaDone は 1回目だけ true', r == [True, False], r); q.close()
        # (4b) ふつうの日(6日目)に 合宿をやっても 何も起きない(夜の1枚が出ない)
        q = page(ctx, base, seed(2, 'day', 6, 6)); r = q.evaluate("()=>[TRIP.spartaDone(function(){}),!!document.querySelector('.trip-ov')]")
        chk('ふつうの日は spartaDone が何もしない', r == [False, False], r); q.close()
        # (5) 互換: sp のない古い記録(030 の形)を読んでも壊れない。保存キーは同じ
        old = seed(2, 'day', 6, 6); old['days'] = [{'d': 1, 'td': 1, 'ph': {'s': 'sage', 'k': 'day', 'f': 0}, 'led': [], 'pick': []}]
        q = page(ctx, base, old); t = q.evaluate("()=>{var s=TRIP.state();return [s.days.length,s.days[0].sp,TRIP.KEY]}")
        chk('古い記録を読める(sp は 0 になる・キーは kanpe-trip-v1)', t == [1, 0, 'kanpe-trip-v1'], t); q.close()
        # (3b) 202: チェックモードにも、フォニックス画面(旧・強化合宿)へ入る口は無い(地図のボタン・スパルタの呼び出しとも)
        q = ctx.new_page(); q.on('pageerror', lambda e: ERR.append(str(e)[:160])); q.goto(base + '/tour/?check=1'); q.wait_for_timeout(1500)
        q.evaluate("()=>{try{showMap()}catch(e){}}"); q.wait_for_timeout(400)
        r = q.evaluate("()=>{var b=document.getElementById('boothBtn');return b?[!b.hidden,b.textContent]:null}")
        chk('チェックモード: 地図にフォニックス画面への点検用ボタンは無い(202)', r is None, r)
        q.evaluate("()=>{try{TRIP.hooks.sparta()}catch(e){}}"); q.wait_for_timeout(1200)
        v = q.evaluate(VIEWS); chk('チェックモード: スパルタの呼び出しでもフォニックス画面(phoView)は開かない', 'phoView' not in v, v); q.close()
        chk('JSエラーなし', not ERR, ERR); br.close()
    print('NG件数', bad); sys.exit(1 if bad else 0)
