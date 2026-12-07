# -*- coding: utf-8 -*-
"""タスク156 静的層：既存テスト tour-src/tests/test_*.py を全本、1本ずつ実行して結果を記録する。
使い方: python3 tour-src/tests/e2e156/run_static.py [--out FILE] [--timeout 秒] [--from N] [--to N] [--only a.py,b.py]
ゲーム本体は変更しない。各テストの終了コード0を合格、それ以外(タイムアウト含む)を不合格とする。"""
import os, sys, glob, json, subprocess, time
sys.dont_write_bytecode = True
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
OUT = sys.argv[sys.argv.index('--out') + 1] if '--out' in sys.argv else '/tmp/static156.json'
TO = int(sys.argv[sys.argv.index('--timeout') + 1]) if '--timeout' in sys.argv else 900
res = []
files = sorted(glob.glob(os.path.join(ROOT, 'tour-src/tests/test_*.py')))
if '--only' in sys.argv: files = [f for f in files if os.path.basename(f) in sys.argv[sys.argv.index('--only') + 1].split(',')]
files = files[int(sys.argv[sys.argv.index('--from') + 1]) if '--from' in sys.argv else 0:int(sys.argv[sys.argv.index('--to') + 1]) if '--to' in sys.argv else None]
for i, f in enumerate(files):
    name = os.path.basename(f); t0 = time.time()
    try:
        p = subprocess.run([sys.executable, f], cwd=ROOT, capture_output=True, text=True, timeout=TO)
        code, out = p.returncode, (p.stdout + p.stderr)
    except subprocess.TimeoutExpired as e:
        code, out = 'timeout', ((e.stdout or b'').decode('utf-8', 'replace') if isinstance(e.stdout, bytes) else (e.stdout or ''))
    ng = [l for l in out.splitlines() if l.startswith('NG')]
    res.append({'test': name, 'code': code, 'sec': round(time.time() - t0, 1), 'ng': ng[:30], 'tail': out.splitlines()[-8:]})
    print(f'[{i+1}/{len(files)}] {name} code={code} {res[-1]["sec"]}s ng={len(ng)}', flush=True)
    json.dump(res, open(OUT, 'w'), ensure_ascii=False, indent=1)
ok = sum(1 for r in res if r['code'] == 0)
print(f'TOTAL {len(res)} PASS {ok} FAIL {len(res) - ok}')
