# 聞き比べページ(lab/tts-compare/index.html)と音声(audio/)を作る。使い方: python3 build_page.py <リポジトリのルート>
import json, os, re, shutil, sys
root = sys.argv[1]; out = os.path.join(root, 'lab', 'tts-compare'); here = os.path.dirname(os.path.abspath(__file__))
NAMES = {'kokoro1': ('Kokoro v1.0', 'Apache-2.0'), 'kokoro019': ('Kokoro v0.19', 'Apache-2.0'),
         'piper_vctk': ('Piper（VCTK 109人）', '音声データ CC BY 4.0／Lessac由来の懸念'),
         'piper_libritts': ('Piper（LibriTTS-R 904人）', '音声データ CC BY 4.0／Lessac由来の懸念'),
         'supertonic': ('Supertonic 3', 'OpenRAIL-M'), 'kitten': ('Kitten nano', 'Apache-2.0'), 'pocket': ('Pocket TTS', 'CC BY 4.0（表示必須）')}
lines = json.load(open(os.path.join(here, 'lines.json'))); cands = []; used = set()
for e, (nm, lic) in NAMES.items():
    for x in json.load(open(f'/tmp/out/{e}/result.json')):
        d = os.path.join(out, 'audio', e); os.makedirs(d, exist_ok=True)
        shutil.copy(f"/tmp/out/{e}/{x['file'][:-4]}.mp3", os.path.join(d, x['key'] + '.mp3'))
        cands.append({'engine': e, 'name': nm, 'lic': lic, 'key': x['key'], 'voice': x['label'], 'rtf': x['rtf'], 'bytes': x['mp3_bytes'],
                      'url': f"audio/{e}/{x['key']}.mp3", 'approx': bool(re.search('近似|米', x['label']))}); used.add(x['key'])
lines = [l for l in lines if l['key'] in used]
relay = ''
for ln in open(os.path.join(root, 'tour-src', 'relay-url.txt'), encoding='utf-8'):
    ln = ln.strip()
    if ln.startswith('https://'): relay = ln; break
html = open(os.path.join(here, 'page_tpl.html'), encoding='utf-8').read()
html = html.replace('/*DATA*/null', json.dumps({'lines': lines, 'cands': cands}, ensure_ascii=False)).replace("/*RELAY*/''", json.dumps(relay))
open(os.path.join(out, 'index.html'), 'w', encoding='utf-8').write(html)
print('lines', len(lines), 'cands', len(cands), 'relay set', bool(relay), 'html KB', round(len(html) / 1000), 'audio KB', round(sum(c['bytes'] for c in cands) / 1000))
