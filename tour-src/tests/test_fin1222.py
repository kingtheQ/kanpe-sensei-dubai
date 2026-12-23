# -*- coding: utf-8 -*-
"""2026-12-22夜(キング実機・ドーハ本番): 会話の最後の、相手の締めの一言(fin1222_data.py / fin1222.js)。ブラウザ不要。
  (1) 表の決まり: 締めは3語まで・硬い一言(Got it. / Understood. / Very well. / Noted. / Certainly.)を使わない
  (2) キングが実機で聞いた2場面: タクシー乗り場(前 Got it.)・SIMの列のとなりの人(前 Understood.)
  (3) 最後の相手がルルの場面は言わない('')。選択肢・相手の一言で終わる場面、窓口・羽田(日本語)は決めない(今までどおり)
  (4) 作ったページ: 全都市の場面に fin が入っている・最後の番だけ使う処理が入っている・途中の番の相槌の表は変えていない
  (5) 台本(相手の台詞・キングの台詞)は変えていない = 締めは台本の外(fin)だけ
使い方: python3 -I -B tour-src/tests/test_fin1222.py"""
import os, re, sys, json, glob
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); SRC = os.path.dirname(HERE); ROOT = os.path.dirname(SRC)
sys.path.insert(0, SRC)
import fin1222_data as F
bad = []
def chk(name, ok, detail=''):
    print(('OK  ' if ok else 'NG  ') + name + ((' ' + str(detail)) if detail and not ok else ''))
    if not ok: bad.append(name)

# ---- (1) 表の決まり ----
allc = list(F.EXPLICIT.values()) + [c for r in F.RULES.values() for l in r.values() for c in l] + [c for r in F.LOCAL.values() for l in r.values() for c in l]
chk('締めは3語まで(長さを増やさない)', all(len(c.split()) <= F.MAXWORDS for c in allc), [c for c in allc if len(c.split()) > F.MAXWORDS])
chk('硬い一言を締めに使わない', not [c for c in allc if any(s in c.lower() for s in F.STIFF)], [c for c in allc if any(s in c.lower() for s in F.STIFF)])
chk('台詞の種類: お礼・別れ・おやすみ・願い・質問', [F.cue_type(x) for x in ('Thank you. Good night!', 'I will. Thank you for your help.', 'Thank you. Goodbye!', 'Have a safe trip!', 'Could you wrap it, please?', 'Mmm. They are delicious!')] == ['night', 'thanks', 'bye', 'wish', 'q', 'other'])
chk('人物の種類', [F.role_of(w) for w in ('Immigration officer', 'Front desk', 'Tea seller', 'Taxi driver', 'Traveler', 'Teacher', 'Announcement')] == ['officer', 'staff', 'shop', 'driver', 'peer', 'teacher', 'ghost'])

# ---- (4) 作ったページ ----
D = {}; pages = [os.path.join(ROOT, 'tour', 'index.html')] + sorted(glob.glob(os.path.join(ROOT, 'tour', '*', 'index.html')))
srcs = {}
for f in pages:
    s = open(f, encoding='utf-8').read(); srcs[f] = s
    for m in re.finditer(r'var TOURDLG=(\{.*\});\n', s): D.update(json.loads(m.group(1)))
fin = dict((v, d['fin']) for v, d in D.items() if 'fin' in d)
chk('全ページの場面を読めた(800以上)', len(D) >= 800, len(D))
chk('締めの入った場面が600以上', len(fin) >= 600, len(fin))
game = [f for f in pages if not any(x in f.replace(os.sep, '/') for x in ('/ending/', '/maptest/'))]   # ending=終わりの場面だけ・maptest=本編とつながっていない試作
chk('全都市のページに、最後の番だけ締めを使う処理', all('function fin1222()' in srcs[f] and "f1222!=null?f1222:(ackSkip()?'':pickAck())" in srcs[f] for f in game), [f for f in game if 'function fin1222()' not in srcs[f]])
chk('途中の番の相槌の表は今までどおり', all('var THANKS=["Okay.","Sure.","I see.","Right.","Got it.","Of course.","All right.","Understood.","Very well.","Certainly.","Noted."];' in srcs[f] for f in game))
chk('ページの締めも3語まで・硬い一言なし', not [(v, c) for v, c in fin.items() if len(c.split()) > 3 or any(s in c.lower() for s in F.STIFF)], [(v, c) for v, c in fin.items() if len(c.split()) > 3 or any(s in c.lower() for s in F.STIFF)][:5])

# ---- (2) キングが聞いた2場面 ----
chk('タクシー乗り場の締め(前は Got it.)', fin.get('doh_taxi') == 'Good night, sir.', fin.get('doh_taxi'))
chk('SIMの列のとなりの人の締め(前は Understood.)', fin.get('doh_sim2') == 'Anytime!', fin.get('doh_sim2'))
doh = [v for v in D if v.startswith('doh_') and F._last(D[v]) and not (F._last(D[v])[1].get('opts') or F._last(D[v])[1].get('rep'))]
chk('ドーハの、台詞で終わる場面はぜんぶ締めが決まっている', all(v in fin for v in doh), [v for v in doh if v not in fin])

# ---- (3) 言わない場面・決めない場面 ----
lulu = [v for v, d in D.items() if F._last(d) and (F._last(d)[0].get('cx') or {}).get('sp') == 'lulu' and not (F._last(d)[1].get('opts') or F._last(d)[1].get('rep')) and not d.get('win')]
chk('最後の相手がルルの場面は言わない', lulu and all(fin.get(v) == '' for v in lulu), [v for v in lulu if fin.get(v) != ''][:5])
skip = [v for v, d in D.items() if F._last(d) and (F._last(d)[1].get('opts') or F._last(d)[1].get('rep') or d.get('win') or d.get('ja'))]
chk('選択肢・相手の一言で終わる場面、窓口・羽田は決めない', skip and not [v for v in skip if v in fin], [v for v in skip if v in fin][:5])
nostiff = [(v, c) for v, c in fin.items() if re.match(r'^(got it|understood|very well|noted|certainly)\b', c, re.I)]
chk('締めが硬い一言で始まる場面なし', not nostiff, nostiff[:5])

# ---- (5) 台本は変えていない: 相手の最後の台詞と締めが別物(締めは台本の行に入れていない) ----
dup = [v for v, c in fin.items() if c and F._last(D[v]) and F._last(D[v])[0].get('n', '').strip().endswith(c)]
chk('締めを台本の行に書き足していない', not [v for v in fin if any(l.get('fin') for l in D[v].get('lines', []))])
chk('相手の直前の台詞の終わりと同じ言葉をくり返さない', len(dup) <= 3, dup[:8])

print('NG %d' % len(bad) if bad else 'ALL OK')
sys.exit(1 if bad else 0)
