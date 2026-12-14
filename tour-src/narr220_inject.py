# -*- coding: utf-8 -*-
"""タスク220: タイトルの説明の声(narr220.js)を world/index.html の /*NARRV-BEGIN*/ と /*NARRV-END*/ の間に入れる。
build.py と恒常テスト(tests/test_task220.py)が同じ関数を使う。
中継の URL は build.py の relay_url() と同じ1か所(tour-src/relay-url.txt)。SDK の URL と SRI は voice.js の値をそのまま使う(新しい外部サービスは足さない)。"""
import json, os, re
HERE = os.path.dirname(os.path.abspath(__file__))
def _rd(n): return open(os.path.join(HERE, n), encoding='utf-8').read()
def sdk_consts():
    v = _rd('voice.js')
    u = re.search(r"^var SDK_URL='([^']+)';", v, re.M).group(1)
    s = re.search(r"^var SDK_SRI='([^']+)';", v, re.M).group(1)
    return u, s
def render(relay):
    u, s = sdk_consts()
    t = _rd('narr220.js')
    assert t.count("/*NV_RELAY*/''") == 1 and t.count("/*NV_SDK*/var SDK_URL='',SDK_SRI='';") == 1
    t = t.replace("/*NV_RELAY*/''", json.dumps(relay))
    t = t.replace("/*NV_SDK*/var SDK_URL='',SDK_SRI='';", 'var SDK_URL=%s,SDK_SRI=%s;' % (json.dumps(u), json.dumps(s)))
    return t
def inject(html, relay):
    i, j = html.index('/*NARRV-BEGIN*/'), html.index('/*NARRV-END*/')
    return html[:i] + '/*NARRV-BEGIN*/' + render(relay) + html[j:]
