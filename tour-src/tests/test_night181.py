# -*- coding: utf-8 -*-
"""タスク181 常設テスト: 夜の1枚が「その日の写真＋ルルの一言1行」になっているか。python3 tour-src/tests/test_night181.py
決定(2026-12-11 指示書181・177レビュー優先6位): 夜の1枚の主役を写真＋ルルの一言に。出費の行と「Good night, King.」は出さない。
写真の暗いかぶせ(明るさ .35 から 3.4秒かけて戻す)を外す。出費の記録(led)は残り、29日目の精算・アルバムが今までどおり読む。朝の1枚は変えない。
 (a) スター券の全29日(休養日を含む)で、夜の1枚の中身が「DAY n」と英語1行(と▶)だけ。出費・「Good night, King.」・日本語が出ない
 (b) 場面のない日(スター4・16・21日目=休養日)は、翌日への予告(Tomorrow …)。22日目はタスク185で海の出来事が入ったので、その日の一言
 (c) 同じ日に性質のちがう場面がある日(スター3日目: 市場とサファリ)は、写真の場面で言い分ける
 (d) 写真に明るさのかぶせ(CSS filter)がなく、1.5秒の時点で、落ち着いたあとの明るさと同じ(≒かぶせなし)・平均の明るさが 70 以上(390px幅)
 (e) 一言が声に渡る(hooks.say)。夜の1枚を閉じると日の記録が1つ増えて朝へ進む
 (f) 出費の記録は残る: 夜の1枚には出ないが、保存の led・アルバム(albumPages)の行・精算(settle)の合計は今までどおり
 (g) 朝の1枚(DAY カード)の中身は変わらない
 (h) oneworld(ow)券の作ってある日(1〜8・15〜17日目。9〜14は通り過ぎる都市の欠番)にも一言がある。表にない日は翌日の朝のひとこと(予告)に落ちる
マイク・実機は確認できない(音声認識・声は偽物)。写真の絵はコード描画(実画の場面でも、夜の写真は代用の絵になる場所がある。181の報告を参照)。"""
import os, re, sys, json
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(HERE, 'flow025'))
from play import serve
from playwright.sync_api import sync_playwright
from PIL import Image
import io
bad = []
def chk(n, ok, v=''):
    print(('OK  ' if ok else 'NG  ') + n, v if v != '' else '', flush=True)
    if not ok: bad.append(n)
# スター券の各日: 夜の写真(その日の最後の場面の絵の名前)と、その場面があるページ
STAR = {1: ('cabinT', ''), 2: ('taxi', ''), 3: ('safariK', ''), 4: (None, ''), 5: ('taxi', ''), 6: ('dmetro', 'doha'), 7: ('cbreak', 'doha'), 8: ('rbus', 'rovaniemi'), 9: ('rrein', 'rovaniemi'), 10: ('rhotel', 'rovaniemi'), 11: ('ametro', 'athens'), 12: ('ahotel', 'athens'), 13: ('mhotel', 'rome'), 14: ('zhotel', 'zurich'), 15: ('fhotel', 'frankfurt'), 16: ('uhotel', 'london'), 17: (None, 'london'), 18: ('lhotel', 'lisbon'), 19: ('nytaxi', 'newyork'), 20: ('nyhotel', 'newyork'), 21: ('hnhotel', 'honolulu'), 22: (None, 'honolulu'), 23: ('hnhotel', 'honolulu'), 24: ('hngate', 'honolulu'), 25: ('shotel', 'sydney'), 26: ('sgktv', 'singapore'), 27: ('krail', 'bangkok'), 28: ('kdgate', 'bangkok'), 29: ('hgateOW', '')}   # 187: DAY 5 を2日に分けたので 5日目以降は +1(5日目=ナイロビの空港・6日目=出発+ドーハ到着)
REST = [4, 17, 22]
OW_BUILT = list(range(1, 9)) + list(range(15, 18))   # 2026-12-24: oneworld の新しい表(19日)で場面のある日
INIT = ("try{speechSynthesis.speak=function(u){setTimeout(function(){if(u.onend)u.onend({})},8)};speechSynthesis.cancel=function(){}}catch(e){}"
        "localStorage.setItem('kanpe-set-v1',JSON.stringify({v:1,vmode:'pick'}));")
SEED = """([tk,td,bg,led])=>{try{localStorage.removeItem('kanpe-trip-v1')}catch(e){}
 var o=document.querySelector('.trip-ov');if(o)o.remove();
 window.__said=[];TRIP.hooks.say=function(t){window.__said.push(t)};
 TRIP.reset&&TRIP.reset();TRIP.sync();TRIP.setTicket(tk);var s=TRIP.state();
 s.day=td;s.td=td;s.ph='night';s.nph=bg?{s:bg,k:'day',f:0}:{s:'raw',k:'face',f:0};s.cur={led:led||[],pick:[]};
 return TRIP.night(function(){})}"""
OVJS = """()=>{var o=document.querySelector('.trip-ov');if(!o)return null;var p=o.querySelector('.trip-photo');
 return {t:o.innerText.replace(/\\s+/g,' ').trim(),lulu:(o.querySelector('.trip-lulu')||{}).textContent||null,line:!!o.querySelector('.trip-line'),say:!!o.querySelector('.trip-say'),
  filter:p?getComputedStyle(p).filter:null,photo:!!p}}"""
RECT = "()=>{var c=document.querySelector('.trip-photo');if(!c)return null;var b=c.getBoundingClientRect();return [b.x,b.y,b.x+b.width,b.y+b.height].map(Math.round)}"
def lum(png, box):
    im = Image.open(io.BytesIO(png)).convert('L').crop(tuple(box)); px = list(im.tobytes()); return sum(px) / len(px)
ERR = []
LULU_OK = re.compile(r"^[A-Za-z][A-Za-z ,.'!?]*$")
srv = serve(ROOT); base = 'http://127.0.0.1:%d' % srv.server_address[1]
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox', '--autoplay-policy=no-user-gesture-required'])
    ctx = br.new_context(viewport={'width': 390, 'height': 780}); ctx.add_init_script(INIT)
    pg = ctx.new_page(); pg.on('pageerror', lambda e: ERR.append(str(e)[:160]))
    cur = [None]
    def openpage(sub):
        if cur[0] == sub: return
        pg.goto(base + '/tour/' + (sub + '/' if sub else '')); pg.wait_for_timeout(900); cur[0] = sub
    lums = {}
    for td in range(1, 30):
        bg, sub = STAR[td]; openpage(sub)
        pg.evaluate(SEED, ['star', td, bg, []]); pg.wait_for_timeout(150)
        o = pg.evaluate(OVJS)
        ln = o['lulu'] or ''
        chk('スター%2d日目: 夜の1枚=「DAY n」＋英語1行だけ' % td, o['t'] == 'DAY %d %s ▶' % (td, ln) and bool(LULU_OK.match(ln)) and len(ln) <= 60 and not o['line'] and not o['say'], o['t'])
        chk('スター%2d日目: 出費・Good night, King. が出ない' % td, 'Good night' not in o['t'] and not re.search(r'JPY|KES|QAR|USD| · ', o['t']))
        chk('スター%2d日目: 写真に明るさのかぶせ(filter)がない' % td, o['photo'] and o['filter'] in ('none', ''), o['filter'])
        chk('スター%2d日目: 一言が声に渡る' % td, pg.evaluate("()=>window.__said.slice()") == [ln])
        if td in REST: chk('スター%2d日目(場面のない日): 翌日への予告' % td, ln.startswith('Tomorrow'), ln)
        r = pg.evaluate(RECT); pg.wait_for_timeout(1250); a = lum(pg.screenshot(), r); pg.wait_for_timeout(2600); b = lum(pg.screenshot(), r)
        lums[td] = (round(a, 1), round(b, 1))
        chk('スター%2d日目: 1.5秒で写真が落ち着いた明るさ(かぶせなし)・平均 70 以上' % td, abs(a - b) < 2 and b >= 70, '%.1f → %.1f' % (a, b))
    # (c) 3日目: 市場とサファリで言い分ける
    openpage('')
    lines = {}
    for bgn in ('marketK', 'safariK'):
        pg.evaluate(SEED, ['star', 3, bgn, []]); lines[bgn] = pg.evaluate(OVJS)['lulu']
    chk('スター3日目: 市場とサファリで一言が違う(サファリ=キリン)', lines['marketK'] != lines['safariK'] and 'giraffe' in lines['safariK'], lines)
    # (e) 閉じる → 日の記録が増えて朝(か wait)へ
    pg.evaluate(SEED, ['star', 2, 'taxi', []]); pg.wait_for_timeout(1500)
    n0 = pg.evaluate("()=>TRIP.state().days.length")
    pg.evaluate("()=>{var o=document.querySelector('.trip-ov');if(o)o.click()}"); pg.wait_for_timeout(500)
    st = pg.evaluate("()=>({n:TRIP.state().days.length,ph:TRIP.state().ph,td:TRIP.state().td})")
    chk('夜の1枚を閉じると 日の記録が1つ増え 朝へ進む', st['n'] == n0 + 1 and st['ph'] in ('morning', 'wait') and st['td'] == 3, st)
    # (f) 出費の記録は残る
    openpage('')
    pg.evaluate(SEED, ['star', 2, 'taxi', [['taxi', 3000, 'KES']]]); pg.wait_for_timeout(1500)
    o = pg.evaluate(OVJS)
    chk('出費: 夜の1枚に出ない', 'Taxi' not in o['t'] and '3,000' not in o['t'], o['t'])
    pg.evaluate("()=>{var o=document.querySelector('.trip-ov');if(o)o.click()}"); pg.wait_for_timeout(500)
    keep = pg.evaluate("()=>{var s=TRIP.state();var d=s.days[s.days.length-1];return {led:d.led,album:TRIP.albumPages().map(function(x){return x.d+'|'+x.line}),total:TRIP.settle().total,info:TRIP.settle().bestSum}}")
    chk('出費: 日の記録(led)に残る', keep['led'] == [['taxi', 3000, 'KES']], keep['led'])
    chk('出費: アルバムの行は今までどおり(Taxi · 3,000 KES)', '2|Taxi · 3,000 KES' in keep['album'], keep['album'])
    chk('出費: 精算の合計が 3,600 円ぶん(3,000 KES × 1.2)含む', keep['total'] >= 3600, keep['total'])
    # (g) 朝の1枚は変えない
    pg.evaluate("""()=>{try{localStorage.removeItem('kanpe-trip-v1')}catch(e){}var o=document.querySelector('.trip-ov');if(o)o.remove();TRIP.reset&&TRIP.reset();TRIP.sync();TRIP.setTicket('star');var s=TRIP.state();s.legs[0].f=s.legs[0].l=1;s.day=2;s.td=3;s.ph='morning';s.cur={led:[],pick:[]};return TRIP.morning(function(){})}""")
    pg.wait_for_timeout(300); m = pg.evaluate(OVJS)
    chk('朝の1枚(スター3日目)は従来どおり', m and m['t'].startswith("DAY 3 Nairobi. Let's go on a safari."), m and m['t'])
    # (h) ow
    for td in OW_BUILT:
        pg.evaluate(SEED, ['ow', td, 'taxi', []]); o = pg.evaluate(OVJS); ln = o['lulu'] or ''
        chk('ow %2d日目: 一言がある' % td, bool(LULU_OK.match(ln)) and o['t'] == 'DAY %d %s ▶' % (td, ln), o['t'])
    pg.evaluate(SEED, ['ow', 9, 'taxi', []]); o = pg.evaluate(OVJS)
    chk('ow 9日目(場面がまだない日): 翌日の朝のひとこと(予告)に落ちる', o['lulu'] and o['lulu'].startswith('Madrid.'), o['lulu'])
    br.close()
chk('JSエラーなし', not ERR, ERR[:5])
print('\n明るさ(1.5秒→落ち着き)', json.dumps(lums))
print('失敗', len(bad), bad)
sys.exit(1 if bad else 0)
