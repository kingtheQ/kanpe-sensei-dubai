# -*- coding: utf-8 -*-
"""点検モード(?check=1)の「水晶の入口」の恒常テスト(ヘッドレス)。使い方: python3 -I tour-src/tests/test_crystalchk_entry.py
背景(キング指摘 2026-12-16): 点検モードに水晶の入口が見当たらなかった(ナイロビのパネルの途中に埋もれ、ほかの都市には無かった)。
 A. 全14ページの点検パネルに、水晶の入口が「都市インデックスのすぐ下・友達の欄より上」に1つだけある
 B. ナイロビ: 日本語の宣言をのこす／3日目の夢へ／聞き比べ(水晶の欄)が出ている。「日本語の宣言を のこす」は点検パネル全体で1つだけ(古い重複の入口は無い)
 C. ほかの都市: 3つの入口があり、押すとナイロビへ ?check=1&crys=… で移る(点検モードのまま)。着いた先で日本語の宣言の画面/3日目の夢の問いが開く
 D. 古い表示が無い: 「(試作)」「実験室」の旧表示・チェック専用の大きなボタンは無い。通常モードに水晶の入口・CHECK は無い
マイク・実機の音は確認できない。"""
import os, sys, re
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'flow025'))
from play import serve, INIT, ROOT
from playwright.sync_api import sync_playwright
bad = []
def chk(n, ok, v=''):
    print(('OK  ' if ok else 'NG  ') + n, v if v != '' else '')
    if not ok: bad.append(n)
def rd(rel): return open(os.path.join(ROOT, rel), encoding='utf-8').read()

PAGES = ['nbo', 'doha', 'rovaniemi', 'athens', 'rome', 'zurich', 'frankfurt', 'honolulu', 'sydney', 'singapore', 'newyork', 'lisbon', 'london', 'bangkok']
def url(base, pg, q): return base + '/tour/' + ('' if pg == 'nbo' else pg + '/') + q

ck = rd('tour-src/check.js')
chk('A: check.js に水晶の入口(crysTop)と、移った先(crysauto)があり、build で都市インデックスの直後・友達の前に置く',
    'function crysTop' in ck and 'function crysauto' in ck and re.search(r'cidxSec\(\)\);\s*pan\.appendChild\(crysTop\(\)\);[^\n]*\n\s*pan\.appendChild\(frSec\(\)\)', ck) is not None)
chk('A: 古い置き場(パネルの途中の CRYS.chkSec 直呼び)は無い', len(re.findall(r'pan\.appendChild\(CRYS\.chkSec', ck)) == 0)
chk('D: 聞き比べに「日本語の宣言を のこす」の重複ボタンは無い', "'日本語の宣言を のこす'" not in rd('tour-src/crystal_cmp.js'))
chk('D: 「(試作)」の旧見出しは無い', '未来の声の水晶(試作)' not in rd('tour-src/crystal.js'))

with sync_playwright() as pw:
    srv = serve(ROOT); base = 'http://127.0.0.1:%d' % srv.server_address[1]
    br = pw.chromium.launch(args=['--no-sandbox'])
    def page(u, init=True):
        ctx = br.new_context(viewport={'width': 390, 'height': 780})
        if init: ctx.add_init_script(INIT)
        p = ctx.new_page(); p.goto(u); p.wait_for_timeout(1300); return p
    def openpanel(p):
        p.evaluate("()=>document.getElementById('chkBtn').click()"); p.wait_for_timeout(300)
    ORDER = "()=>{var k=[].map.call(document.getElementById('chkPan').children,function(e){return e.id||''});return [k.indexOf('chkCrysTop')>=0?k.indexOf('chkCrysTop'):k.indexOf('chkCrysGo'),k.indexOf('chkFr'),k.indexOf('chkCrysTop')<0&&k.indexOf('chkCrysGo')<0]}"
    for pg in PAGES:
        p = page(url(base, pg, '?check=1')); openpanel(p)
        n = p.evaluate("()=>document.querySelectorAll('#chkPan #chkCrysTop').length")
        o = p.evaluate("()=>{var ch=[].slice.call(document.getElementById('chkPan').children),i=ch.findIndex(function(e){return e.id==='chkCrysTop'}),f=ch.findIndex(function(e){return e.id==='chkFr'}),c=ch.findIndex(function(e){return /chkCidx|cidx/.test(e.id||'')||/全都市/.test(e.textContent.slice(0,60))});return [c,i,f]}")
        chk('A %s: 水晶の欄が1つ・友達の欄より上・パネルの上のほう' % pg, n == 1 and 0 <= o[1] < o[2] and o[1] <= 6, o)
        top = p.evaluate("()=>{var e=document.getElementById('chkCrysTop'),r=document.getElementById('chkPan');return e.offsetTop/r.scrollHeight}")
        chk('A %s: パネル全体の前から1/4以内にある' % pg, top < 0.25, round(top, 2))
        jp = p.evaluate("()=>[].filter.call(document.querySelectorAll('#chkPan button'),function(b){return b.textContent.trim().indexOf('日本語の宣言を のこす')===0}).length")
        dr = p.evaluate("()=>[].filter.call(document.querySelectorAll('#chkPan button'),function(b){return b.textContent.indexOf('3日目の夢へ')===0}).length")
        chk('B/C %s: 「日本語の宣言を のこす」「3日目の夢へ」がそれぞれ1つだけ' % pg, jp == 1 and dr == 1, (jp, dr))
        if pg == 'nbo':
            chk('B nbo: 本体の欄(chkCrys)と聞き比べ(chkCrysCmp)が水晶の欄の中にある', p.evaluate("()=>!!document.querySelector('#chkCrysTop #chkCrys')&&!!document.querySelector('#chkCrysTop #chkCrysCmp')&&/水晶の聞き比べ/.test(document.getElementById('chkCrysCmp').innerText)"))
            chk('D nbo: 旧表示の語(試作・実験室)が画面に無い', p.evaluate("()=>!/\\(試作\\)|実験室/.test(document.getElementById('chkCrysTop').innerText)"))
        else:
            chk('C %s: ナイロビへ移る入口が3つ' % pg, p.evaluate("()=>document.querySelectorAll('#chkCrysGo button').length")==3)
        ov = p.evaluate("()=>{var e=document.getElementById('chkCrysTop'),r=document.getElementById('chkPan').getBoundingClientRect(),o=0;[].forEach.call(e.querySelectorAll('button'),function(b){var q=b.getBoundingClientRect();if(q.right>r.right+1||q.left<r.left-1)o++});return o}")
        chk('A %s: ボタンがパネルからはみ出さない' % pg, ov == 0, ov)
        p.context.close()
    # C: ほかの都市 → ナイロビへ移る
    for key, label in (('jp', '日本語の宣言を のこす'), ('dream', '3日目の夢へ')):
        p = page(url(base, 'rome', '?check=1')); openpanel(p)
        p.evaluate("(t)=>{[].find.call(document.querySelectorAll('#chkCrysGo button'),function(b){return b.textContent.indexOf(t)===0}).click()}", label)
        p.wait_for_timeout(3500)
        u = p.url
        chk('C rome→nbo(%s): ナイロビ(tour/)へ点検モードのまま移り、クエリは使ったら消える' % key, '/tour/' in u and '/rome/' not in u and 'check=1' in u and 'crys=' not in u, u.replace(base, ''))
        vis = p.evaluate("()=>[].map.call(document.querySelectorAll('body *'),function(e){return e.offsetParent&&e.children.length===0?e.textContent.trim():''}).filter(Boolean).join('|').slice(0,4000)")
        chk('C rome→nbo(%s): 着いた先で水晶の画面が開く(宣言の画面/3日目の夢の賢者)' % key, bool(re.search(r'宣言|16さい|Zzz|Sage|gift|水晶', vis)), vis[:120])
        p.context.close()
    # 聞き比べ
    p = page(url(base, 'rome', '?check=1')); openpanel(p)
    p.evaluate("()=>{[].find.call(document.querySelectorAll('#chkCrysGo button'),function(b){return b.textContent.indexOf('水晶の聞き比べ')===0}).click()}"); p.wait_for_timeout(3500)
    chk('C rome→nbo(cmp): ナイロビの点検パネルが開き、聞き比べの欄がある', p.evaluate("()=>!document.getElementById('chkPan').hidden&&!!document.getElementById('chkCrysCmp')"), p.url.replace(base, ''))
    p.context.close()
    # D: 通常モード
    for pg in ('nbo', 'rome'):
        p = page(url(base, pg, ''))
        chk('D %s: 通常モードに CHECK ボタンも水晶の入口も無い' % pg, p.evaluate("()=>!document.getElementById('chkBtn')&&!document.getElementById('chkCrysTop')&&!document.getElementById('chkCrysGo')"))
        p.context.close()
    br.close()
print('\nNG: %d' % len(bad)); sys.exit(1 if bad else 0)
