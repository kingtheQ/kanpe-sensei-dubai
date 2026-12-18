# -*- coding: utf-8 -*-
"""タスク1218(恒常テスト・ブラウザ不要): キングがチェックリストでOKした8都市の曲を本編の地図で鳴らす。
  キングの判定 2026-12-18: OK=羽田・チューリッヒ・フランクフルト・ロンドン・リスボン・ニューヨーク・シンガポール・バンコク。
  直しの7都市(ナイロビ・ドーハ・ロヴァニエミ・アテネ・ローマ・ホノルル・シドニー)はまだ入れない(タスク231の音のまま)。
  F ファイル: tour/assets/mapmusic にOKの8曲だけ・チェックリストの曲と同じ中身・1曲 600KB 以下
  S ページ: OKの都市は mm1218K、ほかは mm231K。曲のファイル名はページに書くだけで、ページを開いただけでは読みこまない
  R 鳴らしてみる(作り物の Web Audio と fetch・tests/mapmusic1218_harness.js):
     地図を開く前は読みこまない / 開いたら1回だけ読む(行き来しても1回) / a〜b をくり返す / 1.2秒で入って今の曲と同じ大きさ・夜は0.7倍 /
     master につなぐ(マイクの前のフェードが効く)・山びこ(delay)にはつながない / 地図を離れたら0.3秒で消える / 読みこみ中に離れたら鳴りださない
  耳で聞いた感じ(大きさのつりあい・つなぎ目)は実機で確認する。
  実行: python3 -I -B tour-src/tests/test_mapmusic1218_install.py(先に python3 tour-src/build.py)"""
import hashlib, json, os, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(ROOT, 'tour-src'))
import mapmusic231_data as MM
import mapmusic1218_data as M18
fails = []; count = [0]
def ok(c, m, info=''):
    count[0] += 1
    print(('OK   ' if c else 'FAIL ') + m + ('' if c or info == '' else '  ' + str(info)[:500]))
    if not c: fails.append(m)
def read(p):
    with open(os.path.join(ROOT, p), encoding='utf-8') as f: return f.read()
def sha(p):
    with open(os.path.join(ROOT, p), 'rb') as f: return hashlib.sha256(f.read()).hexdigest()

# 1回目(2026-12-18 11:22 UTC)OKの8曲 + 2回目(14:44 UTC)OKの7曲 = 全15都市
OKS = ['hnd', 'zur', 'fra', 'lon', 'lis', 'nyc', 'sin', 'bkk'] + ['nbo', 'doh', 'rvn', 'ath', 'rom', 'hnl', 'syd']
NG = []
# ---- F ファイル ----
ok(sorted(M18.INSTALLED) == sorted(OKS), 'F 入れるのはキングがOKした15曲', M18.INSTALLED)
ok(not set(M18.INSTALLED) & set(NG), 'F 直しの都市は入れない')
D = 'tour/assets/mapmusic'
files = sorted(os.listdir(os.path.join(ROOT, D)))
ok(files == sorted([k + '.mp3' for k in OKS] + ['tracks.json']), 'F 置き場はOKの15曲と tracks.json だけ', files)
CK = dict((t['key'], t) for t in json.loads(read('lab/mapmusic-check/tracks.json'))['tracks'])
TJ = json.loads(read(D + '/tracks.json'))
T = dict((t['key'], t) for t in TJ['tracks'])
ok(sorted(T) == sorted(OKS), 'F tracks.json にOKの15曲', sorted(T))
tot = 0
for k in OKS:
    p = '%s/%s.mp3' % (D, k); sz = os.path.getsize(os.path.join(ROOT, p)); tot += sz
    ok(sha(p) == sha('lab/mapmusic-check/' + CK[k]['file']), 'F %s はチェックリストで聞いた曲と同じファイル' % k)
    ok(sz <= 600 * 1024, 'F %s は 600KB 以下(%d バイト)' % (k, sz))
    t = T[k]
    ok(t['a'] == CK[k]['a'] and t['b'] == CK[k]['b'], 'F %s のくり返しの範囲(a〜b)がチェックリストと同じ' % k)
    lv = 10 ** ((TJ['target_lufs'] - t['lufs']) / 20) / TJ['master']
    ok(abs(t['level'] - lv) < 1e-3 and 0.05 < t['level'] < 0.3, 'F %s の大きさ %.4f は今の地図の音(%.1f LUFS)にそろえた値' % (k, t['level'], TJ['target_lufs']))
ok(TJ['target_lufs'] == -39.8, 'F 目標の大きさは今の地図の音のまんなか -39.8 LUFS')
print('     合計 %d バイト' % tot)

# ---- S ページ ----
inst_keys = {}
for page, km in MM.PAGE_KEYS.items():
    t = read(page)
    for snd, city in km.items():
        k = M18.track_of(city)
        if k in OKS:
            m = re.search(r"K\.%s=mm1218K\('%s','%s\.mp3',([\d.]+),([\d.]+),([\d.]+)\);" % (snd, city, k), t)
            ok(bool(m), 'S %s K.%s はOKの曲(%s.mp3)' % (page, snd, k))
            ok(("K.%s=mm231K(" % snd) not in t, 'S %s K.%s の古い音(mm231K)は残っていない' % (page, snd))
            if m: ok(float(m.group(3)) == T[k]['level'] and float(m.group(1)) == T[k]['a'] and float(m.group(2)) == T[k]['b'], 'S %s K.%s の範囲と大きさが tracks.json と同じ' % (page, snd))
            inst_keys.setdefault(page, {})[snd] = city
        else:
            ok(("K.%s=mm231K('%s');" % (snd, city)) in t and 'K.%s=mm1218K(' % snd not in t, 'S %s K.%s は直しの都市なので今の音(mm231K)のまま' % (page, snd))
    ok(t.count('function mm1218K(') == 1, 'S %s 曲を鳴らす部品は1回だけ' % page)
    ok(not re.search(r"(src|href)=['\"][^'\"]*mapmusic", t) and 'preload' not in t.split('function mm1218K(')[0][-3000:], 'S %s ページを開いただけで曲を読みこむ書き方はない' % page)
ok(set(M18.track_of(c) for km in inst_keys.values() for c in km.values()) == set(OKS), 'S OKの15都市はどれもどこかのページの地図で鳴る', inst_keys)
ok('mapmusic-check' not in ''.join(read(p) for p in MM.PAGE_KEYS), 'S 本編はチェックリストのページを参照しない')

# ---- R 鳴らしてみる ----
r = subprocess.run(['node', os.path.join(HERE, 'mapmusic1218_harness.js'), ROOT, json.dumps(inst_keys)], capture_output=True, text=True, timeout=600)
ok(r.returncode == 0, 'R0 ページの音の部品を node で動かせた', r.stderr[-600:])
R = json.loads(r.stdout.strip().splitlines()[-1]) if r.returncode == 0 else {'pages': {}}
for page, km in inst_keys.items():
    P = R['pages'].get(page, {'errs': ['なし'], 'keys': {}})
    ok(not P['errs'], 'R %s エラーなし' % page, P['errs'])
    base = 'assets/mapmusic/' if page == 'tour/index.html' else '../assets/mapmusic/'
    for snd, city in km.items():
        k = M18.track_of(city); t = T[k]
        for night in (False, True):
            K = P['keys'].get(snd + ('@night' if night else ''), {}); tag = '%s %s%s' % (page, snd, ' 夜' if night else '')
            S = K.get('src') or {}
            ok(K.get('fetchBeforeGo') == 0, 'R %s 地図を開く前は曲を読みこまない' % tag)
            ok(K.get('fetches') == [base + k + '.mp3'], 'R %s 開いたら %s を1回だけ読む' % (tag, base + k + '.mp3'), K.get('fetches'))
            ok(S.get('n') == 1 and S.get('loop') is True and S.get('loopStart') == t['a'] and S.get('loopEnd') == t['b'] and S.get('started') == [0, t['a']], 'R %s a〜b をくり返して鳴らす' % tag, S)
            want = t['level'] * (0.7 if night else 1)
            ev = S.get('gainEv') or []
            ok(len(ev) >= 2 and ev[0][:2] == ['set', 0.0001] and ev[1][0] == 'lin' and abs(ev[1][1] - want) < 1e-6 and abs(ev[1][2] - 1.2) < 1e-6, 'R %s 1.2秒で入って大きさ %.4f%s' % (tag, want, '(夜は0.7倍)' if night else ''), ev[:2])
            ok(S.get('toMasterDest') and not S.get('toDelay') and S.get('gOuts') == 1, 'R %s master だけにつなぐ(マイクの前のフェードが効く・山びこなし)' % tag, S)
            ok(K.get('osc') == 0, 'R %s 今の音(発振器のメロディ)は鳴らさない' % tag, K.get('osc'))
            ok(K.get('stoppedAfterHalt') and K.get('fadeOnHalt') and K['fadeOnHalt'][0] == 'lin' and abs(K['fadeOnHalt'][2] - 0.3) < 1e-6, 'R %s 地図を離れたら0.3秒で消えて止まる' % tag, K.get('fadeOnHalt'))
            ok(K.get('fetches2') == 1 and K.get('srcs2') == 2, 'R %s もう一度開いても読みこみは1回のまま(すぐ鳴る)' % tag, (K.get('fetches2'), K.get('srcs2')))
            ok(K.get('lateSrc') == 0, 'R %s 読みこみ中に地図を離れたら、あとから鳴りださない' % tag, K.get('lateSrc'))

print(('OK %d' % count[0]) if not fails else ('NG %d / %d' % (len(fails), count[0])))
sys.exit(1 if fails else 0)
