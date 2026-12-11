# -*- coding: utf-8 -*-
"""タスク162: バンコク出発の直後の記録(自作)から、世界マップ→羽田→28日目の朝の1枚→夜→エンディングの入口(29日目の1枚)→エンディング→Close the album を確かめる。
さらに、開き直したときの30日目の1枚(One month later.)・hnd_ret の無いセーブ(keep.hnd1 なし)でも入口が出ることを確かめる。
使い方: python3 -I tour-src/tests/e2e162/check162.py [--snap /tmp/xx/bkk_snap.json]   記録が無ければ、この中で作る(mk_snap)。
外部通信は止める(harness の Probe)。JSエラー0・読み込み失敗0が合格の条件。"""
import os, sys, json
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'e2e156'))
from harness import *

MK = r"""(keep)=>{
 localStorage.clear();
 var T=TRIP; T.setTicket('star'); var s=T.state();
 var vids={};Object.keys(T.GROUPS).forEach(function(g){T.GROUPS[g].forEach(function(a){a.forEach(function(v){vids[v]=1})})});
 delete vids.hnd_return;
 var i;
 for(i=0;i<15;i++){var l=s.legs[i];l.f=1;l.l=1;l.dt='2026-12-0'+(1+i%9);l.d=T.legInfo(i).td}
 s.days=[];for(i=1;i<=27;i++)s.days.push({d:i,td:i,ph:{s:'night',k:'night'},led:[['fee',500*i,'JPY']],pick:[]});
 s.day=27;s.td=28;s.ph=keep?'morning':'wait';s.bun=1;s.cur={led:[],pick:[]};
 T.save();
 var tk={ticket:'star',seen:vids};if(keep)tk.keep={hnd1:1};
 localStorage.setItem('kanpe-tour-save-v1',JSON.stringify(tk));
 localStorage.setItem('kanpe-world-v1',JSON.stringify({at:'bangkok',seen:{haneda:1,bangkok:1},cleared:{haneda:1,nairobi:1,doha:1,rovaniemi:1,athens:1,rome:1,zurich:1,frankfurt:1,london:1,lisbon:1,newyork:1,honolulu:1,sydney:1,singapore:1,bangkok:1}}));
 var o={};for(var k=0;k<localStorage.length;k++){var kk=localStorage.key(k);o[kk]=localStorage.getItem(kk)}return o}"""
OVT = "()=>[].slice.call(document.querySelectorAll('.trip-ov')).map(function(o){return o.textContent.replace(/\\s+/g,' ').trim()})"
RES = []
def ok(name, cond, info=''):
    RES.append((name, bool(cond), info)); print(('PASS ' if cond else 'FAIL ') + name, info, flush=True)

with sync_playwright() as pw:
    srv = serve(); base = 'http://127.0.0.1:%d' % srv.server_address[1]
    br = launch(pw)
    def newp(snap):
        ctx = new_context(br); pr = Probe(base, lambda: None); pr.attach(ctx); p = ctx.new_page()
        p.goto(base + '/world/'); p.wait_for_timeout(500)
        p.evaluate("(o)=>{localStorage.clear();for(var k in o)localStorage.setItem(k,o[k])}", snap)
        return ctx, pr, p
    seed = new_context(br).new_page(); seed.goto(base + '/world/'); seed.wait_for_timeout(500)
    SNAP = {True: seed.evaluate(MK, True), False: seed.evaluate(MK, False)}

    # ---- A: hnd_ret あり(通常) ----
    ctx, pr, p = newp(SNAP[True])
    p.goto(base + '/world/?map=1'); p.wait_for_timeout(1500)
    p.click('#mGate'); p.wait_for_timeout(500)
    opts = p.evaluate("()=>[].slice.call(document.querySelectorAll('#opts .opt')).filter(function(x){return x.offsetParent}).map(function(x){return x.textContent.trim()})")
    ok('B10 搭乗ゲートに羽田が出る', any('羽田' in o for o in opts), opts)
    p.evaluate("()=>{var o=[].slice.call(document.querySelectorAll('#opts .opt')).filter(function(x){return x.offsetParent&&/羽田/.test(x.textContent)});o[0].click()}")
    p.wait_for_url('**/tour/**', timeout=30000); p.wait_for_timeout(2500)
    ok('B10 羽田へ飛ぶと ../tour/ へ入る', p.url.rstrip('/').endswith('/tour') or '/tour/#' in p.url or p.url.split('#')[0].endswith('/tour/'), p.url)
    st = p.evaluate("()=>{var s=TRIP.state();return {landed:TRIP.landed(),total:TRIP.total(),here:TRIP.here(),ph:s.ph,td:s.td,f:s.legs.every(function(l){return l.f&&l.l}),last:s.legs[15]}}")
    ok('B10 帰国便(16区間目)が券の束で「着いた」', st['landed'] == 16 and st['f'] and st['here'] == 'HND', st)
    ov = p.evaluate(OVT)
    ok('B10 28日目の朝の1枚が開く', any('DAY 28' in t and 'Tokyo. Welcome back.' in t for t in ov), ov)
    p.screenshot(path='/tmp/c162_morning28.png')
    # 朝の1枚を閉じて、帰国場面のあとの流れ(afterScene)を、実際の呼び出しと同じに通す
    p.click('.trip-ov'); p.wait_for_timeout(600)
    p.evaluate("()=>{var s=JSON.parse(localStorage.getItem('kanpe-tour-save-v1'));s.seen.hnd_return=1;localStorage.setItem('kanpe-tour-save-v1',JSON.stringify(s));window.__done=0;TRIP.afterScene({vid:'hnd_return',d:{}},function(){window.__done=1})}")
    p.wait_for_timeout(600)
    ov = p.evaluate(OVT); ok('28日目の夜の1枚', any('DAY 28' in t and 'Tokyo is quiet. We are home.' in t for t in ov), ov)
    p.wait_for_timeout(1700); p.click('.trip-ov'); p.wait_for_timeout(1800)
    ov = p.evaluate(OVT)
    ok('B11 帰国場面のあとにエンディングの入口(29日目の1枚)が出る', any('Home. The receipts are on the table.' in t for t in ov), ov)
    p.screenshot(path='/tmp/c162_home29.png')
    st = p.evaluate("()=>{var s=TRIP.state();return {ph:s.ph,td:s.td,days:s.days.length}}")
    p.click('.trip-ov'); p.wait_for_url('**/tour/ending/**', timeout=15000); p.wait_for_timeout(2500)
    ok('B11 ▶でエンディングへ入る', '/tour/ending/' in p.url, p.url)
    st2 = json.loads(p.evaluate("()=>localStorage.getItem('kanpe-trip-v1')"))
    ok('表の日は30へ・29/30日目の行は残る', st2['td'] == 30 and st2['ph'] == 'wait' and p.evaluate("()=>[TRIP.rowOf(29)[4],TRIP.rowOf(30)[4]]") == ['Home. The receipts are on the table.', 'One month later.'], st2['td'])
    # エンディングを最後まで: 無声(マイクなし)の単語タップなどは、156 の道具(drive.step)でプレイヤーと同じに進める
    from drive import step
    for _ in range(600):
        if '/world/' in p.url: break
        a = step(p)
        p.wait_for_timeout(300)
        if a and 'Close the album' in str(a): print('  step:', a, flush=True)
    p.wait_for_timeout(2000)
    ok('エンディングの Close the album のあと 世界マップへ戻る', '/world/' in p.url, p.url)
    mp = p.evaluate("()=>({map:!!document.querySelector('#sMap')&&document.querySelector('#sMap').offsetParent!==null,back:document.getElementById('mBack')&&!document.getElementById('mBack').hidden,gate:document.getElementById('mGate')&&document.getElementById('mGate').offsetParent!==null})")
    print('  world after close:', mp); p.screenshot(path='/tmp/c162_after_close.png')
    # 30日目の1枚: 開き直し(トリップ画面を読み込み直す)
    p.goto(base + '/tour/'); p.wait_for_timeout(2500)
    ov = p.evaluate(OVT)
    ok('取りこぼし防止: 開き直すと30日目の1枚(One month later.)が出る', any('One month later.' in t for t in ov), ov)
    p.screenshot(path='/tmp/c162_month30.png')
    p.click('.trip-ov'); p.wait_for_url('**/tour/ending/**', timeout=15000)
    ok('30日目の1枚からもエンディングへ入る', '/tour/ending/' in p.url, p.url)
    ok('A JSエラー0・読み込み失敗0', not pr.pageerr and not pr.console and not pr.failed, (pr.pageerr[:3], pr.console[:3], pr.failed[:3]))
    ctx.close()

    # ---- B: keep.hnd1 なし(hnd_ret が載らない)でも、羽田に着いたら入口が出る ----
    ctx, pr, p = newp(SNAP[False])
    p.goto(base + '/world/?map=1'); p.wait_for_timeout(1500); p.click('#mGate'); p.wait_for_timeout(500)
    p.evaluate("()=>{var o=[].slice.call(document.querySelectorAll('#opts .opt')).filter(function(x){return x.offsetParent&&/羽田/.test(x.textContent)});o[0].click()}")
    p.wait_for_url('**/tour/**', timeout=30000); p.wait_for_timeout(2500)
    ov = p.evaluate(OVT); ok('B keep なし: 羽田に着くとエンディングの入口が出る', any('Home. The receipts are on the table.' in t for t in ov), ov)
    ok('B JSエラー0', not pr.pageerr and not pr.console and not pr.failed, (pr.pageerr[:3], pr.console[:3], pr.failed[:3]))
    ctx.close()

    # ---- C: 旅の途中では入口が出ない(バンコク出発の前) ----
    ctx, pr, p = newp(SNAP[True])
    p.evaluate("()=>{var s=JSON.parse(localStorage.getItem('kanpe-trip-v1'));s.legs[14].l=0;s.legs[14].f=0;localStorage.setItem('kanpe-trip-v1',JSON.stringify(s))}")
    p.goto(base + '/tour/bangkok/'); p.wait_for_timeout(2500)
    ov = p.evaluate(OVT); ok('C 旅の途中(区間が残る)では入口が出ない', not any('Home.' in t or 'One month' in t for t in ov), ov)
    ctx.close()
    br.close()
bad = [r for r in RES if not r[1]]
print('\n結果: 合格 %d / %d' % (len(RES) - len(bad), len(RES)))
sys.exit(1 if bad else 0)
