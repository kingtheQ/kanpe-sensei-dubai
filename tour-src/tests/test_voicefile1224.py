# -*- coding: utf-8 -*-
"""固定の台詞の音声ファイル化・第1段階(2026-12-24)の恒常テスト。ブラウザ不要・通信なし。
数える道具(tour-src/voicefile/count.js)が動き、数えた声・速さが、本物の読み上げ(sayVoiced)が求める鍵と1つも違わないことを確かめる。
本数や文字数は、台詞を直すたびに変わるので見ない。"""
import json, os, re, subprocess, sys, tempfile
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
OK = NG = 0
def ck(name, c, extra=''):
    global OK, NG
    if c: OK += 1
    else: NG += 1; print('NG', name, extra)
with tempfile.TemporaryDirectory() as d:
    out = os.path.join(d, 'lines.json')
    r = subprocess.run(['node', os.path.join(ROOT, 'tour-src', 'voicefile', 'count.js'), '--json', out], capture_output=True, text=True, timeout=300)
    ck('道具が最後まで動く(数えそこねの注意が0)', r.returncode == 0, '\n'.join(l for l in r.stdout.splitlines() if l.startswith('注意'))[:1500] + r.stderr[-1500:])
    m = re.search(r'突き合わせた回数: ([\d,]+)\(違い (\d+)\)', r.stdout)
    ck('本物の読み上げと鍵が全部同じ', bool(m) and int(m.group(1).replace(',', '')) > 100000 and m.group(2) == '0', m.group(0) if m else '')
    F = json.load(open(out, encoding='utf-8'))['files'] if os.path.exists(out) else []
    ck('14都市と羽田・終わり・タイトルの行がある', {'hnd', 'nbo', 'doh', 'rvn', 'ath', 'rom', 'zur', 'fra', 'lon', 'lis', 'nyc', 'hnl', 'syd', 'sin', 'bkk', 'end', 'title'} <= {p for f in F for p in f['pg']})
    ck('鍵は1本ずつちがう・20文字', len({f['h'] for f in F}) == len(F) and all(re.match(r'^[0-9a-f]{20}$', f['h']) for f in F))
    ck('時刻や名前の穴が残った文がまざっていない', not [f['t'] for f in F if re.search(r'%s|\{T\}|undefined|NaN', f['t'])], str([f['t'] for f in F if re.search(r'%s|\{T\}|undefined|NaN', f['t'])][:3]))
for fn in ('count.js', 'collect_in_page.js'):
    s = open(os.path.join(ROOT, 'tour-src', 'voicefile', fn), encoding='utf-8').read()
    ck(fn + ' は通信しない・鍵を読まない', not re.search(r"require\('https?'\)|\bfetch\(|XMLHttpRequest|process\.env|SPEECH_KEY|\.live\(", s))
print('%d OK / %d NG' % (OK, NG)); sys.exit(1 if NG else 0)
