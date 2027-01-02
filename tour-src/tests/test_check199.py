# -*- coding: utf-8 -*-
"""タスク199(チェックモードを常に最新にする)の恒常テスト(ヘッドレス)。使い方: python3 -I tour-src/tests/test_check199.py
(1) 全リンク: 点検パネルの <a> 全部(全都市の移動・前の都市/次の都市・通常モードで開く)が、ファイルとして存在し開ける(リンク切れゼロ)。
    前の都市/次の都市は、パネルの都市インデックスの並びの隣と一致(手書きの隣り合わせはない)。移った先は点検モード・1枚地図(OM198)で開く
(2) 全インデックス・変更点チェックの「開く」を全部押して、「開けませんでした」が出ない(どのページも)
(3) ヘルプの「残り○回」「のこり」「つかいきった」「ふっかつ」「強化合宿おわり」「強化合宿へ」が、チェックモード(画面・点検パネル・場面・ヘルプを押した後)にも、全ページのソースにも存在しない。
    ヘルプは通常プレイと同じ「ヘルプ」ボタンで、押しても save.help は動かない
(4) カールおじさんのテスト入口(カール 1〜4回目・次の移動で出す)が、全14ページの点検パネルの上のほう(都市インデックスのすぐ下・変更点チェックより上)にある。都市ページで押すと遭遇が始まる
(5) 点検パネルと地図に「合宿」を含む表示は、必ず「旧デモ」と明示されている。ヘルプの回数・強化合宿の語は通常と同じ(出さない)
(6) セーブ分離: 点検の記録は chk1: だけ。通常のセーブ(見本)は読みも書きも消しもしない
マイク・実際の声は確認できない(偽物)。"""
import os, re, sys, json, posixpath, urllib.parse
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'flow025'))
from play import serve, INIT, ROOT
from playwright.sync_api import sync_playwright

CITIES = 'doha rovaniemi athens rome zurich frankfurt honolulu sydney singapore newyork lisbon london bangkok'.split()
PAGES = ['tour/'] + ['tour/%s/' % c for c in CITIES]
bad = []
def chk(name, ok, val=''):
    print(('OK  ' if ok else 'NG  ') + name, val if val != '' else '')
    if not ok: bad.append(name)
def rd(rel): return open(os.path.join(ROOT, rel), encoding='utf-8').read()

# ---------- (3) ソースに旧表示が無い ----------
OLD = ['ヘルプ\\u3000残り', 'ヘルプ のこり', 'つかいきった', '強化合宿おわり', '強化合宿へ(ヘルプが', 'ヘルプが \'+HELPMAX', "'強化合宿 ・ ", "'強化合宿 ① "]
for pg in PAGES + ['tour/ending/']:
    t = rd(pg + 'index.html')
    hit = [o for o in OLD if o in t]
    chk('3a %s: ソースにヘルプの回数・使い切り・強化合宿の旧語彙がない' % pg, not hit, hit)
ck = rd('tour-src/check.js')
chk('1a check.js: 手書きの隣りの都市(OTHER_HREF)・CHKX が無い', 'OTHER_HREF' not in ck and 'CHKX' not in ck)
bp = rd('tour-src/build.py')
chk('1b build.py: 手書きの隣りの都市の差しこみ(__OTHER_HREF__・CHKX)が無い', '__OTHER_HREF__' not in bp and '/*CHKX*/' not in bp)

# ---------- (1f) 都市インデックスの並び = 旅の順(スター券の正本ルート trip.js の LEGS.star) ----------
_tj = rd('tour-src/trip.js')
_star = re.search(r"star:\[(\[\[.*?\]\])\]\};", _tj, re.S) or re.search(r"star:(\[\[.*?\]\]\])", _tj, re.S)
_codes = re.findall(r"\['([A-Z]{3})','([A-Z]{3})','[^']*',\d+\]", _tj[_tj.index('star:[['):])
_ids = dict(re.findall(r"([A-Z]{3}):\{id:'([a-z]+)'", _tj)); _ids['HND'] = 'nbo'; _ids['NBO'] = 'nbo'
_seq = []
for _a, _b in _codes:
    for _c in (_a, _b):
        _i = _ids.get(_c)
        if _i and (not _seq or _seq[-1] != _i): _seq.append(_i)
_seq = [i for n, i in enumerate(_seq) if (i == 'nbo' or i in CITIES) and i not in _seq[:n]]   # 最初に出た順・帰りの羽田(nbo のページ)と乗り継ぎだけの都市(オークランド)は数えない   # 乗り継ぎだけの都市(オークランド)はページがない
_t = rd('tour/index.html'); _m = re.search(r'var CIDX=(\{.*?\});var CIDXCNT', _t, re.S)
_order = [c['id'] for c in json.loads(_m.group(1))['cities']]
chk('1f 全都市インデックスの並びが旅の順(スター券 LEGS.star: %s)と一致' % ' → '.join(_seq), _order == _seq, (_order, _seq))

HOOK = "requestAnimationFrame(frame);\n})();"
EXPOSE = "window.__T={G:G,save:save,showCue:showCue};"
def hooked(route):
    r = route.fetch(); body = r.text(); assert HOOK in body
    route.fulfill(response=r, body=body.replace(HOOK, EXPOSE + HOOK, 1))
SEED = ("if(!localStorage.getItem('__seeded')){localStorage.setItem('__seeded','1');"
        "localStorage.setItem('kanpe-tour-save-v1',JSON.stringify({seen:{nbo_immig1:1},ticket:'star',gold:1,help:3}));"
        "localStorage.setItem('kanpe-trip-v1','SENTINEL_TRIP');localStorage.setItem('kanpe-set-v1',JSON.stringify({v:1,vmode:'pick'}))}")
def real_state(q):
    return q.evaluate("()=>{var o={};for(var i=0;i<localStorage.length;i++){var k=localStorage.key(i);if(k.indexOf('chk1:')!==0)o[k]=localStorage.getItem(k)}return o}")
OLDRE = re.compile(r'(残り|のこり)\s*\d|つかいきった|ふっかつ|強化合宿(おわり|へ)')

srv = serve(ROOT); base = 'http://127.0.0.1:%d' % srv.server_address[1]
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox', '--autoplay-policy=no-user-gesture-required'])
    ctx = br.new_context(viewport={'width': 390, 'height': 800}); ctx.add_init_script(INIT); ctx.add_init_script(SEED)
    static = ctx.new_page(); static.goto(base + '/README.md')   # スクリプトなしの静的ページ(通常のセーブを読む用)
    real0 = real_state(static)
    for pg in PAGES:
        q = ctx.new_page(); q.errs = []; q.on('pageerror', lambda e, q=q: q.errs.append(str(e)[:160]))
        q.route(re.compile(r'/index\.html'), hooked)
        q.goto(base + '/' + pg + '?check=1'); q.wait_for_timeout(1300)
        q.evaluate("()=>document.getElementById('chkBtn').click()"); q.wait_for_timeout(250)
        info = q.evaluate("""()=>{var pan=document.getElementById('chkPan'),cix=pan.querySelector('.cix');
          var cs=[].map.call(cix.querySelectorAll('.cs a.b'),function(a){return a.getAttribute('href')});
          var cur=cix.querySelector('.cs span.cur');
          var all=[].map.call(pan.querySelectorAll('a'),function(a){return {h:a.getAttribute('href'),t:a.textContent}});
          var carl=pan.querySelector('#chkCarl'),c149=pan.querySelector('.c149');
          var cb=[].filter.call(pan.querySelectorAll('button'),function(b){return /^カール /.test(b.textContent)||b.textContent==='次の移動で出す'}).map(function(b){return b.textContent});
          return {cs:cs,cur:cur?cur.textContent:'',all:all,carlFirst:!!carl&&!!c149&&!!(carl.compareDocumentPosition(cix)&Node.DOCUMENT_POSITION_PRECEDING)&&!!(carl.compareDocumentPosition(c149)&Node.DOCUMENT_POSITION_FOLLOWING),cb:cb,
                  text:pan.innerText,nidx:cix.querySelectorAll('.rw button').length}}""")
        # (1) リンク: 全部存在する
        miss = []
        for a in info['all']:
            h = a['h']
            if h.startswith('/'): path = h
            else:
                u = urllib.parse.urlparse(h); path = posixpath.normpath(posixpath.join('/' + pg, u.path))
            fp = os.path.join(ROOT, path.lstrip('/'))
            if os.path.isdir(fp): fp = os.path.join(fp, 'index.html')
            if not os.path.exists(fp): miss.append(h)
        chk('1c %s: パネルのリンク %d本が全部ファイルとして存在する' % (pg, len(info['all'])), not miss and len(info['all']) >= 15, miss)
        # 前/次: インデックスの並び(今いる都市を含む)の隣
        prevnext = [a for a in info['all'] if re.match(r'(前|次)の都市', a['t'])]
        order = []   # 都市ID の並び: インデックスの href と「いま」の位置から作る
        ids = [re.sub(r'^(\.\./|\./)', '', h.split('?')[0]).strip('/') or 'nbo' for h in info['cs']]
        for h in info['cs']:
            pass
        here = 'nbo' if pg == 'tour/' else pg.split('/')[1]
        # インデックスは「いま」を span.cur にして並べる(順序はそのまま)。span の位置を知るため、DOM から並びを取り直す
        seq = q.evaluate("()=>[].map.call(document.querySelectorAll('#chkPan .cix .cs > *'),function(e){return e.tagName==='A'?(e.getAttribute('href').replace(/\\?.*/,'').replace(/^(\\.\\.\\/|\\.\\/)/,'').replace(/\\/$/,'')||'nbo'):'@cur'})")
        seq = [here if s == '@cur' else s for s in seq]
        i = seq.index(here)
        want = []
        if i > 0: want.append(('前の都市', seq[i - 1]))
        if i < len(seq) - 1: want.append(('次の都市', seq[i + 1]))
        got = []
        for a in prevnext:
            tgt = re.sub(r'^(\.\./|\./)', '', a['h'].split('?')[0]).strip('/') or 'nbo'
            got.append((a['t'].split(':')[0], tgt))
        chk('1d %s: 前の都市/次の都市がインデックスの並びの隣と一致 %s' % (pg, want), got == want, got)
        # (4) カールの入口
        chk('4a %s: カールの入口(カール 1〜4回目+次の移動で出す)が点検パネルにあり、都市インデックスのすぐ下・変更点チェックより上にある' % pg,
            info['cb'] == ['カール 1回目', 'カール 2回目', 'カール 3回目', 'カール 4回目', '次の移動で出す'] and info['carlFirst'], info['cb'])
        # (3)(5) 画面の文字
        chk('3b %s: 点検パネルに「残り○回」等の旧表示が無い' % pg, not OLDRE.search(info['text']), OLDRE.findall(info['text'])[:3])
        gl = [l for l in info['text'].split('\n') if '合宿' in l]
        chk('5a %s: 点検パネルの「合宿」を含む表示は全部「旧デモ」と明示(%d行)' % (pg, len(gl)), all('旧デモ' in l for l in gl), [l for l in gl if '旧デモ' not in l][:3])
        mp = q.evaluate("()=>{var b=document.getElementById('boothBtn');return b&&!b.hidden?b.textContent:''}")
        chk('5b %s: 地図の「強化合宿」ボタンは出るなら「旧デモ」つき' % pg, (mp == '') or ('旧デモ' in mp), mp)
        # 1枚地図(198)で開く
        chk('1e %s: 点検モードで開き、都市の1枚地図(OM198)が出ている・JSエラー0' % pg, q.evaluate("()=>!!document.querySelector('#map svg')&&window.__CHK===true") and not q.errs, q.errs[:2])
        # (2) 全インデックスの「開く」
        fails = []; n = info['nidx']
        for k in range(n):
            r = q.evaluate("""(k)=>{var pan=document.getElementById('chkPan');if(pan.hidden)document.getElementById('chkBtn').click();
              var b=pan.querySelectorAll('.cix .rw button')[k];var v=b.closest('.rw').dataset.v;
              [].forEach.call(pan.querySelectorAll('p.pd'),function(e){e.remove()});b.click();return {v:v,bad:!document.getElementById('chkPan').hidden}}""", k)
            q.wait_for_timeout(40)
            if r['bad']: fails.append(r['v'])
        chk('2a %s: 全インデックス %d場面の「開く」が全部開く' % (pg, n), not fails and n >= 14, fails[:6])
        # 変更点チェックの「ここで開く」
        q.evaluate("()=>{var pan=document.getElementById('chkPan');if(pan.hidden)document.getElementById('chkBtn').click()}")
        nl = q.evaluate("()=>[].filter.call(document.querySelectorAll('#chkPan .c149 .rw button'),function(b){return b.textContent==='ここで開く'}).length")
        f2 = []
        for k in range(nl):
            r = q.evaluate("""(k)=>{var pan=document.getElementById('chkPan');if(pan.hidden)document.getElementById('chkBtn').click();
              var bs=[].filter.call(pan.querySelectorAll('.c149 .rw button'),function(b){return b.textContent==='ここで開く'});var b=bs[k];var v=b.closest('.rw').querySelector('.pn').textContent;
              [].forEach.call(pan.querySelectorAll('p.pd'),function(e){e.remove()});b.click();return {v:v,bad:!document.getElementById('chkPan').hidden}}""", k)
            q.wait_for_timeout(40)
            if r['bad']: f2.append(r['v'][:40])
        chk('2b %s: 変更点チェックの「ここで開く」%d件が全部開く' % (pg, nl), not f2, f2[:6])
        q.close()

    # ---------- (3) 実際の場面: ヘルプは回数なし(ナイロビ・都市の2ページ) ----------
    for pg in ['tour/', 'tour/rome/']:
        q = ctx.new_page(); q.errs = []; q.on('pageerror', lambda e, q=q: q.errs.append(str(e)[:160]))
        q.route(re.compile(r'/index\.html'), hooked)
        q.goto(base + '/' + pg + 'index.html?check=1'); q.wait_for_timeout(1300)
        q.evaluate("()=>document.getElementById('chkBtn').click()"); q.wait_for_timeout(150)
        vid = q.evaluate("()=>document.querySelector('#chkPan .cix .rw[data-k=\"s\"]').dataset.v")
        q.evaluate("(v)=>{[].filter.call(document.querySelectorAll('#chkPan button'),function(b){return b.textContent===v})[0].click()}", vid); q.wait_for_timeout(800)
        q.evaluate("()=>{window.__nomic=1}")
        try: q.click('.btn.go', timeout=3000)
        except Exception: pass
        for _ in range(300):
            if q.evaluate("()=>window.__T&&__T.G.phase") == 'cue': break
            q.wait_for_timeout(40)
        q.wait_for_timeout(300)
        HLP = 'ヘルプ' if pg == 'tour/' else 'Help'   # 2027-01-02: ドーハから先の町はボタンも英語
        h0 = q.evaluate("()=>__T.save.help")
        b = q.evaluate("()=>{var b=document.querySelector('#panel .btn.help');return b?{t:b.textContent,camp:b.classList.contains('camp')}:null}")
        chk('3c %s: 場面のヘルプは「ヘルプ」だけ(回数なし・強化合宿へ にならない)・scene=%s' % (pg, vid), b and b['t'] == HLP and not b['camp'], b)
        q.evaluate("()=>__T.save.help=0;")   # 旧仕様なら「強化合宿へ」になる状態にしても、ヘルプのまま
        q.evaluate("()=>__T.showCue()"); q.wait_for_timeout(250)
        b2 = q.evaluate("()=>{var b=document.querySelector('#panel .btn.help');return b?{t:b.textContent,camp:b.classList.contains('camp')}:null}")
        chk('3d %s: 旧仕様の「使い切り」状態(save.help=0)でも「ヘルプ」のまま' % pg, b2 and b2['t'] == HLP and not b2['camp'], b2)
        q.evaluate("()=>{__T.save.help=%s}" % h0)
        q.evaluate("()=>document.querySelector('#panel .btn.help').click()"); q.wait_for_timeout(60)
        stat = q.evaluate("()=>{var s=document.querySelector('#panel .stat');return s?s.textContent:''}")
        hb = q.evaluate("()=>{var b=document.querySelector('#panel .btn.help');return b?b.textContent:null}")
        h1 = q.evaluate("()=>__T.save.help")
        body = q.evaluate("()=>document.body.innerText")
        chk('3e %s: ヘルプを押したあとも回数の表示なし(状態文=%r・ボタン=%r)・save.help は動かない(%s→%s)・画面全体に旧表示なし' % (pg, stat, hb, h0, h1),
            stat in ('', 'るるが かわりに いうよ') and hb in (None, HLP) and h1 == h0 and not OLDRE.search(body), OLDRE.findall(body)[:3])
        chk('3f %s: エラーなし' % pg, not q.errs, q.errs[:2])
        q.close()

    # ---------- (4) 都市ページでカールのテスト入口を押すと遭遇が始まる ----------
    for pg in ['tour/rome/', 'tour/bangkok/']:
        q = ctx.new_page(); q.errs = []; q.on('pageerror', lambda e, q=q: q.errs.append(str(e)[:160]))
        q.goto(base + '/' + pg + '?check=1'); q.wait_for_timeout(1300)
        q.evaluate("()=>document.getElementById('chkBtn').click()"); q.wait_for_timeout(150)
        q.evaluate("()=>{[].filter.call(document.querySelectorAll('#chkPan button'),function(b){return b.textContent==='カール 1回目'})[0].click()}")
        ok = False
        for _ in range(100):
            if q.evaluate("()=>!!document.getElementById('carlEnc')"): ok = True; break
            q.wait_for_timeout(100)
        chk('4b %s: 点検パネルの「カール 1回目」で、遭遇(#carlEnc)が始まる・エラーなし' % pg, ok and not q.errs, q.errs[:2])
        q.close()

    # ---------- (6) セーブ分離 ----------
    q = ctx.new_page(); q.goto(base + '/tour/?check=1'); q.wait_for_timeout(1000)
    chk('6a 点検モードの記録は chk1: の専用キー(通常のセーブの見本は変わらない)', real_state(static) == real0, [(k, real_state(static).get(k), real0.get(k)) for k in set(real_state(static)) | set(real0) if real_state(static).get(k) != real0.get(k)][:3])
    br.close()

print('\nNG %d件' % len(bad) if bad else '\n全部OK')
sys.exit(1 if bad else 0)
