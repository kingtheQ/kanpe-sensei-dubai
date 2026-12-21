# -*- coding: utf-8 -*-
"""恒常テスト(ブラウザ不要): テストを回しても本物の声の中継(Cloudflare)へのリクエストが0回になる形を守る(2026-12-21)。
2026-12-21 未明、CI のブラウザのテストが本物の中継に /token を取りに行き、Cloudflare の1日10万回の枠を超えた。
(1) CI(tests.yml)は、テストの前に中継の名前を /etc/hosts で行き止まりにし、届いたらジョブを失敗にする
(2) 中継の名前は tour-src/relay-url.txt の1か所(CI はそこから読む)
(3) voiceToken() は取りに行っている最中のリクエストを1つにまとめる(同時に3回呼んでも中継へは1回・失敗のあとはまた取りに行ける)
(4) ページを開いた2秒後の先読み(warm)は、チェックモード(?check=1)ではしない。遊ぶ人のページでは今までどおり
使い方: python3 tour-src/tests/test_relay0_1221.py"""
import os, re, subprocess, sys, json
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SRC = os.path.join(ROOT, 'tour-src')
bad = []
def chk(name, ok, val=''):
    print(('OK  ' if ok else 'NG  ') + name, val if val != '' else '')
    if not ok: bad.append(name)

wf = open(os.path.join(ROOT, '.github', 'workflows', 'tests.yml'), encoding='utf-8').read()
i_hosts = wf.find('/etc/hosts'); i_run = wf.find('run_tests.py --shard')
chk('(1) CI で中継の名前を /etc/hosts で行き止まりにしてからテストを回す', 0 < i_hosts < i_run)
chk('(1) 中継に届いたらジョブを失敗にする(curl とブラウザの両方)', '中継に届いてしまう' in wf and "startswith('blocked')" in wf)
url = [l for l in open(os.path.join(SRC, 'relay-url.txt'), encoding='utf-8').read().splitlines() if l.strip() and not l.startswith('#')]
chk('(2) relay-url.txt に中継の URL が1つ', len(url) == 1 and url[0].startswith('https://'), url)
chk('(2) CI は relay-url.txt から中継の名前を読む', 'tour-src/relay-url.txt' in wf)

vs = open(os.path.join(SRC, 'voice.js'), encoding='utf-8').read()
m = re.search(r'var _vt=null,_sdkP=null;.*?\nfunction voiceSdk\(\)', vs, re.S)
chk('(3) voice.js に voiceToken がある', bool(m))
js = r'''
var calls=0,mode='ok';
global.window={};global.AbortController=AbortController;
var RELAY_URL='https://relay.invalid';
global.fetch=function(u){calls++;return new Promise(function(res,rej){setTimeout(function(){
  if(mode==='ok')res({ok:true,json:function(){return Promise.resolve({token:'t'+calls,region:'eastus',expiresInSec:600})}});
  else res({ok:false,status:500})},30)})};
''' + (m.group(0)[:-len('\nfunction voiceSdk()')] if m else '') + r'''
(async function(){
 var out={};
 var ps=[voiceToken(),voiceToken(),voiceToken()];
 var r=await Promise.all(ps);out.concurrent=calls;out.same=r[0]===r[1]&&r[1]===r[2];
 await voiceToken();out.cached=calls;
 _vt=null;mode='ng';
 var e=0;await Promise.all([voiceToken().catch(function(){e++}),voiceToken().catch(function(){e++})]);out.failCalls=calls;out.failErr=e;
 mode='ok';await voiceToken();out.retry=calls;
 console.log(JSON.stringify(out));
})();
'''
try:
    o = subprocess.run(['node', '-e', js], capture_output=True, text=True, timeout=30)
    res = json.loads(o.stdout.strip().splitlines()[-1])
except Exception as e:
    res = {'err': str(e)}
chk('(3) 同時に3回呼んでも中継へは1回・3つとも同じトークン', res.get('concurrent') == 1 and res.get('same') is True, res)
chk('(3) 有効なトークンがあるうちは中継へ行かない', res.get('cached') == 1, res)
chk('(3) 失敗も1回にまとまり、呼んだ全員に失敗が届く', res.get('failCalls') == 2 and res.get('failErr') == 2, res)
chk('(3) 失敗のあとは、また取りに行ける', res.get('retry') == 3, res)

az = open(os.path.join(SRC, 'azvoice.js'), encoding='utf-8').read()
w = [l for l in az.splitlines() if 'A.warm()' in l and 'setTimeout' in l]
chk('(4) ページを開いたあとの先読みは1か所', len(w) == 1, len(w))
chk('(4) チェックモード(?check=1)では先読みしない', bool(w) and 'check=1' in w[0] and w[0].strip().startswith('if(!'), w[:1])

print('\n%d 項目 NG' % len(bad) if bad else '\n全項目 OK')
sys.exit(1 if bad else 0)
