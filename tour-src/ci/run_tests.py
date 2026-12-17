# -*- coding: utf-8 -*-
"""全テストを GitHub Actions で回すための実行役(ブラウザのテストも含む)。

使い方(リポジトリの一番上で):
  python3 tour-src/ci/run_tests.py --list                     # 回すテストの一覧
  python3 tour-src/ci/run_tests.py --shard 3 --of 20 --out ci-results
                                                               # 20分割の3つめを回す(結果は ci-results/shard-03.json)
  python3 tour-src/ci/run_tests.py --report ci-results        # 全分割の結果を合わせて、既知の失敗と見比べる
  python3 tour-src/ci/run_tests.py --only test_x.py test_y.py # 指定したテストだけ回す(手元用)

決まり:
- テストは 1本ずつ別のプロセスで起動する(いままでどおり `python3 tour-src/tests/test_x.py`)。
  終了コード 0 なら成功、0 以外・時間切れなら失敗。終了コードを返さない古いテスト(sys.exit を書いていない)は、
  出力に「NG  」(chk の書式)で始まる行があれば失敗として扱う。
- 失敗したテストは 1回だけやり直す(時間切れと既知の失敗はやり直さない)。やり直しで通れば「不安定」(失敗には数えない・一覧に出す)。
- 既知の失敗は tour-src/ci/known_failures.json。ここに載っているテストが落ちても CI は赤くしない。
  載っていないテストが落ちたら「新しい失敗」で CI を赤くする。載っているのに通ったら「直った」と出す
  (一覧から消してよい合図。消すまでは赤くしない)。
- 分割は tour-src/ci/timings.json(前回の実行時間)を使い、時間がそろうように分ける。
  知らないテストはブラウザありなら 90秒、なしなら 10秒 と見積もる。
鍵・メールアドレスなど個人の情報は使わない・書かない。"""
import argparse, concurrent.futures, glob, json, os, re, signal, subprocess, sys, tempfile, threading, time

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
CI = os.path.join(ROOT, 'tour-src', 'ci')
KNOWN = os.path.join(CI, 'known_failures.json')
TIMINGS = os.path.join(CI, 'timings.json')
# python のテスト以外に回すもの(名前 → コマンド)。名前は一覧・既知の失敗で使う
EXTRA = {
    'relay/test/worker.test.mjs': ['node', 'relay/test/worker.test.mjs'],
    'lab/asr-ternary/test_align.js': ['node', 'test_align.js'],
}
EXTRA_CWD = {'lab/asr-ternary/test_align.js': 'lab/asr-ternary'}
FAIL_LINES = 200   # 落ちたテストはジョブのログに最後の200行を出す
DEFAULT_TIMEOUT = 420   # 1本の時間切れ(秒)。timings.json の "timeout" で1本ずつ変えられる
NG_LINE = re.compile(r'^NG  ', re.M)   # chk() の書式「NG  名前」


def discover():
    py = sorted(os.path.relpath(p, ROOT) for p in glob.glob(os.path.join(ROOT, 'tour-src', 'tests', 'test_*.py')))
    return py + sorted(k for k in EXTRA if os.path.exists(os.path.join(ROOT, k)))


def short(t):
    """一覧・既知の失敗で使う名前。tour-src/tests/ の下はファイル名だけ"""
    return os.path.basename(t) if t.startswith('tour-src/tests/') else t


def load(path, default):
    try:
        with open(path, encoding='utf-8') as f:
            return json.load(f)
    except FileNotFoundError:
        return default


def uses_browser(t):
    if not t.endswith('.py'):
        return False
    try:
        s = open(os.path.join(ROOT, t), encoding='utf-8').read()
    except OSError:
        return False
    return 'playwright' in s or 'chromium' in s or 'harness' in s


def sets_exit(t):
    """終了コードで結果を返すテストか(sys.exit / SystemExit を書いている)"""
    if not t.endswith('.py'):
        return True
    try:
        s = open(os.path.join(ROOT, t), encoding='utf-8').read()
    except OSError:
        return True
    return 'sys.exit' in s or 'SystemExit' in s


def estimate(t, tim):
    e = tim.get('tests', {}).get(short(t))
    if e and e.get('sec'):
        return float(e['sec'])
    return 90.0 if uses_browser(t) else 10.0


def exclusive(t, tim=None):
    """ページを作り直す(build.py などを動かす)テストか。ほかのテストと同時に回すと、
    書きかけのページを別のテストが読んでしまうので、1本だけで回す。timings.json の "exclusive" で上書きできる"""
    e = (tim or {}).get('tests', {}).get(short(t), {})
    if 'exclusive' in e:
        return bool(e['exclusive'])
    if not t.endswith('.py'):
        return False
    try:
        s = open(os.path.join(ROOT, t), encoding='utf-8').read()
    except OSError:
        return False
    return 'build.py' in s or 'runpy' in s


def cost(t, tim, jobs=1):
    """分割の中でかかるおよその時間(秒)。1本だけで回すものはそのまま、ほかは同時の本数で割る"""
    e = estimate(t, tim)
    return e if exclusive(t, tim) else e / max(1, jobs)


def partition(tests, n, tim, jobs=1):
    """かかる時間の長いものから順に、いちばん空いている分割へ入れる(決まった順で、何度やっても同じ結果)。
    返す見積もりは分割ごとのおよその時間(秒)"""
    bins = [[0.0, i, []] for i in range(n)]
    for t in sorted(tests, key=lambda t: (-cost(t, tim, jobs), t)):
        b = min(bins, key=lambda b: (b[0], b[1]))
        b[0] += cost(t, tim, jobs)
        b[2].append(t)
    return [sorted(b[2]) for b in bins], [b[0] for b in bins]


def descendants(pid):
    """pid の子・孫…をすべて(/proc から)"""
    kids = {}
    for d in os.listdir('/proc'):
        if not d.isdigit():
            continue
        try:
            with open('/proc/%s/stat' % d, 'rb') as f:
                st = f.read().decode('utf-8', 'replace')
            ppid = int(st[st.rindex(')') + 2:].split()[1])
        except (OSError, ValueError, IndexError):
            continue
        kids.setdefault(ppid, []).append(int(d))
    out, todo = [], [pid]
    while todo:
        for c in kids.get(todo.pop(), []):
            out.append(c)
            todo.append(c)
    return out


def kill_tree(pid):
    """テストのプロセスと、その下で動くもの(別グループのブラウザも)をすべて止める"""
    pids = descendants(pid) if os.path.isdir('/proc') else []
    for g in [pid] + pids:
        try:
            os.killpg(os.getpgid(g), signal.SIGKILL)
        except (ProcessLookupError, PermissionError, OSError):
            pass
    for q in pids:
        try:
            os.kill(q, signal.SIGKILL)
        except (ProcessLookupError, PermissionError, OSError):
            pass


def run_one(t, timeout, logdir):
    if t in EXTRA:
        cmd, cwd = EXTRA[t], os.path.join(ROOT, EXTRA_CWD.get(t, '.'))
    else:
        cmd, cwd = [sys.executable, t], ROOT
    env = dict(os.environ, PYTHONUNBUFFERED='1', PYTHONDONTWRITEBYTECODE='1')
    t0 = time.time()
    # 出力は管ではなくファイルに受ける。ブラウザは別のプロセスグループで動くので、管だと
    # 時間切れで止めても残ったブラウザが管を開けたままにして、いつまでも終わらないことがある
    with tempfile.TemporaryFile() as buf:
        p = subprocess.Popen(cmd, cwd=cwd, stdout=buf, stderr=subprocess.STDOUT, env=env, start_new_session=True)
        try:
            p.wait(timeout=timeout)
            rc, status = p.returncode, None
        except subprocess.TimeoutExpired:
            kill_tree(p.pid)
            try:
                p.wait(timeout=30)
            except subprocess.TimeoutExpired:
                pass
            rc, status = None, 'timeout'
        buf.seek(0)
        out = buf.read()
    dur = time.time() - t0
    text = out.decode('utf-8', 'replace')
    if status is None:
        if rc != 0:
            status = 'fail'
        elif not sets_exit(t) and NG_LINE.search(text):
            status = 'fail'   # 終了コードを返さない古いテストの「NG  」行
        else:
            status = 'pass'
    os.makedirs(logdir, exist_ok=True)
    with open(os.path.join(logdir, short(t).replace('/', '__') + '.log'), 'a', encoding='utf-8') as f:
        f.write('$ %s  (cwd=%s)\n' % (' '.join(cmd), os.path.relpath(cwd, ROOT)))
        f.write(text)
        f.write('\n[%s] rc=%s %.1fs\n\n' % (status, rc, dur))
    lines = text.strip().splitlines()
    # 落ちたときは、ジョブのログだけで原因が分かるように長めに残す(成果物を開けない人のため)。通ったときは15行
    return {'status': status, 'rc': rc, 'sec': round(dur, 1), 'tail': lines[-15:] if status == 'pass' else lines[-FAIL_LINES:]}


def classify(name, status, known):
    """status: pass / fail / timeout / flaky → 分類"""
    k = name in known
    if status == 'pass':
        return 'fixed' if k else 'pass'
    if status == 'flaky':
        return 'flaky'
    return 'known' if k else 'new'


def gh_escape(s):
    return s.replace('%', '%25').replace('\r', '%0D').replace('\n', '%0A')


def summary(md):
    p = os.environ.get('GITHUB_STEP_SUMMARY')
    if p:
        with open(p, 'a', encoding='utf-8') as f:
            f.write(md + '\n')
    else:
        print(md)


LABEL = {'pass': '成功', 'new': '新しい失敗', 'known': '既知の失敗', 'fixed': '直った(既知の失敗の一覧から消せる)', 'flaky': '不安定(やり直しで成功)', 'notrun': '回せなかった(分割の持ち時間切れ)'}


def cmd_shard(a):
    tests = discover()
    if a.only:
        want = set(a.only)
        tests = [t for t in tests if t in want or short(t) in want]
        parts = [tests]
        k = 1
    else:
        parts, _ = partition(tests, a.of, load(TIMINGS, {}), a.jobs)
        k = a.shard
    mine = parts[k - 1]
    tim = load(TIMINGS, {}).get('tests', {})
    known = load(KNOWN, {}).get('tests', {})
    logdir = os.path.join(a.out, 'logs')
    res = {}
    t_start = time.time()
    before = set(subprocess.run(['git', 'status', '--porcelain'], cwd=ROOT, capture_output=True, text=True).stdout.splitlines())
    os.makedirs(a.out, exist_ok=True)
    jpath = os.path.join(a.out, 'shard-%02d.json' % k)

    def save(dirty=None):
        out = {'shard': k, 'of': a.of, 'tests': res, 'sec': round(time.time() - t_start, 1), 'dirty': dirty or [], 'planned': [short(t) for t in mine]}
        with open(jpath, 'w', encoding='utf-8') as f:
            json.dump(out, f, ensure_ascii=False, indent=1)
        return out
    print('分割 %d/%d: %d本(同時に %d本ずつ)' % (k, a.of, len(mine), a.jobs), flush=True)
    lock = threading.Lock()
    timall = load(TIMINGS, {})
    solo = sorted([t for t in mine if exclusive(t, timall)], key=lambda t: (-estimate(t, timall), t))   # ページを作り直すテストは1本ずつ
    order = sorted([t for t in mine if not exclusive(t, timall)], key=lambda t: (-estimate(t, timall), t))   # 長いものから始める
    done = [0]

    def work(t):
        name = short(t)
        to = int(tim.get(name, {}).get('timeout', DEFAULT_TIMEOUT))
        left = a.budget * 60 - (time.time() - t_start)
        if left < 30:
            # ジョブの時間の上限より前に止め、回せなかったテストは「回せなかった」として残す
            r = {'status': 'notrun', 'rc': None, 'sec': 0.0, 'tail': ['分割の持ち時間(%d分)を使い切ったので回せなかった' % a.budget], 'tries': [], 'class': 'notrun'}
            with lock:
                res[name] = r
                save()
                print('::error file=%s,title=回せなかった %s::分割の持ち時間(%d分)を使い切った。分割を増やすか timings.json を更新する。' % (t, name, a.budget), flush=True)
            return
        to = int(min(to, left))
        r = run_one(t, to, logdir)
        tries = [r['status']]
        if r['status'] == 'fail' and a.retries > 0 and name not in known and r['sec'] < 300:   # 時間切れと、5分以上かかって落ちたものはやり直さない(時間がかかるだけ)
            r2 = run_one(t, to, logdir)
            tries.append(r2['status'])
            if r2['status'] == 'pass':
                r = dict(r2, status='flaky', tail=['--- 1回目(失敗)の出力 ---'] + r['tail'] + ['--- 2回目(成功)の出力 ---'] + r2['tail'])
        r['tries'] = tries
        r['class'] = classify(name, r['status'], known)
        with lock:
            res[name] = r
            done[0] += 1
            save()
            print('::group::[%d/%d] %s' % (done[0], len(mine), name))
            print('\n'.join(r['tail']))
            print('::endgroup::')
            print('%-9s %-48s %6.1fs %s' % (r['status'].upper(), name, r['sec'], LABEL[r['class']]))
            if r['class'] == 'new':
                msg = '新しい失敗(%s)。最後の出力:\n' % ('時間切れ %d秒' % to if r['status'] == 'timeout' else '終了コード %s' % r['rc']) + '\n'.join(r['tail'][-8:])
                print('::error file=%s,title=新しい失敗 %s::%s' % (t, name, gh_escape(msg)))
            elif r['class'] == 'fixed':
                print('::notice file=%s,title=直った %s::既知の失敗の一覧に載っているが今回は通った。tour-src/ci/known_failures.json から消してよい。' % (t, name))
            elif r['class'] == 'flaky':
                print('::warning file=%s,title=不安定 %s::1回目は失敗、やり直しで成功。' % (t, name))
            sys.stdout.flush()
    print('ページを作り直すテスト %d本は1本ずつ、残り %d本は同時に %d本ずつ' % (len(solo), len(order), a.jobs), flush=True)
    for t in solo:
        work(t)
    with concurrent.futures.ThreadPoolExecutor(max_workers=max(1, a.jobs)) as ex:
        list(ex.map(work, order))
    # テストがリポジトリのファイルを書き換えていないか
    dirty = subprocess.run(['git', 'status', '--porcelain'], cwd=ROOT, capture_output=True, text=True).stdout.splitlines()
    dirty = [d for d in dirty if d not in before and not d[3:].startswith(os.path.relpath(a.out, ROOT)) and not d.endswith('.pyc')]   # pyc はテストの中の python -I が作り直すだけなので数えない
    out = save(dirty)
    cnt = {}
    for r in res.values():
        cnt[r['class']] = cnt.get(r['class'], 0) + 1
    md = ['### 分割 %d/%d(%d本・%.1f分)' % (k, a.of, len(mine), out['sec'] / 60), '',
          ' / '.join('%s %d' % (LABEL[c], cnt.get(c, 0)) for c in ['pass', 'new', 'known', 'fixed', 'flaky', 'notrun']), '']
    bad = sorted(n for n, r in res.items() if r['class'] in ('new', 'notrun'))
    if bad:
        md += ['**新しい失敗**', ''] + ['- `%s`(%s, %.0f秒)' % (n, res[n]['status'], res[n]['sec']) for n in bad] + ['']
    if dirty:
        md += ['テストのあとでリポジトリのファイルが変わっていた: ' + ', '.join('`%s`' % d for d in dirty[:20]), '']
        print('::warning title=テストがファイルを書き換えた::' + ', '.join(dirty[:20]))
    summary('\n'.join(md))
    return 1 if bad else 0


def cmd_report(a):
    tests = [short(t) for t in discover()]
    known = load(KNOWN, {}).get('tests', {})
    shards = []
    for p in sorted(glob.glob(os.path.join(a.report, '**', 'shard-*.json'), recursive=True)):
        with open(p, encoding='utf-8') as f:
            shards.append(json.load(f))
    res = {}
    for s in shards:
        res.update(s['tests'])
    missing = sorted(set(tests) - set(res))
    by = {}
    for n, r in res.items():
        by.setdefault(r['class'], []).append(n)
    total_sec = sum(r['sec'] for r in res.values())
    exp_of = shards[0]['of'] if shards else a.of
    got = sorted(s['shard'] for s in shards)
    md = ['## テストの結果', '',
          '| 分類 | 本数 |', '|---|---|']
    for c in ['pass', 'new', 'known', 'fixed', 'flaky', 'notrun']:
        md.append('| %s | %d |' % (LABEL[c], len(by.get(c, []))))
    md += ['| 結果がない(分割が動かなかった等) | %d |' % len(missing), '| 合計(見つけたテスト) | %d |' % len(tests), '',
           'テスト時間の合計 %.1f分 / 分割 %d個(届いた結果 %d個)' % (total_sec / 60, exp_of, len(shards)), '']
    if by.get('new'):
        md += ['### 新しい失敗(CI を赤くしたもの)', '']
        for n in sorted(by['new']):
            r = res[n]
            md.append('- `%s` — %s, %.0f秒: %s' % (n, '時間切れ' if r['status'] == 'timeout' else '終了コード %s' % r['rc'], r['sec'], (r['tail'][-1] if r['tail'] else '')[:160].replace('|', '/')))
        md.append('')
    if missing:
        md += ['### 結果がないテスト', ''] + ['- `%s`' % n for n in missing] + ['']
    if by.get('notrun'):
        md += ['### 回せなかったテスト(分割の持ち時間切れ。分割を増やすか timings.json を更新する)', ''] + ['- `%s`' % n for n in sorted(by['notrun'])] + ['']
    if by.get('fixed'):
        md += ['### 直った(known_failures.json から消してよい)', ''] + ['- `%s`' % n for n in sorted(by['fixed'])] + ['']
    if by.get('flaky'):
        md += ['### 不安定(1回目に失敗・やり直しで成功)', ''] + ['- `%s`' % n for n in sorted(by['flaky'])] + ['']
    if by.get('known'):
        md += ['<details><summary>既知の失敗(%d本・CI は赤くしない)</summary>' % len(by['known']), '']
        md += ['- `%s` — %s' % (n, known.get(n, {}).get('note', '')) for n in sorted(by['known'])] + ['', '</details>', '']
    stale = sorted(set(known) - set(tests))
    if stale:
        md += ['既知の失敗の一覧に、もう無いテストが載っている: ' + ', '.join('`%s`' % n for n in stale), '']
    md += ['### 分割ごとの時間', '', '| 分割 | 本数 | 分 |', '|---|---|---|']
    for s in sorted(shards, key=lambda s: s['shard']):
        md.append('| %d | %d | %.1f |' % (s['shard'], len(s['tests']), s['sec'] / 60))
    md += ['', '<details><summary>時間の長いテスト(上位20本)</summary>', '']
    for n, r in sorted(res.items(), key=lambda x: -x[1]['sec'])[:20]:
        md.append('- `%s` %.0f秒(%s)' % (n, r['sec'], r['status']))
    md += ['', '</details>']
    summary('\n'.join(md))
    # 次の分割のための時間(成果物にする。リポジトリへは人が入れる)
    old = load(TIMINGS, {}).get('tests', {})
    newt = {}
    for n in tests:
        e = dict(old.get(n, {}))
        if n in res and res[n]['status'] != 'notrun':
            e['sec'] = res[n]['sec']
        if e:
            newt[n] = e
    os.makedirs(a.report, exist_ok=True)
    with open(os.path.join(a.report, 'timings.json'), 'w', encoding='utf-8') as f:
        json.dump({'note': '前回の実行時間(秒)。分割に使う。timeout は1本の時間切れ(秒)の上書き', 'tests': newt}, f, ensure_ascii=False, indent=1, sort_keys=True)
    with open(os.path.join(a.report, 'results.json'), 'w', encoding='utf-8') as f:
        json.dump({n: {k: v for k, v in r.items() if k != 'tail'} for n, r in sorted(res.items())}, f, ensure_ascii=False, indent=1)
    for n in sorted(by.get('new', [])):
        print('::error title=新しい失敗::%s' % n)
    for n in missing:
        print('::error title=結果がない::%s(分割のジョブが最後まで動かなかった可能性)' % n)
    for n in sorted(by.get('notrun', [])):
        print('::error title=回せなかった::%s(分割の持ち時間切れ)' % n)
    if shards and sorted(got) != list(range(1, exp_of + 1)):
        print('::error title=分割が欠けた::届いた分割 %s / %d' % (got, exp_of))
    print('成功 %d / 新しい失敗 %d / 既知の失敗 %d / 直った %d / 不安定 %d / 回せなかった %d / 結果なし %d / 合計 %d' % (
        len(by.get('pass', [])), len(by.get('new', [])), len(by.get('known', [])), len(by.get('fixed', [])), len(by.get('flaky', [])), len(by.get('notrun', [])), len(missing), len(tests)))
    return 1 if (by.get('new') or by.get('notrun') or missing or not shards) else 0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--list', action='store_true')
    ap.add_argument('--plan', action='store_true', help='分割の中身と見積もり時間を出す')
    ap.add_argument('--shard', type=int)
    ap.add_argument('--of', type=int, default=1)
    ap.add_argument('--only', nargs='*')
    ap.add_argument('--out', default=os.path.join(ROOT, 'ci-results'))
    ap.add_argument('--retries', type=int, default=1)
    ap.add_argument('--jobs', type=int, default=2, help='分割の中で同時に回す本数')
    ap.add_argument('--budget', type=int, default=38, help='分割の持ち時間(分)。ジョブの timeout-minutes より短くする')
    ap.add_argument('--report')
    a = ap.parse_args()
    if a.list:
        print('\n'.join(short(t) for t in discover()))
        return 0
    if a.plan:
        parts, est = partition(discover(), a.of, load(TIMINGS, {}), a.jobs)
        for i, (p, e) in enumerate(zip(parts, est), 1):
            print('%2d  %3d本(1本ずつ %d本)  およそ %.1f分' % (i, len(p), sum(1 for t in p if exclusive(t, load(TIMINGS, {}))), e / 60))
        return 0
    if a.report:
        return cmd_report(a)
    if a.only:
        a.of = 1
    elif not a.shard or not (1 <= a.shard <= a.of):
        ap.error('--shard は 1〜--of の数')
    a.out = os.path.abspath(a.out)
    return cmd_shard(a)


if __name__ == '__main__':
    sys.exit(main())
