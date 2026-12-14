# -*- coding: utf-8 -*-
"""タスク236(恒常テスト・ブラウザ不要): 場面ごとの環境音(旧BRIEF-218)。
  キングの依頼(BRIEF-218): 場面ごとの環境音(空港のざわめき、カフェ、駅、市場、海、雪の静けさなど)を入れ、都市ごとの特色を出す。
    音源は著作権フリーか生成。音量は会話の邪魔にならない程度に控えめ。設定でオフにできる。画面に「復習」「テスト」「測定」を出さない。
  D 対応表: 全14ページの全部の場所・全部の場面で、場面の音が1つに決まり、その音のファイルがある
  M 地図・歩いている間は鳴らない(231 の地図の音楽だけ)。場面の外は旅の休養日の海(beach)だけ
  F 動き: 場面で鳴る(くり返しの区間はのりしろの内側) / マイク中は 0 / 「まわりの おと」OFF・🔇 で止まる / 「おんがく」のつまみに合わせて上下 / 画面を離れると止まる
  S 設定: 「まわりの おと」のスイッチがあり、押すと保存される(はじめは ON)
  A 音のファイル: 1周の音の大きさ(-46〜-34 dBFS)、いちばん大きい瞬間(-14 dBFS 以下)、4kHz より上はほぼ無し、つなぎ目が同じ形、長さ=1周+0.6秒
  W 文言: 新しく出る文字に「復習」「テスト」「測定」が無い
  実際の聞こえ方(大きさ・自然さ・iPhone の消音スイッチ)は実機で確認する(ここでは確かめられない)。
  実行: python3 -I -B tour-src/tests/test_task236.py(先に python3 tour-src/build.py。ffmpeg があれば音のファイルも読み直して調べる)"""
import json, os, re, shutil, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(ROOT, 'tour-src'))
import amb236_data as AD
fails = []; count = [0]
def ok(c, m, info=''):
    count[0] += 1
    print(('OK   ' if c else 'FAIL ') + m + ('' if c or info == '' else '  ' + str(info)[:500]))
    if not c: fails.append(m)

PAGES = ['', 'doha', 'rovaniemi', 'athens', 'rome', 'zurich', 'frankfurt', 'honolulu', 'sydney', 'singapore', 'newyork', 'lisbon', 'london', 'bangkok']
AMBDIR = os.path.join(ROOT, 'tour', 'assets', 'amb')

# ---- D: 表そのもの ----
ok(AD.check(), 'D 表: 使っている音はすべて SOUNDS にあり、SOUNDS の音はどこかで使っている')
for k in AD.SOUNDS:
    ok(os.path.exists(os.path.join(AMBDIR, k + '.mp3')), 'D ファイル %s.mp3 がある' % k)

res = {}
for p in PAGES:
    r = subprocess.run(['node', os.path.join(HERE, 'amb236_harness.js'), ROOT, p], capture_output=True, text=True, timeout=300)
    try:
        o = json.loads(r.stdout.strip().splitlines()[-1])
    except Exception:
        o = {'fatal': r.stdout[-300:] + r.stderr[-300:]}
    res[p or 'nairobi'] = o
allpl = set()
for name, o in res.items():
    ok('fatal' not in o and not o.get('errs'), '%s: ページが止まらずに動く' % name, o.get('fatal') or o.get('errs'))
    ok(o.get('has'), '%s: 環境音の表が入っている' % name)
    sc = (o.get('places') or {}).get('scenes') or []
    ok(len(sc) > 0, '%s: 場所の一覧が取れた(%d場面)' % (name, len(sc)))
    none = [x for x in sc if not x['key']]
    ok(not none, '%s: 全部の場面で音が決まる' % name, none[:5])
    bad = [x for x in sc if x['key'] and x['key'] not in AD.SOUNDS]
    ok(not bad, '%s: 決まった音は表にある' % name, bad[:5])
    allpl |= set(x['id'] for x in sc)
    mp = [x for x in (o.get('places') or {}).get('map') or [] if x['key']]
    ok(not mp, 'M %s: 地図では鳴らない(地図の音楽の名前では何も選ばない)' % name, mp)
    F = o.get('flow') or {}
    at = F.get('afterTap') or {}
    st = at.get('starts') or [{}]
    s0 = st[-1]
    ok(at.get('now') == F.get('expect') and at.get('state') == 'running', 'F %s: 場面に入ると、その場面の音(%s)が鳴る' % (name, F.get('expect')), at)
    snd = AD.js_table()['snd'].get(F.get('expect') or '', {})
    ok(s0.get('loop') is True and abs(s0.get('a', 0) - AD.PAD) < 1e-9 and abs(s0.get('b', 0) - snd.get('b', -1)) < 1e-9 and s0.get('a', 0) <= s0.get('off', -1) < s0.get('b', 0) <= (s0.get('dur') or 0),
       'F %s: くり返しの区間はのりしろの内側(%.1f〜%.1f秒)' % (name, s0.get('a', 0), s0.get('b', 0)), s0)
    ok(F.get('duck') == 0 and F.get('unduck', 0) > 0, 'F %s: マイクで聞いているあいだは 0、終わると戻る' % name, (F.get('duck'), F.get('unduck')))
    ok(abs(F.get('vol35', 0) * 2 - at.get('vol', 0)) < 1e-9 and F.get('gain35') == F.get('vol35'), 'F %s: 「おんがく」のつまみを半分にすると半分' % name, (F.get('vol35'), at.get('vol')))
    ok((F.get('offPref') or {}).get('now') is None and F.get('onAgain') == F.get('expect'), 'F %s: 「まわりの おと」OFF で止まり、ON で戻る' % name, F)
    ok(F.get('offMute') is None and F.get('onAgain2') == F.get('expect'), 'F %s: 🔇(kd_snd off)で止まり、🔊で戻る' % name)
    ok((F.get('hidden') or {}).get('now') is None and (F.get('visible') or {}).get('now') == F.get('expect'), 'F %s: ほかのアプリへ行くと止まり、戻ると鳴る' % name)
    ok(F.get('map') is None and F.get('walk') is None and F.get('nullGo') is None, 'M %s: 地図・歩いている間・音を止める合図では鳴らない' % name, (F.get('map'), F.get('walk'), F.get('nullGo')))
    ok(F.get('kindBeach') == 'hnl-sea', 'M %s: 場面の外で鳴るのは旅の休養日の海だけ' % name)
    S = o.get('setting') or {}
    ok(S.get('found') == 1 and S.get('pref0') == 1 and S.get('pref1') == 0 and S.get('saved') == 0 and S.get('pref2') == 1,
       'S %s: 設定に「まわりの おと」があり、はじめは ON、押すと OFF で保存' % name, S)
    ok(o.get('texts') and all(not re.search('復習|テスト|測定', t) for t in o.get('texts')), 'W %s: 新しい文字に「復習」「テスト」「測定」が無い' % name, o.get('texts'))
ok(allpl == set(AD.PLACE), 'D 全ページの場所(%d)と表の場所(%d)が同じ' % (len(allpl), len(AD.PLACE)), sorted(allpl ^ set(AD.PLACE))[:10])

# ---- 決めごと(場面ごとの確認) ----
def key_of(page, pid, vid=None):
    for x in (res[page].get('places') or {}).get('scenes') or []:
        if x['id'] == pid and (vid is None or x['vid'] == vid):
            return x['key']
    return 'missing'
WANT = [('nairobi', 'hplane', None, 'cabin', '羽田の機内は機内の音'), ('nairobi', 'hcheckin', None, 'hnd-terminal', '羽田の出発ロビーは羽田の音'),
        ('nairobi', 'immig', None, 'nbo-terminal', 'ナイロビの入国は ナイロビの空港'), ('nairobi', 'hsong', None, 'lounge', 'ナイロビのホテルのロビー(歌の前)'),
        ('nairobi', 'hroom', None, 'room', 'ナイロビのホテルの部屋'), ('nairobi', 'market', None, 'nbo-market', 'マサイマーケット'),
        ('nairobi', 'eikai', 'nbo_sch_f11', 'classroom', '英会話カフェの奥の教室'), ('nairobi', 'sage', None, 'sage', '賢者の広間'),
        ('doha', 'dride', 'doh_metro', 'metro', 'ドーハのメトロは駅'), ('doha', 'dgate', 'doh_dep_plane', 'cabin', 'ドーハのゲートのあとの機内'),
        ('doha', 'ccorn', None, 'doh-corniche', 'コルニーシュは海'), ('rovaniemi', 'rrein', None, 'rvn-snow', 'トナカイは雪の外(snd が beach でも海にしない)'),
        ('rovaniemi', 'rvil', None, 'rvn-snow', 'サンタクロース村は雪'), ('honolulu', 'hncliff', None, 'hnl-sea', 'ホノルルの崖は海'),
        ('bangkok', 'kpier', None, 'bkk-river', 'バンコクの船着き場は川'), ('bangkok', 'kcafe', None, 'bkk-market', 'バンコクの屋台'),
        ('zurich', 'ztram', None, 'zur-street', 'チューリッヒのトラムは街'), ('london', 'utube', None, 'metro', 'ロンドンの地下鉄')]
for page, pid, vid, want, why in WANT:
    got = key_of(page, pid, vid)
    ok(got == want, 'D %s → %s(%s)' % (pid, want, why), got)
# 旧218(ナイロビのホテルまわり5場面の会話は文字だけ)は「声」の決まり。環境音はその5場面でも鳴る(声ではないため)
ok(AD.PLACE['hsong'] == 'lounge' and AD.PLACE['hroom'] == 'room', 'D 旧218の5場面(ロビー・部屋・プール・バー・歌)はロビーと部屋の静かな音')

# ---- 生成ページの文字 ----
for p in PAGES:
    h = open(os.path.join(ROOT, 'tour', p, 'index.html'), encoding='utf-8').read()
    ok('var PREF={bgm:70,amb:1,' in h, 'S %s: PREF.amb のはじめは 1(ON)' % (p or 'nairobi'))
    ok("if(window.__ambSync)window.__ambSync()}" in h, 'F %s: 「おんがく」のつまみを動かすと環境音も合わせる' % (p or 'nairobi'))
    ok("src:''" not in h.split('場面の環境音(タスク236')[-1][:4000], 'D %s: 音源のない古い表(028)が残っていない' % (p or 'nairobi'))

# ---- A: 音のファイル ----
met = json.load(open(os.path.join(ROOT, 'tour-src', 'amb236_metrics.json'), encoding='utf-8'))
ok(set(met) == set(AD.SOUNDS), 'A 記録(amb236_metrics.json)に全部の音がある')
total = 0
for k, m in sorted(met.items()):
    P = AD.period_of(k)
    total += m['bytes']
    ok(os.path.getsize(os.path.join(AMBDIR, k + '.mp3')) == m['bytes'], 'A %s: ファイルの大きさが記録と同じ(作り直した音と同じもの)' % k)
    ok(abs(m['seconds'] - (P + 2 * AD.PAD)) < 0.08, 'A %s: 長さ %.1f秒 = 1周 %d秒 + のりしろ 0.6秒' % (k, m['seconds'], P))
    ok(-46.5 <= m['rms_db'] <= -34.0, 'A %s: 1周の音の大きさ %.1f dBFS(-46〜-34)' % (k, m['rms_db']))
    ok(m['peak_db'] <= -14.0, 'A %s: いちばん大きい瞬間 %.1f dBFS(-14以下)' % (k, m['peak_db']))
    ok(m['above4k'] < 0.001, 'A %s: 4kHz より上はほぼ無し(%.5f)' % (k, m['above4k']))
    ok(m['seam_corr'] > 0.97, 'A %s: つなぎ目の前後が同じ形(%.3f)' % (k, m['seam_corr']))
ok(total < 12 * 1024 * 1024, 'A 全部で %.1f MB(12MB 未満)' % (total / 1048576.0))
if shutil.which('ffmpeg'):
    import amb236_gen as GEN
    for k in ['hnd-terminal', 'rvn-snow', 'hnl-sea', 'cabin', 'room']:
        m2 = GEN.measure(k, os.path.join(AMBDIR, k + '.mp3'))
        ok(abs(m2['rms_db'] - met[k]['rms_db']) < 0.05 and abs(m2['peak_db'] - met[k]['peak_db']) < 0.05 and abs(m2['seam_corr'] - met[k]['seam_corr']) < 0.002,
           'A %s: ファイルを読み直しても記録と同じ' % k, (m2, met[k]))
else:
    print('(ffmpeg が無いので、音のファイルの読み直しは省略)')

print('\n%d件中 %d件 FAIL' % (count[0], len(fails)) if fails else '\n%d件 全部OK' % count[0])
sys.exit(1 if fails else 0)
