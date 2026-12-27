#!/usr/bin/env python3
"""src.html に部品・絵・声を入れて index.html(1ファイル)を作る。使い方: python3 -B tools/build.py"""
import base64, json, os, re, subprocess
L = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); A = os.path.join(L, '..', '..', 'tour', 'assets', 'art')
rd = lambda p: open(os.path.join(L, p), encoding='utf-8').read()
b64 = lambda p, m: 'data:%s;base64,%s' % (m, base64.b64encode(open(p, 'rb').read()).decode())
J = lambda x: json.dumps(x, ensure_ascii=False, separators=(',', ':')).replace('<', '\\u003c')
day = json.loads(subprocess.run(['node', os.path.join(L, 'tools', 'make_day.js')], capture_output=True, check=True, text=True).stdout)
ipac = json.loads(re.search(r'var IPAC=(\{.*?\});', open(os.path.join(L, '../../dubai/index.html'), encoding='utf-8').read())[1])
extra = dict(them='/ðem/', there='/ðer/', then='/ðen/', dare='/der/', den='/den/', zen='/zen/', dam='/dæm/', damn='/dæm/', led='/led/', red='/red/')   # them・there・then はゲームの単語表(tour/)と同じ記号
need = {re.sub(r"[^a-z']", '', w.lower()) for r in day for w in (r['tg'] + ' ' + r['hd']).split()}
ipa = {w: (extra.get(w) or ipac[w]) for w in sorted(need) if w in extra or w in ipac}
names = {w: 1 for w in ('lapland', 'msheireb', 'nairobi', 'souq', 'waqif', 'doha')}
aud = {f[:-4]: b64(os.path.join(L, 'audio', f), 'audio/mpeg') for f in sorted(os.listdir(os.path.join(L, 'audio'))) if f.endswith('.mp3')}
h = rd('src.html')
for k, v in dict(MOUTH=rd('mouth.js').replace("if(typeof module!=='undefined')module.exports=MOUTH;", ''), PICK=rd('pick.js').replace("if(typeof module!=='undefined')module.exports=PICK;", ''),
                 LINES=J(json.loads(rd('lines.json'))), AUDIO=J(aud), TIMES=rd('audio/times.json'), DAY=J(day), IPA=J(ipa), NAMES=J(names), SAGE=b64(os.path.join(A, 'npc/hall-sage.png'), 'image/png'), MIC=b64(os.path.join(A, 'mic-large-v1.png'), 'image/png'),
                 BG=b64(os.path.join(A, 'sage-dream-bg-portrait-v1.webp'), 'image/webp'), FLAME=b64(os.path.join(A, 'sage-dream-flame-v1.png'), 'image/png'), GLOBE=b64(os.path.join(A, 'sage-dream-globe-v1.png'), 'image/png')).items():
    assert h.count('__%s__' % k) == 1, k; h = h.replace('__%s__' % k, v)
open(os.path.join(L, 'index.html'), 'w', encoding='utf-8').write(h)
js = re.search(r'<script>(.*)</script>', h, re.S)[1]; open('/tmp/sv.js', 'w', encoding='utf-8').write(js); subprocess.run(['node', '--check', '/tmp/sv.js'], check=True)
txt = re.sub(r'data:[^"\']+', '', h); bad = [w for w in ('復習', 'テスト', '測定', 'レッスン') if w in txt]; assert not bad, bad
print('index.html', len(h) // 1024, 'KB')
