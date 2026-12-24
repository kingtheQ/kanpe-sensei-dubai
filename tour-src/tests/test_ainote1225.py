# -*- coding: utf-8 -*-
"""2026-12-25: 24時間ルールのチケットの下のルルの日本語の合いの手と、断られたあとの3択。python3 tour-src/tests/test_ainote1225.py
(1) 14都市: スタッフの英語のあと、チケットが下へ広がり、左に日本語(都市・今の時刻・出発できる時刻を記録の値から作る)、右下にルルの顔。大きい時刻を隠さず、390pxの画面に収まる
(2) 合いの手はタップで閉じる(下の画面は残る)。声は付けない
(3) 時刻の言い方。出発できる時刻を過ぎたら「もう…行けるよ」
(4) 街の必須が終わっていない間は3択を出さず、地図へ戻る
(5) 街の必須が終わっていれば3択。選ぶと地図の上を歩いてその場所へ行き、着いた場所の隣に立つ。「寝る」はホテルに行ったことがある都市だけ
写真は AINOTE_SHOTS=フォルダ を付けると撮る。"""
import os, sys, re
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'flow025'))
from play import *
import json, time, datetime, zoneinfo
TZ = dict(NBO='Africa/Nairobi', DOH='Asia/Qatar', RVN='Europe/Helsinki', ATH='Europe/Athens', FCO='Europe/Rome', ZRH='Europe/Zurich', FRA='Europe/Berlin', LON='Europe/London', LIS='Europe/Lisbon', JFK='America/New_York', HNL='Pacific/Honolulu', SYD='Australia/Sydney', SIN='Asia/Singapore', BKK='Asia/Bangkok')
SHOTS = os.environ.get('AINOTE_SHOTS')
ORDER = ['NBO', 'DOH', 'RVN', 'ATH', 'FCO', 'ZRH', 'FRA', 'LON', 'LIS', 'JFK', 'HNL', 'SYD', 'SIN', 'BKK']
LEGS = [('HND', 'NBO'), ('NBO', 'DOH'), ('DOH', 'RVN'), ('RVN', 'ATH'), ('ATH', 'FCO'), ('FCO', 'ZRH'), ('ZRH', 'FRA'), ('FRA', 'LON'),
        ('LON', 'LIS'), ('LIS', 'JFK'), ('JFK', 'HNL'), ('HNL', 'AKL'), ('AKL', 'SYD'), ('SYD', 'SIN'), ('SIN', 'BKK'), ('BKK', 'HND')]
LANDED = dict(NBO=1, DOH=2, RVN=3, ATH=4, FCO=5, ZRH=6, FRA=7, LON=8, LIS=9, JFK=10, HNL=11, SYD=13, SIN=14, BKK=15)
PG = dict(NBO='/tour/', DOH='/tour/doha/', RVN='/tour/rovaniemi/', ATH='/tour/athens/', FCO='/tour/rome/', ZRH='/tour/zurich/', FRA='/tour/frankfurt/',
          LON='/tour/london/', LIS='/tour/lisbon/', JFK='/tour/newyork/', HNL='/tour/honolulu/', SYD='/tour/sydney/', SIN='/tour/singapore/', BKK='/tour/bangkok/')
bad = 0; ERR = []
def chk(name, ok, info=''):
    global bad
    print(('OK ' if ok else 'NG ') + name, ('' if ok else info))
    if not ok: bad += 1
def page(ctx, base, code, seen=None):
    n = LANDED[code]
    sd = {'v': 1, 'trip': 1, 'rev': 187, 'tk': 'star', 'day': 7, 'td': 7, 'ph': 'day', 'bun': 1,
          'legs': [{'i': i, 'fr': a, 'to': b, 'd': None, 'f': 1 if i < n else 0, 'l': 1 if i < n else 0} for i, (a, b) in enumerate(LEGS)],
          'days': [], 'cur': {'led': [], 'pick': []}}
    t0 = int(time.time() * 1000) - 3600000   # 着いて1時間(滞在の記録)
    sd['c'] = {'code': code, 't0': t0, 'n': 0, 'ld': datetime.datetime.now(zoneinfo.ZoneInfo(TZ[code])).strftime('%Y-%m-%d'), 'lp': t0}
    q = ctx.new_page(); q.on('pageerror', lambda e: ERR.append(code + ' ' + str(e)[:160]))
    if code == 'NBO' and seen is None: seen = {v: 1 for v in ('nbo_immig1', 'nbo_immig2', 'nbo_bag1', 'nbo_bag2', 'nbo_sim1', 'nbo_sim2', 'nbo_taxi1', 'nbo_taxi2')}
    q.add_init_script("if(!sessionStorage.getItem('a1225')){sessionStorage.setItem('a1225','1');localStorage.clear();localStorage.setItem('kanpe-trip-v1',%s);localStorage.setItem('kanpe-tour-save-v1',%s);localStorage.setItem('kd_prefs_v1','{\"silent\":1}')}"
                      % (json.dumps(json.dumps(sd)), json.dumps(json.dumps({'seen': seen or {}, 'ticket': 'star'}))))
    q.goto(base + PG[code]); q.wait_for_timeout(1500); return q
def dep(q):
    q.evaluate("()=>{var s=OM198.st.spots.filter(function(x){return x.m==='dep'})[0];OM198.tap(s.id)}"); q.wait_for_timeout(600)
DONE = {}
def done_seen(ctx, base, code, hotel=True):
    # 到着と街の必須、ホテル(hotel=True)を済みにした記録を作る
    if (code, hotel) not in DONE:
        q = page(ctx, base, code)
        DONE[(code, hotel)] = q.evaluate("""a=>{var code=a[0],o={};TRIP.REQ210[code].forEach(function(g){TRIP.GROUPS[g].forEach(function(x){o[x[0]]=1})});
          var p=OM198.place(OM198.hotel()),hv=(p.v||[]).concat((p.menu||[]).map(function(m){return m[1]}));
          if(a[1]){(p.v||[]).forEach(function(v){o[v]=1});if(p.id==='hsong')o.nbo_room=1}else hv.forEach(function(v){delete o[v]});return o}""", [code, hotel])
        q.close()
    return DONE[(code, hotel)]
NOTE = "()=>{var a=document.querySelector('.sr-ov .sr-ai');if(!a)return null;var t=document.querySelector('.sr-ov .sr-tk-dt').getBoundingClientRect(),r=a.getBoundingClientRect(),k=document.querySelector('.sr-ov .sr-tk').getBoundingClientRect(),c=document.querySelector('.sr-ov .sr-col').getBoundingClientRect(),im=a.querySelector('img'),f=a.querySelector('.sr-ai-f').getBoundingClientRect();return {l:[].map.call(a.querySelectorAll('.sr-ai-t span'),function(s){return s.textContent}),h:r.height,clear:t.bottom<=r.top+1,fit:c.top>=0&&c.bottom<=innerHeight&&k.left>=0&&k.right<=innerWidth,face:!!(im&&im.complete&&im.naturalWidth>0)&&f.left>r.left+r.width/2&&f.height>=60}}"
TK = "()=>document.querySelector('.sr-ov .sr-tk').getBoundingClientRect().height"
if __name__ == '__main__':
    srv = serve(ROOT); base = 'http://127.0.0.1:%d' % srv.server_address[1]
    with sync_playwright() as pw:
        br = pw.chromium.launch(args=['--no-sandbox'])
        ctx = br.new_context(viewport={'width': 390, 'height': 780}); ctx.add_init_script(INIT)
        # 広がる前の写真を撮るため、読み上げの終わりを止めておける
        ctx.add_init_script("(function(){var s=speechSynthesis.speak;speechSynthesis.speak=function(u){if(window.__HOLD){window.__held=u;window.__lastSay=u.text;return}return s.call(speechSynthesis,u)}})()")
        for code in ORDER:
            q = page(ctx, base, code)
            q.evaluate("()=>{window.__HOLD=1}"); dep(q)
            before = q.evaluate(NOTE); h0 = q.evaluate(TK)
            chk('%s (1) 英語の途中は広がらない' % code, before is None, before)
            if SHOTS: q.screenshot(path='%s/%s-1-before.png' % (SHOTS, code))
            q.evaluate("()=>{window.__HOLD=0;var u=window.__held;if(u&&u.onend)u.onend({})}"); q.wait_for_timeout(1000)
            n = q.evaluate(NOTE)
            if n is None: q.wait_for_timeout(9000); n = q.evaluate(NOTE)
            n = n or {}
            l = n.get('l') or ['', '']
            want = q.evaluate("c=>{var u=+TRIP.stayInfo().until;function f(ms){return TRIP.clockText(c,ms)}return [f(TRIP.now210()),f(u)]}", code)
            tm = lambda s: re.sub(r'^12(?=:\d\d AM)', '0', s).split(' ')[0]   # 夜中の12時台は 0:xx と言う
            m = re.search('の(\\d+):(\\d\\d)', l[0]); w = tm(want[0]).split(':')   # 分の変わり目は1分の差を許す
            near = bool(m and w[0] == m.group(1) and (int(w[1]) - int(m.group(2))) % 60 <= 1)
            chk('%s (1) 合いの手: 今の時刻と出発できる時刻が記録の値' % code, near and tm(want[1]) in l[1] and '今、' in l[0] and re.search('(今日の|明日の).*を過ぎたら、次の(国|町)へ行けるよ$', l[1]), (l, want))
            chk('%s (1) 下へ広がる・大きい時刻を隠さない・画面内・右下にルルの顔' % code, n.get('clear') and n.get('fit') and n.get('face') and q.evaluate(TK) > h0 + 50, n)
            if SHOTS: q.screenshot(path='%s/%s-2-after.png' % (SHOTS, code))
            q.click('.sr-ov .sr-ai'); q.wait_for_timeout(300)
            chk('%s (2) タップで閉じる(チケットは残る)' % code, q.evaluate("()=>!document.querySelector('.sr-ai')&&!!document.querySelector('.sr-tk')"))
            for _ in range(3):
                q.evaluate("()=>{var o=document.querySelector('.sr-ov');if(o)o.click()}"); q.wait_for_timeout(300)
            chk('%s (4) 街が残っている間は3択を出さず地図へ' % code, q.evaluate("()=>!document.querySelector('#wait242')&&!document.querySelector('.sr-ov')&&OM198.view()==='map'"))
            q.close()
        # (3)
        q = page(ctx, base, 'DOH')
        q.evaluate("()=>{var u=+TRIP.stayInfo().until;window.__HOLD=1}"); dep(q)
        q.evaluate("()=>{window.__HOLD=0;var u=window.__held;if(u&&u.onend)u.onend({})}"); q.wait_for_timeout(1000)
        q.evaluate("()=>{window.__CLK210=+TRIP.stayInfo().until-Date.now()+60000}"); q.wait_for_timeout(1500)   # 開いたまま時刻が過ぎる
        l = q.evaluate("()=>[].map.call(document.querySelectorAll('.sr-ai-t span'),function(s){return s.textContent})")
        chk('(3) 出発できる時刻を過ぎたら「もう次の国へ行けるよ」', len(l) == 2 and l[1] == 'もう次の国へ行けるよ', l)
        q.close()
        # (5)
        for code in ORDER:
            for key in ('eng', 'local', 'sleep'):
                q = page(ctx, base, code, seen=done_seen(ctx, base, code)); dep(q)
                for _ in range(4):
                    if q.evaluate("()=>!!document.querySelector('#wait242')"): break
                    q.evaluate("()=>{var o=document.querySelector('.sr-ov');if(o)o.click()}"); q.wait_for_timeout(400)
                has = q.evaluate("k=>!!document.querySelector('#wait242 [data-k242='+k+']')", key)
                if not has: chk('%s (5) %s の選択肢' % (code, key), False, q.evaluate("()=>[OM198.hotel(),TRIP.stayInfo()]")); q.close(); continue
                # 空港に立っている状態から選ぶ(歩くのが見えるように)
                p0 = q.evaluate("()=>{var s=OM198.st.spots.filter(function(x){return x.m==='dep'})[0];OM198.st.pos=s.id;return s.id}")
                q.click('#wait242 [data-k242=%s]' % key)
                walked = False
                for _ in range(60):
                    q.wait_for_timeout(100)
                    if q.evaluate("()=>OM198.walking()"): walked = True
                    elif walked: break
                q.wait_for_timeout(700)
                pos = q.evaluate("()=>OM198.pos()")
                st = q.evaluate("()=>({view:OM198.view(),sch:!!document.querySelector('.sch208,#sch208')&&true,bed:!!document.querySelector('.trip-bed'),hub:OM198.hotel()})")
                ok = walked and pos != p0
                if key == 'eng': ok = ok and (pos == 'eikai' or pos.endswith('school'))
                if key == 'sleep': ok = ok and pos == st['hub'] and st['bed']
                if key == 'local': ok = ok and st['view'] == 'scene'
                chk('%s (5) %s: 歩いて行き、その場所で始まる' % (code, key), ok, (p0, pos, walked, st))
                if key == 'local':
                    q.evaluate("()=>{var b=document.getElementById('exitBtn');if(b)b.click()}"); q.wait_for_timeout(1200)
                    chk('%s (5) カフェから地図に戻っても、その場所の隣' % code, q.evaluate("()=>OM198.view()==='map'&&OM198.pos()") == pos, q.evaluate("()=>[OM198.view(),OM198.pos()]"))
                q.close()
        for code in ('NBO', 'DOH'):
            q = page(ctx, base, code, seen=done_seen(ctx, base, code, False)); dep(q)
            for _ in range(4):
                if q.evaluate("()=>!!document.querySelector('#wait242')"): break
                q.evaluate("()=>{var o=document.querySelector('.sr-ov');if(o)o.click()}"); q.wait_for_timeout(400)
            if code == 'NBO':
                chk('NBO (5) ホテルに行っていなければ「寝る」を出さない', q.evaluate("()=>!!document.querySelector('#wait242 [data-k242=eng]')&&!document.querySelector('#wait242 [data-k242=sleep]')"))
            q.close()
        br.close()
    chk('ページのエラーなし', not ERR, ERR[:5])
    print('NGあり: %d NG' % bad if bad else 'ALL OK'); sys.exit(1 if bad else 0)
