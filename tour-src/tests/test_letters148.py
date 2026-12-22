# -*- coding: utf-8 -*-
"""タスク148: 友達からの手紙(letters.js)の動作確認。使い方: python3 tour-src/tests/test_letters148.py
 /letter は偽物(ブラウザ側で差し替え)。本物の Worker・AI の文は確認できない。
 ④ 生成→保存→読み返し(同じ本文・二度頼まない) / 失敗は何も起きず次回また頼む / 日本語混じりは捨てる
 ⑤ 通算3回失敗 → 友達の CHAT の一言(fb:1)を手紙として保存 / 事実の無い町(ドーハ)は最初から代替
 材料に日本語・個人情報が入らない / 通信は /letter だけ / 保存は kanpe-letters-v1 だけ(チェックモードでは chk1: 側へ分かれる)"""
import os, sys, re, json
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'flow025'))
from play import serve, ROOT
from playwright.sync_api import sync_playwright

bad = []
def chk(name, ok, val=''):
    print(('OK  ' if ok else 'NG  ') + name, val if val != '' else '')
    if not ok: bad.append(name)

GOOD = "Hello from Rovaniemi! I hope the trip is going well. The snow here is soft and quiet today, and I thought about our chat. Please say hello to the city for me. Your friend, Aino"
JP = re.compile(r'[぀-ヿ㐀-鿿＀-￯]')

def mk(br, base, friends, mode, seed=True):
    ctx = br.new_context(viewport={'width': 390, 'height': 780})
    reqs = []
    st = {'n': 0}
    def handler(route):
        req = route.request
        reqs.append({'method': req.method, 'url': req.url, 'body': req.post_data})
        if req.method == 'OPTIONS':
            route.fulfill(status=204, headers={'access-control-allow-origin': '*', 'access-control-allow-headers': '*', 'access-control-allow-methods': '*'}); return
        h = {'access-control-allow-origin': '*', 'content-type': 'application/json'}
        if mode == 'ok': route.fulfill(status=200, headers=h, body=json.dumps({'letter': GOOD, 'via': 'ai'}))
        elif mode == 'jp': route.fulfill(status=200, headers=h, body=json.dumps({'letter': GOOD + ' ありがとう', 'via': 'ai'}))
        elif mode == 'down': route.fulfill(status=502, headers=h, body='{}')
    ctx.route('**/letter', handler)
    ctx.on('requestfailed', lambda r: reqs.append({'method': 'FAILED', 'url': r.url, 'body': str(r.failure)}))   # 失敗の理由を NG の表示に出す(判定は変えない)
    ctx.route(re.compile(r'https://(?!127\.0\.0\.1)(?!kanpe-speech-relay).*'), lambda r: r.abort())
    if seed:
        ctx.add_init_script("try{if(!sessionStorage.getItem('__sd')){sessionStorage.setItem('__sd','1');localStorage.setItem('kanpe-friends-v1',%s);localStorage.setItem('kanpe-set-v1',JSON.stringify({v:1,vmode:'pick'}))}}catch(e){}" % json.dumps(json.dumps(friends)))
    return ctx, reqs

def load(ctx, base, city='athens', chkmode=False):
    p = ctx.new_page(); errs = []; p.on('pageerror', lambda e: errs.append(str(e)[:160]))
    p.goto(base + '/tour/%s/index.html%s' % (city, '?check=1' if chkmode else '')); p.wait_for_timeout(4200); p.errs = errs
    return p
def store(p): return json.loads(p.evaluate("()=>localStorage.getItem('kanpe-letters-v1')") or 'null')
def lreqs(reqs): return [r for r in reqs if r['method'] == 'POST' and r['url'].endswith('/letter')]

with sync_playwright() as pw:
    srv = serve(ROOT); base = 'http://127.0.0.1:%d' % srv.server_address[1]
    br = pw.chromium.launch(args=['--no-sandbox', '--autoplay-policy=no-user-gesture-required'])
    # ---- 友達に会っていない: 何も頼まない ----
    ctx, reqs = mk(br, base, {}, 'ok'); p = load(ctx, base)
    chk('L0 友達に会っていなければ /letter を頼まない・保存もしない', not lreqs(reqs) and store(p) in (None,) or (store(p) and not store(p)['list']), len(lreqs(reqs)))
    ctx.close()
    # ---- ④ 生成→保存→読み返し ----
    ctx, reqs = mk(br, base, {'met': {'rvn': 1}}, 'ok'); p = load(ctx, base)
    s = store(p); lr = lreqs(reqs)
    chk('L1 会った友達(ロヴァニエミ)の手紙が1回だけ頼まれ、保存される(gen=1・本文が保存・未渡し at=0・未読)', len(lr) == 1 and s and s['gen'].get('rvn') == 1 and len(s['list']) == 1 and s['list'][0]['text'] == GOOD and s['list'][0]['at'] == 0 and s['list'][0]['read'] == 0 and not s['list'][0].get('fb'), (len(lr), s, [r for r in reqs if r['method'] == 'FAILED'][:3]))
    body = json.loads(lr[0]['body']) if lr else {}
    chk('L2 材料: friend(name,city,persona)・facts(1〜2件)・actions・place だけ・日本語なし', set(body.keys()) == {'friend', 'facts', 'actions', 'place'} and 1 <= len(body['facts']) <= 2 and set(body['friend'].keys()) == {'name', 'city', 'persona'} and not JP.search(lr[0]['body']), lr[0]['body'][:300] if lr else '')
    chk('L2b 材料に個人情報・声・保存データそのものが入らない(actions は met/read/fu/seen/weak だけ)', set(body.get('actions', {}).keys()) <= {'met', 'read', 'fu', 'seen', 'weak'}, body.get('actions'))
    chk('L2c 送るのは /letter だけ(他の外部通信なし)', all(r['url'].endswith('/letter') or r['url'].startswith('http://127.0.0.1') or 'kanpe-speech-relay' in r['url'] for r in reqs), [r['url'] for r in reqs if not r['url'].startswith('http://127')][:5])
    ctx3, _r = mk(br, base, {'met': {'rvn': 1}}, 'ok', seed=False); p3 = load(ctx3, base, chkmode=True)
    chk('L2d チェックモード(?check=1)では通常の kanpe-letters-v1 を書かない・読まない', p3.evaluate("()=>Object.getPrototypeOf(localStorage).getItem.call(localStorage,'kanpe-letters-v1')") is None)
    ctx3.close()
    p.reload(); p.wait_for_timeout(4200)
    s2 = store(p); n2 = len(lreqs(reqs))
    chk('L3 ページを開き直しても二度頼まない・保存した本文がそのまま(正本)', n2 == 1 and s2['list'][0]['text'] == GOOD and len(s2['list']) == 1, (n2, s2))
    chk('L3b JSエラーなし', not p.errs, p.errs)
    ctx.close()
    # ---- 失敗: 何も起きず、次に開いたときまた頼む。日本語混じりは捨てる ----
    ctx, reqs = mk(br, base, {'met': {'rvn': 1}}, 'down'); p = load(ctx, base)
    s = store(p)
    chk('L4 失敗(502): 手紙は作られず・gen の印もつかず・try=1・エラー表示なし', s and not s['list'] and not s['gen'].get('rvn') and s['try'].get('rvn') == 1 and not re.search(r'エラー|error|失敗', p.evaluate("()=>document.body.innerText"), re.I), s)
    p.reload(); p.wait_for_timeout(4200); s = store(p)
    chk('L4b 次に開いたときまた頼む(try=2・まだ手紙なし)', len(lreqs(reqs)) == 2 and s['try'].get('rvn') == 2 and not s['list'], (len(lreqs(reqs)), s))
    # ⑤ 3回目の失敗で代替(fb:1)
    p.reload(); p.wait_for_timeout(4200); s = store(p)
    chk('L5 通算3回失敗 → 友達の一言(CHAT afterE)が短い手紙として保存される(fb:1・gen=1・日本語なし)', s and len(s['list']) == 1 and s['list'][0].get('fb') == 1 and s['gen'].get('rvn') == 1 and s['list'][0]['text'] and not JP.search(s['list'][0]['text']), s)
    n = len(lreqs(reqs)); p.reload(); p.wait_for_timeout(3500)
    chk('L5b 代替が入ったあとは頼まない', len(lreqs(reqs)) == n and store(p)['list'][0].get('fb') == 1)
    ctx.close()
    ctx, reqs = mk(br, base, {'met': {'rvn': 1}}, 'jp'); p = load(ctx, base); s = store(p)
    chk('L6 日本語混じりの応答は捨てる(手紙なし・try=1)', s and not s['list'] and s['try'].get('rvn') == 1, s)
    ctx.close()
    # ---- 事実の無い町(ドーハ)は最初から代替 ----
    ctx, reqs = mk(br, base, {'met': {'doh': 1}}, 'ok'); p = load(ctx, base, 'rovaniemi'); s = store(p)
    chk('L7 事実が1つも無いドーハの友達: /letter を頼まず、代替(fb:1)の手紙を保存', not lreqs(reqs) and s and len(s['list']) == 1 and s['list'][0].get('fb') == 1, (len(lreqs(reqs)), s))
    ctx.close()
    br.close()
print('\n%d 失敗' % len(bad)); sys.exit(1 if bad else 0)
