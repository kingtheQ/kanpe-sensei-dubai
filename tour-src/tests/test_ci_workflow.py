# -*- coding: utf-8 -*-
"""恒常テスト: GitHub Actions のテスト用ワークフロー(.github/workflows/tests.yml)が壊れていないか(ブラウザ不要)。
使い方: python3 tour-src/tests/test_ci_workflow.py   (pyyaml が要る: tour-src/ci/requirements.txt)
(1) ワークフローが読める・push で動く・pull_request_target を使わない・Secrets を使わない
(2) 権限は contents: read だけ(ジョブごとに広げない)・checkout は資格情報を残さない
(3) 外部のアクションはコミットの番号(40けた)で固定し、版のコメントがある
(4) 標準ランナー(ubuntu)だけ・どのジョブにも時間の上限がある
(5) 分割の数(env.SHARDS)と matrix の 1..N が合う・テストのジョブが run_tests.py --shard を呼ぶ・まとめのジョブは always() で動く
(6) run_tests.py が tour-src/tests/test_*.py を全部見つけ、分割が全テストを1回ずつ受け持つ(空の分割なし)
(7) known_failures.json・timings.json が読め、一覧のテストが実在し、理由が書いてある
(8) requirements.txt は版を固定(==)
(9) テストを回す前に、本物の中継(tour-src/relay-url.txt)の名前を /etc/hosts で行き止まりにする(テストで Cloudflare の1日の回数を使わない。2026-12-21)
(10) 通信が固まっても、取り出しと部品の用意が短い時間で切れて、やり直す(固まったまま約30分待って赤くなった。2026-12-27)"""
import json, os, re, subprocess, sys, glob
import yaml

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
WF = os.path.join(ROOT, '.github', 'workflows', 'tests.yml')
CI = os.path.join(ROOT, 'tour-src', 'ci')
bad = []
def chk(name, ok, val=''):
    print(('OK  ' if ok else 'NG  ') + name, val if val != '' else '')
    if not ok: bad.append(name)

raw = open(WF, encoding='utf-8').read()
wf = yaml.safe_load(raw)
on = wf.get('on', wf.get(True))   # PyYAML は on を True と読む
chk('(1) ワークフローが読める', isinstance(wf, dict) and isinstance(on, dict))
chk('(1) push で動く', 'push' in on)
chk('(1) pull_request_target を使わない', 'pull_request_target' not in raw)
chk('(1) Secrets を使わない', 'secrets.' not in raw)
chk('(2) 全体の権限は contents: read だけ', wf.get('permissions') == {'contents': 'read'}, wf.get('permissions'))
jobs = wf.get('jobs', {})
for jn, j in jobs.items():
    p = j.get('permissions')
    chk('(2) %s: 権限を広げない' % jn, p is None or all(v in ('read', 'none') for v in p.values()), p)
    chk('(4) %s: 標準ランナー' % jn, j.get('runs-on') in ('ubuntu-24.04', 'ubuntu-latest'), j.get('runs-on'))
    chk('(4) %s: 時間の上限がある' % jn, isinstance(j.get('timeout-minutes'), int) and j['timeout-minutes'] <= 60, j.get('timeout-minutes'))
    for st in j.get('steps', []):
        u = st.get('uses')
        if u and u.startswith('actions/checkout@'):
            chk('(2) %s: checkout は資格情報を残さない' % jn, (st.get('with') or {}).get('persist-credentials') is False)
uses = re.findall(r'^\s*-?\s*uses:\s*(\S+)(.*)$', raw, re.M)
chk('(3) 外部のアクションがある', len(uses) >= 5, len(uses))
for u, rest in uses:
    chk('(3) %s がコミット番号で固定・版のコメントあり' % u.split('@')[0], re.fullmatch(r'[\w.-]+/[\w.-]+@[0-9a-f]{40}', u) is not None and re.search(r'#\s*v\d', rest) is not None, u + rest)
n = int(wf.get('env', {}).get('SHARDS', 0))
t = jobs.get('test', {})
shards = t.get('strategy', {}).get('matrix', {}).get('shard')
chk('(5) 分割の数 SHARDS と matrix が 1..N で合う', n > 0 and shards == list(range(1, n + 1)), (n, shards))
chk('(5) ジョブ名の分母も SHARDS と同じ', ('/%d' % n) in str(t.get('name')), t.get('name'))
chk('(5) 分割のジョブは1つ落ちても他を止めない(fail-fast: false)', t.get('strategy', {}).get('fail-fast') is False)
runs = '\n'.join(st.get('run', '') for st in t.get('steps', []))
chk('(5) テストのジョブが run_tests.py --shard と --of "$SHARDS" を呼ぶ', 'run_tests.py --shard "${{ matrix.shard }}" --of "$SHARDS"' in runs)
r = jobs.get('report', {})
chk('(5) まとめのジョブは test のあと always() で動き、--report を呼ぶ', r.get('needs') in (['test'], 'test') and 'always()' in str(r.get('if')) and '--report' in '\n'.join(st.get('run', '') for st in r.get('steps', [])))
chk('(5) 結果を成果物に残す(ci-results-<分割>)', 'name: ci-results-${{ matrix.shard }}' in raw and 'pattern: ci-results-*' in raw)

lst = subprocess.run([sys.executable, os.path.join(CI, 'run_tests.py'), '--list'], capture_output=True, text=True, cwd=ROOT)
names = lst.stdout.split()
files = sorted(os.path.basename(p) for p in glob.glob(os.path.join(ROOT, 'tour-src', 'tests', 'test_*.py')))
chk('(6) run_tests.py --list が動く', lst.returncode == 0, lst.stderr[-300:])
chk('(6) tour-src/tests/test_*.py を全部見つける', set(files) <= set(names), sorted(set(files) - set(names))[:5])
chk('(6) このテスト自身も一覧に入る', 'test_ci_workflow.py' in names)
sys.path.insert(0, CI)
sys.dont_write_bytecode = True   # tour-src/ci/__pycache__ を作らない
import run_tests as RT
tests = RT.discover()
parts, est = RT.partition(tests, n, RT.load(RT.TIMINGS, {}))
flat = [x for p in parts for x in p]
chk('(6) 分割が全テストを1回ずつ受け持つ', sorted(flat) == sorted(tests) and len(flat) == len(set(flat)), (len(flat), len(tests)))
chk('(6) 空の分割がない', all(parts), [len(p) for p in parts])
chk('(6) 分割は何度やっても同じ', RT.partition(tests, n, RT.load(RT.TIMINGS, {}))[0] == parts)

try:
    kf = json.load(open(os.path.join(CI, 'known_failures.json'), encoding='utf-8'))
    ok = isinstance(kf.get('tests'), dict)
except Exception as e:
    kf, ok = {'tests': {}}, False
chk('(7) known_failures.json が読める', ok)
for k, v in kf.get('tests', {}).items():
    chk('(7) 既知の失敗 %s が実在し理由がある' % k, k in names and bool(v.get('note')), v)
try:
    tm = json.load(open(os.path.join(CI, 'timings.json'), encoding='utf-8'))
    ok = isinstance(tm.get('tests'), dict) and all(isinstance(v.get('sec', 0), (int, float)) for v in tm['tests'].values())
except Exception:
    ok = False
chk('(7) timings.json が読める', ok)
req = [l.strip() for l in open(os.path.join(CI, 'requirements.txt'), encoding='utf-8') if l.strip() and not l.startswith('#')]
chk('(8) requirements.txt は版を固定', req and all(re.fullmatch(r'[A-Za-z0-9_.-]+==[0-9][\w.]*', l) for l in req), req)
chk('(8) playwright が入る', any(l.startswith('playwright==') for l in req))
steps = t.get('steps', [])
blk = [i for i, st in enumerate(steps) if '/etc/hosts' in st.get('run', '') and 'relay-url.txt' in st.get('run', '')]
runi = [i for i, st in enumerate(steps) if 'run_tests.py --shard' in st.get('run', '')]
chk('(9) 本物の中継を /etc/hosts で行き止まりにする手順がある', len(blk) == 1, blk)
chk('(9) その手順はテストを回す前', bool(blk) and bool(runi) and blk[0] < runi[0], (blk, runi))
chk('(9) 届いてしまったら失敗にする(curl とブラウザの両方で確かめる)', bool(blk) and 'exit 1' in steps[blk[0]]['run'] and 'sync_playwright' in steps[blk[0]]['run'])
co = [i for i, st in enumerate(steps) if str(st.get('uses', '')).startswith('actions/checkout@')]
c1, c2 = (steps[co[0]], steps[co[1]]) if len(co) == 2 else ({}, {})
chk('(10) 取り出しは5分以内に打ち切り、失敗したらもう1回だけやり直す', 0 < c1.get('timeout-minutes', 0) <= 5 and c1.get('continue-on-error') is True and bool(c1.get('id')) and c2.get('if') == "steps.%s.outcome != 'success'" % c1.get('id') and 'continue-on-error' not in c2, co)
chk('(10) 失敗を見のがす印(continue-on-error)は、1回目の取り出しだけ', [i for i, st in enumerate(steps) if st.get('continue-on-error')] == co[:1] and not t.get('continue-on-error'))
gm = next((st['run'] for st in steps if 'refs/remotes/origin/main' in st.get('run', '')), ''); ap = next((st['run'] for st in steps if 'apt-get install' in st.get('run', '')), '')
chk('(10) origin/main の取得に時間の上限とやり直しがある', 'timeout ' in gm and '||' in gm)
chk('(10) apt に時間の上限とやり直しがある', 'Acquire::Retries' in ap and 'Timeout "30"' in ap)
print('\n失敗:', bad if bad else 'なし'); sys.exit(1 if bad else 0)
