# -*- coding: utf-8 -*-
"""タスク156 通しテストの共通部品(ヘッドレス Chromium)。ゲーム本体は変更しない。
- ページの中身(tour/ の HTML)は配信時にだけ、ゲームの状態を読む窓(window.__T)を足して返す(リポジトリのファイルは書き換えない)。既存テストと同じ方式。
- 外部への通信(Worker・CDN など)は既定で止めて記録する(手紙の本番 /letter を勝手に叩かないため)。
- マイクは使わない: 無声モード(kd_prefs_v1 の silent=1)＋音声認識なしのブラウザ(環境フォールバック)で、単語タップで進める。
- ブラウザ内蔵の読み上げ(speechSynthesis)はヘッドレスで終わりの合図が来ないため、すぐ終わる偽物に置きかえる(録音済みの声のファイルはそのまま本物を読み込む)。"""
import os, sys, json, time, threading, http.server, socketserver
from urllib.parse import urlparse
from playwright.sync_api import sync_playwright
sys.dont_write_bytecode = True
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))


class Q(socketserver.ThreadingMixIn, http.server.HTTPServer):
    daemon_threads = True


def serve(d=ROOT):
    class H(http.server.SimpleHTTPRequestHandler):
        def __init__(s, *a, **k): super().__init__(*a, directory=d, **k)
        def log_message(s, *a): pass
    srv = Q(('127.0.0.1', 0), H)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return srv


HOOK = "requestAnimationFrame(frame);\n})();"
EXPOSE = ("window.__T={get G(){return G},get save(){return save},get MODE(){try{return MODE}catch(e){return null}},"
          "get PLACES(){try{return PLACES}catch(e){return []}},get MODES(){try{return MODES}catch(e){return {}}},"
          "get PREF(){try{return PREF}catch(e){return null}},get DLG(){try{return DLG}catch(e){return {}}},"
          "lockedPlace:function(i){try{return lockedPlace(i)}catch(e){return null}},"
          "setMode:function(m){try{return setMode(m)}catch(e){return 'err:'+e}},"
          "vv:function(p){try{return vv(p)}catch(e){return p.v||[]}},"
          "get luHelp(){try{return luHelp}catch(e){return null}}};")

INIT = r"""
window.__errs=[];window.addEventListener('error',function(e){window.__errs.push(String(e.message))});
try{speechSynthesis.speak=function(u){(window.__tts=window.__tts||[]).push(u.text);setTimeout(function(){try{if(u.onstart)u.onstart({})}catch(e){}try{if(u.onend)u.onend({})}catch(e){}},8)};speechSynthesis.cancel=function(){}}catch(e){}
window.SpeechRecognition=undefined;window.webkitSpeechRecognition=undefined;
(function(){var P=HTMLMediaElement.prototype,op=P.play;window.__media=[];P.play=function(){try{window.__media.push({src:this.currentSrc||this.src||'',t:Date.now()})}catch(e){}return op.apply(this,arguments)}})();
"""
PREFS_SILENT = "try{if(!localStorage.getItem('kd_prefs_v1'))localStorage.setItem('kd_prefs_v1',JSON.stringify({bgm:70,beat:80,voice:100,rate:1,silent:1,big:0,pitch:1.6,mode:0}))}catch(e){}"


class Probe:
    """ページごとのエラー・読み込み失敗・外部通信の記録。cur() が返す場面IDに紐づける。"""
    def __init__(self, base, cur, allow_external=None, mock=None):
        self.base = base; self.cur = cur; self.allow = allow_external or (lambda u, m: False); self.mock = mock
        self.console = []; self.console_ext = []; self.pageerr = []; self.failed = []; self.external = []; self.media_ok = []

    def attach(self, ctx):
        ctx.route('**/*', self._route)
        ctx.on('page', self._page)

    def _page(self, p):
        p.on('console', lambda m: self._con(m, p))
        p.on('pageerror', lambda e: self.pageerr.append((self.cur(), str(e)[:300], p.url)))
        p.on('requestfailed', lambda r: self.failed.append((self.cur(), r.url, r.failure, r.resource_type)) if r.url.startswith(self.base) else None)
        p.on('response', self._resp)

    def _con(self, m, p):
        if m.type != 'error': return
        try: loc = (m.location or {}).get('url', '') or ''
        except Exception: loc = ''
        if loc and not loc.startswith(self.base) and not loc.startswith(('data:', 'blob:')):
            self.console_ext.append((self.cur(), m.text[:200], loc)); return   # 止めた外部通信の失敗(テスト側の都合)
        self.console.append((self.cur(), m.text[:300], loc or p.url))

    def _resp(self, r):
        try:
            if r.url.startswith(self.base):
                if r.status >= 400: self.failed.append((self.cur(), r.url, 'HTTP %d' % r.status, r.request.resource_type))
                elif r.request.resource_type == 'media' or r.url.split('?')[0].endswith(('.mp3', '.ogg', '.wav', '.m4a')):
                    self.media_ok.append((self.cur(), r.url))
        except Exception:
            pass

    def _route(self, route):
        req = route.request; u = req.url
        if not u.startswith(self.base):
            if u.startswith('data:') or u.startswith('blob:'):
                return route.continue_()
            mk = self.mock(u, req.method) if self.mock else None
            if mk is not None:   # 本番へ出さず、テスト側の作り物の応答を返す
                self.external.append((self.cur(), req.method, u, 'mock'))
                return route.fulfill(status=200, headers={'Content-Type': 'application/json', 'Access-Control-Allow-Origin': '*'}, body=mk)
            if self.allow(u, req.method):
                self.external.append((self.cur(), req.method, u, 'ALLOWED'))
                return route.continue_()
            self.external.append((self.cur(), req.method, u, 'blocked'))
            return route.abort()
        path = urlparse(u).path
        if req.resource_type == 'document' and path.startswith('/tour/'):
            r = route.fetch(); body = r.text()
            if HOOK in body:
                body = body.replace(HOOK, EXPOSE + HOOK, 1)
            return route.fulfill(response=r, body=body)
        return route.continue_()


def new_context(br, silent=True, extra_init=None):
    ctx = br.new_context(viewport={'width': 390, 'height': 780})
    ctx.add_init_script(INIT)
    if silent: ctx.add_init_script(PREFS_SILENT)
    for s in (extra_init or []): ctx.add_init_script(s)
    return ctx


def launch(pw):
    return pw.chromium.launch(args=['--no-sandbox', '--autoplay-policy=no-user-gesture-required'])
