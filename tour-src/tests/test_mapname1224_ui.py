# -*- coding: utf-8 -*-
"""2026-12-24(恒常テスト・実ブラウザ 幅390px/320px): まだ着いていない都市の地図の上に都市の名前を出す・空港の寄り道5か所の名前(キングの決定)。計算は test_owstay1224.py の N・test_mapkey1224.py の Q。
  W1 13都市×両券(ナイロビは羽田と同じページで、着く前は羽田の地図になる): 着く前の地図は全部鍵のまま、都市の名前と「いまは ◯◯」の札が出る・丸に重ならない・画面からはみ出さない・題は「到着」と言わない
  W2 札は押せない(下の場所がそのまま押せる) / W3 着いたら札は消えて、題は「◯◯に到着」/ W4 もう出た都市には出ない / W5 幅320px / W6 寄り道5か所の新しい名前が地図に出る・はみ出さない
使い方: python3 -I -B tour-src/tests/test_mapname1224_ui.py(先に python3 -B tour-src/build.py)"""
import os
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'test_owlap1224_ui.py'), encoding='utf-8').read()
exec(compile(src[src.index('import os, re'):src.index('srv, base = serve()')], 'owlap1224_ui の道具', 'exec'))
C = {'DOH': ('doha', 'ドーハ'), 'RVN': ('rovaniemi', 'ロヴァニエミ'), 'ATH': ('athens', 'アテネ'), 'FCO': ('rome', 'ローマ'), 'ZRH': ('zurich', 'チューリッヒ'), 'FRA': ('frankfurt', 'フランクフルト'), 'LON': ('london', 'ロンドン'),
     'LIS': ('lisbon', 'リスボン'), 'JFK': ('newyork', 'ニューヨーク'), 'HNL': ('honolulu', 'ホノルル'), 'SYD': ('sydney', 'シドニー'), 'SIN': ('singapore', 'シンガポール'), 'BKK': ('bangkok', 'バンコク')}
JP = dict({k: v[1] for k, v in C.items()}, NBO='ナイロビ', HND='羽田'); WID.update({k: v[0] for k, v in C.items()}); WID.update(NBO='nairobi', HND='haneda')
NAMES = {'DOH': ('dohapt1', '空港の到着ホール'), 'RVN': ('rvnapt1', '到着ロビーとバス'), 'FRA': ('fraapt1', '空港の駅とホール'), 'SYD': ('sydapt1', '空港の店と電車'), 'BKK': ('bkkapt1', '空港の屋台と案内')}
LOOK = """()=>{document.querySelectorAll('.trip-ov').forEach(function(o){o.remove()});var p=document.getElementById('omny'),m=document.getElementById('map').getBoundingClientRect(),h=document.querySelector('#mapView .mapbar h1').textContent;
 var on=!!p&&!p.hidden&&p.offsetWidth>0,r=on?p.getBoundingClientRect():null,hit=0,lab=0,w=document.getElementById('omwx').getBoundingClientRect();
 function ov(a,b){return Math.max(0,Math.min(a.right,b.right)-Math.max(a.left,b.left))*Math.max(0,Math.min(a.bottom,b.bottom)-Math.max(a.top,b.top))}
 if(on){document.querySelectorAll('#omap .om-disc').forEach(function(e){if(ov(r,e.getBoundingClientRect())>1)hit++});document.querySelectorAll('#omap .om-plate').forEach(function(e){if(ov(r,e.getBoundingClientRect())>1)lab++})}
 return {on:on,t:on?[p.firstChild.textContent,p.lastChild.textContent]:null,inside:on?r.left>=m.left&&r.right<=m.right&&r.top>=m.top&&r.bottom<=m.bottom:null,wx:on?ov(r,w)<1:null,hit:hit,lab:lab,h:h,
  open:[].filter.call(document.querySelectorAll('#omap .om-spot'),function(g){return g.getAttribute('data-k3')==='open'}).length,n:document.querySelectorAll('#omap .om-spot').length,wide:document.documentElement.scrollWidth<=innerWidth+1,
  names:[].map.call(document.querySelectorAll('#omap .om-lbl'),function(g){var b=g.getBoundingClientRect();return [g.textContent,b.left>=m.left-1&&b.right<=m.right+1]}),pe:on?getComputedStyle(p).pointerEvents:''}}"""
def legs(tk, c):
    """c に着く前までの区間の数(乗り継ぎの1回目のドーハは数えない)。券の道にない都市は、ナイロビにいるとき"""
    L_ = L[tk]; i = len(L_) - 1 - L_[::-1].index(c) if c in L_[1:] else None
    n = i - 1 if i else (2 if tk == 'ow' else 1)
    while L_[n] not in WID: n -= 1   # 通り過ぎるだけの空港(ヘルシンキ・オークランド・マドリード〜ダラス)には止まらない
    return n
def look(br, tk, c, nl, w=390, h=844, name=''):
    here = L[tk][nl]; ctx, pg = open_(br, '/tour/%s/index.html' % C[c][0], rec(tk, here, nl, [], n=0, day=3, td=3, hours=2), w, h); pg.wait_for_timeout(500); v = pg.evaluate(LOOK)
    if name: shot(pg, name)
    ctx.close(); return here, v
srv, base = serve()
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    for tk in ('star', 'ow'):
        for c in C:
            nl = legs(tk, c); here, v = look(br, tk, c, nl, name='n-%s-%s' % (tk, c) if tk == 'star' or c in ('DOH', 'HNL') else '')
            chk('W1 %s %s: 着く前の地図の上に「%s／いまは %s」・全部鍵・丸に重ならない' % (tk, c, JP[c], JP[here]), v['on'] and v['t'] == [JP[c], '✈ いまは ' + JP[here]] and v['inside'] and v['wx'] and v['hit'] == 0 and v['lab'] == 0 and v['open'] == 0 and v['n'] > 8 and '到着' not in v['h'] and JP[c] in v['h'] and v['wide'] and v['pe'] == 'none', {k: v[k] for k in v if k != 'names'})
            if c in NAMES and tk == 'star': chk('W6 %s: 寄り道の名前は「%s」・札は地図の中' % (c, NAMES[c][1]), [NAMES[c][1], True] in v['names'], v['names'])
    for c in C:
        here, v = look(br, 'star', c, legs('star', c), 320, 568, 'n-320-%s' % c)
        chk('W5 320px %s: 札が地図の中に入る・丸にも名前にも重ならない' % c, v['on'] and v['t'][0] == JP[c] and v['inside'] and v['wx'] and v['hit'] == 0 and v['lab'] == 0 and v['wide'], {k: v[k] for k in v if k != 'names'})
    for tk, c in (('star', 'DOH'), ('ow', 'DOH'), ('ow', 'HNL'), ('star', 'BKK')):
        _, v = look(br, tk, c, len(L[tk]) - 1 - L[tk][::-1].index(c)); chk('W3 %s %s: 着いたら札は消える・題は「%sに到着」・入れる場所がある' % (tk, c, JP[c]), not v['on'] and v['h'].startswith(JP[c] + 'に到着') and v['open'] > 0, {k: v[k] for k in v if k != 'names'})
    _, v = look(br, 'star', 'DOH', 3); chk('W4 もう出た都市(ドーハ)の地図には出ない', not v['on'], v['t']); br.close()
srv.shutdown()
chk('ページのエラーなし', not errs, errs[:4])
print('\nNG %d' % len(bad) + (': ' + ' | '.join(bad) if bad else '\nALL OK')); sys.exit(1 if bad else 0)
