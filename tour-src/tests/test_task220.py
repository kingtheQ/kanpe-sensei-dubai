# -*- coding: utf-8 -*-
"""タスク220(恒常テスト・ブラウザ不要): タイトル直後の説明文(オープニングの字幕 OPENING_LINES)に Azure の自然な女性の声。字幕の枠はタイトルと重ならない。
  キング指摘 2026-12-14:「タイトル直後の説明文(『キングの使命は、聞こえた英語をひたすら声に出すこと。』など)に、女性のAzureの自然な声をつけてください。
  機械音にはしないでください。あわせて、文字の枠がタイトルに被っているので、タイトルと重ならない位置まで下に下げてください。」
  world/index.html の部品をそのまま node で動かす(tests/narr220_harness.js。Azure・<audio>・ブラウザの読み上げは記録係の作り物):
    V1 Azure が使えるとき: 説明の6行すべてを ja-JP-NanamiNeural(日本語・女性のニューラル音声)で読み、読み終わってから次の行へ進む。最後まで行く
    V2 中継の失敗・403・SDKが読めない・合成の失敗・再生できない・音を切っている・声の音量0・?azv=off: 声なしの字幕だけで6行最後まで進む
    V3 どの場合も、ブラウザの機械の読み上げ(speechSynthesis / SpeechSynthesisUtterance)は1回も使わない
    V4 タップで次の行(読んでいる声は止める)・途中で止めたら声も止まり、そのあと鳴らない
    V5 キーはページに置かない。トークンは既存の中継(relay-url.txt の1か所)の /token。SDK は voice.js と同じ URL・SRI。新しい外部サービスなし
    P1 タイトル画面では、枠の上端=ロゴの下端+14px(「すすむ」の窓にかかるときだけ上げる。ロゴの下端+4px より上には行かない)。タイトル以外の画面は CSS のまま
    P2 CSS の式(タイトル画面): いろいろな画面の大きさ(320×538 ほか)で、枠の上端がタイトルの下端より下・枠の下端が「すすむ」の窓より上
    P3 world/index.html の部品は narr220.js から作ったもの(build.py が同じ関数で入れる)
  ブラウザでの見え方・実際の Azure の音(実機)はここでは確かめられない(未確認)。
  実行: python3 -I -B tour-src/tests/test_task220.py"""
import json, math, os, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
SRC = os.path.join(ROOT, 'tour-src')
fails = []; passed = []
def ok(c, m, info=''):
    passed.append(m)
    print(('OK   ' if c else 'FAIL ') + m + ('' if c or info == '' else '  ' + str(info)[:500]))
    if not c: fails.append(m)

W = open(os.path.join(ROOT, 'world', 'index.html'), encoding='utf-8').read()
LINES = re.findall(r"'([^']*)'", re.search(r"var OPENING_LINES=\[(.*?)\];", W, re.S).group(1))
ok(len(LINES) == 3 and LINES[0] == 'ようこそ、空港えいご物語へ！' and LINES[-1] == '楽しんで、いってらっしゃい！', 'V0 説明は3行(2026-12-21 羽田の短縮 候補3。あいさつ・あなたはキング・いってらっしゃい)', LINES)
VOICE = 'ja-JP-AoiNeural'   # 2026-12-21(キング決定): Nanami → Aoi・速さ1.15・ピッチ+5%

r = subprocess.run(['node', os.path.join(HERE, 'narr220_harness.js'), ROOT], capture_output=True, text=True, timeout=600)
ok(r.returncode == 0, 'H0 部品を node で動かせた', r.stderr[-600:] + r.stdout[-300:])
if r.returncode:
    print('NG %d' % len(fails)); sys.exit(1)
D = json.loads(r.stdout.strip().splitlines()[-1])

s1 = D['s1']
want = ['<speak version="1.0" xmlns="http://www.w3.org/2001/10/synthesis" xml:lang="ja-JP"><voice name="%s"><prosody rate="+15%%" pitch="+5%%">%s</prosody></voice></speak>' % (VOICE, t) for t in LINES]
ok(s1['lines'] == LINES and s1['done'] == 1 and s1['hiddenAtEnd'], 'V1a 6行が順に出て、最後まで行き、枠が閉じる', s1['lines'])
ok(s1['ssml'] == want, 'V1b 6行すべてを %s(xml:lang ja-JP・女性)で合成する' % VOICE, s1['ssml'])
ok(s1['plays'] == len(LINES) and s1['playTimes'][1:] == s1['times'][1:], 'V1c 全行とも声が鳴り、2行目からは字幕が出たときに声が鳴る', (s1['playTimes'], s1['times']))
gaps = [b - a for a, b in zip(s1['times'], s1['times'][1:])]
ok(all(g == 1500 + 350 for g in gaps[1:]), 'V1d 声が出た行は、読み終わり(音の長さ1500ms)+間350msで次の行へ(時間で先へ行かない)', gaps)
ok(s1['vol'] == [1] * len(LINES), 'V1e 音量は設定の声(既定100)', s1['vol'])
ok(s1['chant'] == [True], 'V1f 説明のあいだタイトルの歌は一時停止(今までどおり)', s1['chant'])
ok(s1['errs'] == [], 'V1g エラーなし', s1['errs'])

for nm, what in [('s2', '中継に届かない'), ('s3', '中継が403'), ('s4', 'SDKが読めない'), ('s5', '合成の失敗'), ('s6', '再生できない'),
                 ('s7', 'タイトルの音を切っている'), ('s8', '声の音量0'), ('s9', '?azv=off')]:
    x = D[nm]
    ok(x['lines'] == LINES and x['done'] == 1 and x['errs'] == [], 'V2 %s: 声なしの字幕だけで6行最後まで進む' % what, x)
    ok(x['native'] == 0, 'V3 %s: 機械の読み上げ(speechSynthesis)を使わない' % what, x['native'])
    if nm in ('s2', 's3', 's4', 's5'):
        ok(x['plays'] == 0 and x['fetch'] <= 1, 'V2 %s: 音は鳴らさない・中継へは1回だけ(2回失敗したら60秒は試さない)' % what, x)
    if nm in ('s7', 's8', 's9'):
        ok(x['plays'] == 0 and x['fetch'] == 0, 'V2 %s: 中継にも Azure にも送らない' % what, x)
ok(s1['native'] == 0, 'V3 Azure が使えるときも、機械の読み上げは使わない', s1['native'])
ok(D['s10']['paused'] >= 1 and D['s10']['line'] == LINES[1] and D['s10']['plays'] == 2, 'V4a タップで、読んでいる声を止めて次の行を読む', D['s10'])
ok(D['s11']['pz'] >= 1 and D['s11']['after'] == D['s11']['p0'] and D['s11']['hidden'], 'V4b 止めたら声も止まり、そのあと鳴らない', D['s11'])

# V5 キー・中継・SDK
nv = W[W.index('/*NARRV-BEGIN*/'):W.index('/*NARRV-END*/')]
flow = W[W.index('var OPENING_LINES=['):W.index("window.addEventListener('pagehide',stopOpeningNarration);")]
relay = [l.strip() for l in open(os.path.join(SRC, 'relay-url.txt'), encoding='utf-8') if l.strip() and not l.strip().startswith('#')][0].rstrip('/')
voicejs = open(os.path.join(SRC, 'voice.js'), encoding='utf-8').read()
sdk_url = re.search(r"^var SDK_URL='([^']+)';", voicejs, re.M).group(1); sdk_sri = re.search(r"^var SDK_SRI='([^']+)';", voicejs, re.M).group(1)
ok(s1['fetch'] == [relay + '/token'], 'V5a トークンは既存の中継(relay-url.txt)の /token から', s1['fetch'])
ok(s1['sdk'] == [['sdk_script', sdk_url, True]] and ('SDK_SRI=' + json.dumps(sdk_sri)) in nv, 'V5b Speech SDK は voice.js と同じ URL と SRI(改ざん検査つき)', s1['sdk'])
ok(not re.search(r'Ocp-Apim-Subscription-Key|subscriptionKey|fromSubscription|\b[0-9a-f]{32}\b', nv, re.I), 'V5c ページにキー(鍵)を置かない')
hosts = set(re.findall(r'https://([A-Za-z0-9.-]+)', nv))
ok(hosts == {relay.split('/')[2], sdk_url.split('/')[2]}, 'V5d 外へ出る先は既存の中継と SDK の配布元だけ', hosts)
ok(not re.search(r'speechSynthesis\.|SpeechSynthesisUtterance\(|sayNative\(', nv + flow), 'V3b 部品と説明の流れに機械の読み上げの呼び出しがない')
ok(re.search(r"var NV_VOICE='ja-JP-AoiNeural',NV_LANG='ja-JP',NV_RATE='\+15%',NV_PITCH='\+5%';", nv) is not None, 'V5e 声名は部品の1か所(NV_VOICE)')

# P1 枠の位置(スクリプト)
p = D['s12']
ok(p['a'] == '124px', 'P1a タイトル画面: ロゴの下端110px → 枠の上端124px(+14)', p)
ok(p['b'] == '154px' and p['c'] == '154px', 'P1b 「すすむ」の窓にかかるときは上げるが、ロゴの下端+4px より上には行かない', p)
ok(p['d'] == '', 'P1c タイトル以外の画面(設定でせつめいを みる)は CSS のまま', p)

# P2 CSS の式(タイトル画面)。.logo の top 7%・h1 は min(11.4vw,50px)×1.15・p は上12px+min(3.7vw,15px)×行の高さ(約1.45)
m = re.search(r"#sTitle:not\(\[hidden\]\) ~ \.narrsub\{top:calc\(env\(safe-area-inset-top,0px\) \+ 7vh \+ min\(11\.4vw,50px\)\*1\.15 \+ 12px \+ min\(3\.7vw,15px\)\*1\.6 \+ 14px\);top:calc\(env\(safe-area-inset-top,0px\) \+ 7dvh \+", W)
ok(m is not None, 'P2a タイトル画面用の枠の位置(CSS)がある')
ok(W.index('id="sTitle"') < W.index('id="narrSub"') and W.index('id="narrSub"') < W.index('<script>'), 'P2b 枠(#narrSub)は #sTitle より後ろの兄弟(CSS の ~ が効く)')
ok(re.search(r"\.logo\{position:absolute;left:0;right:0;top:calc\(env\(safe-area-inset-top,0px\) \+ 7%\)", W) and 'font-size:min(11.4vw,50px);line-height:1.15' in W and 'margin:12px 0 0;font-size:min(3.7vw,15px)' in W,
   'P2c 式の前提(ロゴの位置・大きさ)が今のまま')
LONG = max(len(t) for t in LINES)
for (w, h) in [(320, 538), (320, 568), (360, 640), (375, 667), (390, 844), (414, 896), (430, 900), (768, 1024), (1280, 720)]:
    def mn(a, b): return min(a, b)
    logo_bottom = .07 * h + mn(.114 * w, 50) * 1.15 + 12 + mn(.037 * w, 15) * 1.45
    top = .07 * h + mn(.114 * w, 50) * 1.15 + 12 + mn(.037 * w, 15) * 1.6 + 14
    inner = w - 32 - 10 - 32                     # 枠の左右16px・二重線5px×2・内側16px×2
    rows = math.ceil(LONG * 20 / inner)          # 20pxの字・行の高さ1.6
    box_h = max(96, 10 + 28 + rows * 32)
    cmd_top = h - 16 - (10 + 16 + 48)            # 「すすむ」の窓
    ok(top >= logo_bottom + 12 and top + box_h <= cmd_top - 8, 'P2d %d×%d: 枠 %d〜%dpx・タイトルの下端 約%dpx・すすむの窓 %dpx' % (w, h, top, top + box_h, logo_bottom, cmd_top))

# P3 部品は narr220.js から作ったもの
sys.path.insert(0, SRC)
import narr220_inject
ok(nv == '/*NARRV-BEGIN*/' + narr220_inject.render(relay), 'P3a world の部品 = narr220.js(中継とSDKを差しこんだもの)')
b = open(os.path.join(SRC, 'build.py'), encoding='utf-8').read()
ok('narr220_inject.inject(_w, relay_url())' in b, 'P3b build.py が同じ関数で入れる')
ok("$('startBtn').addEventListener('click',function(){jingle();openCmd();try{NARRV.warm()}catch(e){}});" in W, 'P3c 「タップして はじめる」でトークンと SDK だけ先に用意(合成は説明が始まってから)')

print(('OK all %d' % len(passed)) if not fails else 'NG %d / %d' % (len(fails), len(passed)))
sys.exit(1 if fails else 0)
