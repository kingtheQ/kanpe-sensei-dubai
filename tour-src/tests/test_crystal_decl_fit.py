# -*- coding: utf-8 -*-
"""日本語の宣言の画面が、スマホの画面に収まるかの恒常テスト(2026-12-16 キング指摘「下の枠が切れている」)。
使い方: python3 -I tour-src/tests/test_crystal_decl_fit.py   (Playwright と Chrome が無ければ SKIP して 0 で終わる)
実際のページ(tour/index.html?check=1)を開き、CRYS.chkGo('jp') → 「はい」で宣言の画面を出して、6つの画面の大きさ(320×568〜768×1024)で測る:
  A. 枠が、下の領域(#panel)と画面の中に収まっている(下が切れていない)。
  B. ボタンの行(声をのこす/あとにする)が画面の中に見えている。
  C. 5文のどれも、スクロールすれば全部読める(スクロールしても見えない文がない)。大きい画面ではスクロールなしで全部見える。
  D. 横にはみ出さない。
  E. ルルの説明が指定の文で、見出しに「水晶にあずける声(日本語)」が出ている(2026-12-21夜: 英語の宣言はもうしない)。
実マイク・実機の指の動きは見ない(実機で確認)。"""
import os, sys, json, functools, threading, http.server, shutil
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
bad = []
def chk(c, m, v=''):
    print(('OK  ' if c else 'NG  ') + m + ((' ' + str(v)) if v != '' else ''))
    if not c: bad.append(m)
try:
    from playwright.sync_api import sync_playwright
except Exception:
    print('SKIP Playwright が無い'); sys.exit(0)
chrome = shutil.which('google-chrome') or shutil.which('chromium') or shutil.which('chromium-browser')
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(Q, directory=ROOT))
threading.Thread(target=srv.serve_forever, daemon=True).start()
LU = '文章を、伝わるようにゆっくり声に出して読んでね。（声はこのスマホの中だけに記録されます）'
# 2026-12-23 キング「おすすめどおり」: 差しかえ口(window_data.CRYS_JP_TEXT・CRYS_LU)に確定の文が入っていれば、それが画面に出る
sys.path.insert(0, os.path.join(ROOT, 'tour-src')); sys.dont_write_bytecode = True
import window_data as WD
if WD.CRYS_LU: LU = WD.CRYS_LU
NJP = len(WD.CRYS_JP_TEXT) if WD.CRYS_JP_TEXT else 5
JS = """(()=>{const c=document.querySelector('.crys');if(!c)return {err:'no .crys'};const pn=document.getElementById('panel');
 const pr=pn.getBoundingClientRect(),cr=c.getBoundingClientRect(),bs=c.querySelector('.bs');const lis=[...c.querySelectorAll('ol.decl li')];
 function seen(li){const bt=bs.getBoundingClientRect().top;let ok=false;const max=Math.max(0,c.scrollHeight-c.clientHeight);
  for(let y=0;y<=max+40&&!ok;y+=20){c.scrollTop=Math.min(y,max);const r=li.getBoundingClientRect(),b=c.getBoundingClientRect();if(r.top>=b.top-1&&r.bottom<=bs.getBoundingClientRect().top+1)ok=true}
  c.scrollTop=0;return ok}
 const sh=lis.map(seen);const b0=bs.getBoundingClientRect();
 return {boxInPanel:cr.top>=pr.top-1&&cr.bottom<=pr.bottom+1,boxInView:cr.bottom<=innerHeight+1,btnInView:b0.bottom<=innerHeight+1&&b0.top>=0,
  seenAll:sh.every(x=>x),seen:sh,scrolls:c.scrollHeight>c.clientHeight+1,hscroll:c.scrollWidth>c.clientWidth+1,n:lis.length,
  lu:(document.getElementById('msg')||{}).textContent||'',h4:c.querySelector('h4').textContent}})()"""
with sync_playwright() as p:
    b = p.chromium.launch(executable_path=chrome, args=['--no-sandbox']) if chrome else p.chromium.launch(args=['--no-sandbox'])
    for (w, h) in [(320, 568), (360, 640), (360, 740), (390, 844), (412, 915), (768, 1024)]:
        pg = b.new_page(viewport={'width': w, 'height': h})
        pg.goto('http://127.0.0.1:%d/tour/index.html?check=1' % srv.server_address[1]); pg.wait_for_timeout(2000)
        pg.evaluate("CRYS.chkGo('jp')"); pg.wait_for_timeout(600)
        pg.evaluate("(()=>{const b=[...document.querySelectorAll('button')].find(x=>x.textContent==='はい');b&&b.click()})()"); pg.wait_for_timeout(700)
        r = pg.evaluate(JS); t = '%dx%d ' % (w, h)
        chk('err' not in r, t + '宣言の画面が出る', r.get('err', ''))
        if 'err' in r: pg.close(); continue
        chk(r['n'] == NJP, t + '水晶の日本語の文は %d 行' % NJP, r['n'])
        chk(r['boxInPanel'] and r['boxInView'], t + 'A 枠が画面・下の領域に収まる(下が切れない)')
        chk(r['btnInView'], t + 'B ボタンの行が画面に見えている')
        chk(r['seenAll'], t + 'C 文ぜんぶ、スクロールすれば読める', r['seen'])
        if w >= 412: chk(not r['scrolls'], t + 'C 大きい画面ではスクロールなしで全部見える')
        chk(not r['hscroll'], t + 'D 横にはみ出さない')
        chk(LU in r['lu'], t + 'E ルルの説明が指定の文')
        chk('日本語' in r['h4'] and '英語' not in r['h4'], t + 'E 見出しに 水晶にあずける声(日本語)', r['h4'])
        pg.close()
    b.close()
print('\n結果:', 'ぜんぶ OK' if not bad else 'NG %d件' % len(bad))
sys.exit(1 if bad else 0)
