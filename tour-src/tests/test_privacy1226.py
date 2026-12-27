# -*- coding: utf-8 -*-
"""2026-12-26 プライバシーポリシーのページと、ゲームの中の入口の恒常テスト。使い方: python3 tour-src/tests/test_privacy1226.py [写真を置くフォルダ]
  P ページの文が、キングが読んでOKした正本(tour-src/privacy1226/policy.md)と1文字も違わない・下書きの印が残っていない・題名・検索をはじかない・外の部品なし・記録にさわらない
  L 入口が、せっていのいちばん下と同意の1枚の下にあり、15のページのどこからでも本当のページを指す / 同意の1枚は、開いても選ぶ途中のまま
  V 390×844 と 320×538 で横にはみ出さない・「ゲームに もどる」が44px以上で、戻れる"""
import hashlib, os, re, sys, threading, http.server, socketserver
sys.dont_write_bytecode = True
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); sys.path.insert(0, os.path.join(ROOT, 'tour-src', 'privacy1226'))
bad = []; cnt = [0]
def chk(n, ok, v=''):
    cnt[0] += 1; print(('OK  ' if ok else 'NG  ') + n, '' if ok else v, flush=True)
    if not ok: bad.append(n)
def rd(p): return open(os.path.join(ROOT, p), encoding='utf-8').read()
OUT = sys.argv[1] if len(sys.argv) > 1 else None
if OUT: os.makedirs(OUT, exist_ok=True)
CITIES = ['doha', 'rovaniemi', 'athens', 'rome', 'zurich', 'frankfurt', 'london', 'lisbon', 'newyork', 'honolulu', 'sydney', 'singapore', 'bangkok']
import gen
md, h = rd('tour-src/privacy1226/policy.md'), rd('privacy/index.html')
OKED = '04356e8d04fffaf37c7f933128ef8c95d1ed1e4893c8565176c844978a0acf2e'   # キングが読んだ全文(最終更新日の行をのぞく)の指紋。文を変えるときは、先にキングに全文を見せる
chk('P1 正本は、キングがOKした全文のまま(最終更新日の行をのぞく)', hashlib.sha256('\n'.join(md.split('\n')[1:]).encode()).hexdigest() == OKED)
chk('P2 最終更新日に日付が入っている', re.match(r'最終更新日：20\d\d年\d{1,2}月\d{1,2}日$', md.split('\n')[0]), md.split('\n')[0])
chk('P3 ページは正本から作ったものと同じ', gen.PAGE.replace('/*BODY*/', gen.body(md)) == h)
chk('P4 下書きの印・空欄・仮の言葉が無い', not re.search(r'【|全文案|未確認|下書き|v6|公開する日', h))
chk('P5 題名に「プライバシーポリシー」・検索をはじかない・外の部品を読まない・記録にさわらない', '<title>空港えいご物語 プライバシーポリシー</title>' in h and 'noindex' not in h and not re.search(r'(?:src|href)="https?:|localStorage|sessionStorage|fetch\(', h))
chk('P6 見出しが14(1〜13 と 4の2)', len(re.findall(r'<h2>', h)) == 14, len(re.findall(r'<h2>', h)))
class Q(socketserver.ThreadingMixIn, http.server.HTTPServer): daemon_threads = True
class H(http.server.SimpleHTTPRequestHandler):
    def __init__(s, *a, **k): super().__init__(*a, directory=ROOT, **k)
    def log_message(s, *a): pass
srv = Q(('127.0.0.1', 0), H); threading.Thread(target=srv.serve_forever, daemon=True).start(); base = 'http://127.0.0.1:%d' % srv.server_address[1]
from playwright.sync_api import sync_playwright
HOOK = 'requestAnimationFrame(frame);\n})();'
def hooked(r):
    x = r.fetch(); t = x.text(); j = t.rindex(HOOK); r.fulfill(response=x, body=t[:j] + 'window.__P={close:closeSettings,card:consentCard};' + t[j:])
def norm(t): return re.sub(r'\s+', '', t)
WANT = norm('空港えいご物語 プライバシーポリシー' + re.sub(r'^(- |## )', '', md, flags=re.M).replace('**', ''))
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    def page(w, h_, scale=1):
        c = br.new_context(viewport={'width': w, 'height': h_}, device_scale_factor=scale); p = c.new_page(); p.errs = []; p.on('pageerror', lambda e: p.errs.append(str(e)[:200]))
        c.route(re.compile(r'https?://(?!127\.0\.0\.1).*'), lambda r: r.continue_() if OUT and 'fonts.g' in r.request.url else r.abort()); return p
    def shot(p, n):
        if OUT: p.wait_for_timeout(300); p.screenshot(path=os.path.join(OUT, n + '.png'))
    for w, hh in [(390, 844), (320, 538)]:
        p = page(w, hh, 2 if OUT else 1); p.goto(base + '/privacy/'); r = p.evaluate("()=>{var b=document.getElementById('back').getBoundingClientRect();return {o:document.documentElement.scrollWidth-innerWidth,bh:b.height,fs:parseFloat(getComputedStyle(document.querySelector('p')).fontSize)}}")
        chk('V1 %d×%d: 横にはみ出さない・字は16px・もどるは44px以上' % (w, hh), r['o'] <= 0 and r['fs'] >= 16 and r['bh'] >= 44, r)
        got = norm(p.evaluate("()=>document.querySelector('main').innerText")); chk('P7 %d×%d: 画面に出る文が、正本と1文字も違わない' % (w, hh), got == WANT + norm('ゲームに もどる'), (len(got), len(WANT)))
        if w == 390:
            shot(p, 'privacy-top'); p.evaluate("()=>scrollTo(0,document.body.scrollHeight)"); shot(p, 'privacy-bottom')
            p.goto(base + '/world/index.html'); p.evaluate("()=>{location.href='../privacy/'}"); p.wait_for_url('**/privacy/'); p.click('#back'); p.wait_for_url('**/world/index.html', timeout=5000); chk('V2 同じタブで来たときは、前の画面へ戻る', True)
        chk('V3 %d×%d: JSエラーなし' % (w, hh), not p.errs, p.errs); p.context.close()
    LINK = "()=>{var a=document.querySelector('#setView .pvln a'),v=document.getElementById('setView');a.scrollIntoView({block:'end'});var r=a.getBoundingClientRect(),all=[].slice.call(v.querySelectorAll('a,button,p,section'));return {t:a.textContent,u:a.href,tg:a.target,h:r.height,last:all[all.length-1]===a,o:v.scrollWidth-v.clientWidth}}"
    for c in [''] + CITIES:
        p = page(390, 844, 2 if OUT and c == 'athens' else 1); p.route(re.compile(r'.*/tour/(\w+/)?index\.html.*'), hooked); p.goto('%s/tour/%sindex.html?check=1' % (base, c + '/' if c else '')); p.wait_for_function("()=>typeof OM198!=='undefined'&&document.querySelectorAll('#omap .om-spot').length", timeout=30000); p.wait_for_timeout(500)
        p.click('#mapView .setbtn:not(.wb)', timeout=8000); p.wait_for_selector('#setView:not([hidden])'); r = p.evaluate(LINK)
        chk('L1 %s: せっていのいちばん下に入口・本当のページを指す・44px以上' % (c or 'nairobi'), r['t'] == 'プライバシーポリシー' and r['u'] == base + '/privacy/' and r['tg'] == '_blank' and r['last'] and r['h'] >= 44 and r['o'] <= 0, r)
        if c == 'athens': shot(p, 'settings-link')
        if c in ('', 'athens'):
            p.evaluate("()=>{__P.close();__P.card(function(){window.__dn=1},{host:document.body})}"); n = p.evaluate("()=>{var c=document.querySelector('.cs1224 .vcons'),a=c.querySelector('.pvln a');a.scrollIntoView({block:'end'});return {t:c.lastElementChild.textContent,u:a.href,h:a.getBoundingClientRect().height,b:c.querySelectorAll('button').length,o:c.scrollWidth-c.clientWidth}}")
            chk('L2 %s: 同意の1枚の下に「くわしく：プライバシーポリシー」' % (c or 'nairobi'), n == {'t': 'くわしく：プライバシーポリシー', 'u': base + '/privacy/', 'h': n['h'], 'b': 2, 'o': 0} and n['h'] >= 44, n)
            if c: shot(p, 'consent-link')
            with p.context.expect_page() as np: p.click('.cs1224 .pvln a')
            q = np.value; q.wait_for_load_state(); chk('L3 %s: 別のタブで開き、同意の1枚は選ぶ途中のまま' % (c or 'nairobi'), q.title() == '空港えいご物語 プライバシーポリシー' and p.evaluate("()=>document.querySelectorAll('.cs1224').length===1&&!window.__dn"))
            q.evaluate("()=>{setTimeout(function(){document.getElementById('back').click()},60)}"); p.wait_for_timeout(900); chk('L4 %s: 「ゲームに もどる」で、別のタブが閉じる(閉じられないときは さいしょの画面)' % (c or 'nairobi'), q.is_closed() or '/world/' in q.url, q.url if not q.is_closed() else ''); print('   閉じた:', q.is_closed())
        chk('L5 %s: JSエラーなし' % (c or 'nairobi'), not p.errs, p.errs); p.context.close()
    br.close()
print('\n%d / %d 件 OK' % (cnt[0] - len(bad), cnt[0])); sys.exit(1 if bad else 0)
