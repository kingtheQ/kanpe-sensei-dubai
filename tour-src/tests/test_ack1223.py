# -*- coding: utf-8 -*-
"""2026-12-23(キング決定): ドーハの会話の途中の相づちから、硬い4語(Understood. / Very well. / Noted. / Certainly.)を外す(ack1223_data.py)。
ブラウザ不要(node で相づちの選び方だけを動かす)。
  (1) 作ったドーハのページ: 砕けた人物の場面に ackSoft の印・審査官など(KEEP)には印なし
  (2) ほかの都市のページには印なし(今回はドーハだけ)
  (3) 相づちの表(THANKS)は今までどおり11語
  (4) 選び方: 印のある場面で 3000回選んでも硬い4語が出ない。印のない場面では今までどおり出る
使い方: python3 -I -B tour-src/tests/test_ack1223.py"""
import os, re, sys, json, glob, subprocess
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); SRC = os.path.dirname(HERE); ROOT = os.path.dirname(SRC)
sys.path.insert(0, SRC)
import ack1223_data as A
bad = []
def chk(name, ok, detail=''):
    print(('OK  ' if ok else 'NG  ') + name + ((' ' + str(detail)) if detail and not ok else ''))
    if not ok: bad.append(name)

def dlg(path):
    s = open(path, encoding='utf-8').read(); D = {}
    for m in re.finditer(r'var TOURDLG=(\{.*\});\n', s): D.update(json.loads(m.group(1)))
    return s, D

doha_s, DD = dlg(os.path.join(ROOT, 'tour', 'doha', 'index.html'))
doh = {v: d for v, d in DD.items() if v.startswith('doh_')}
chk('ドーハの場面を読めた(40以上)', len(doh) >= 40, len(doh))
soft = sorted(v for v, d in doh.items() if d.get('ackSoft'))
chk('砕けた人物の場面に印(タクシー・SIMの列・メトロ・スーク・屋台)', all(v in soft for v in ('doh_taxi', 'doh_sim2', 'doh_metro', 'doh_city_s1', 'doh_city_t1', 'doh_bag2')), [v for v in ('doh_taxi', 'doh_sim2', 'doh_metro', 'doh_city_s1', 'doh_city_t1', 'doh_bag2') if v not in soft])
chk('審査官・税関・夜のフロントには印なし', all(v in doh and not doh[v].get('ackSoft') for v in A.KEEP), [v for v in A.KEEP if v not in doh or doh[v].get('ackSoft')])
chk('ドーハで印のない場面は KEEP だけ', sorted(v for v, d in doh.items() if not d.get('ackSoft')) == sorted(A.KEEP), sorted(set(v for v, d in doh.items() if not d.get('ackSoft')) ^ set(A.KEEP)))

others = [f for f in [os.path.join(ROOT, 'tour', 'index.html')] + sorted(glob.glob(os.path.join(ROOT, 'tour', '*', 'index.html'))) if '/doha/' not in f.replace(os.sep, '/')]
marked = []
for f in others:
    s, D = dlg(f)
    marked += [(os.path.basename(os.path.dirname(f)), v) for v, d in D.items() if d.get('ackSoft') and not v.startswith('doh_')]
chk('ほかの都市の場面には印なし', not marked, marked[:5])
chk('相づちの表は今までどおり11語', 'var THANKS=["Okay.","Sure.","I see.","Right.","Got it.","Of course.","All right.","Understood.","Very well.","Certainly.","Noted."];' in doha_s)

# ---- (4) 選び方を node で動かす ----
m = re.search(r'(var THANKS=\["Okay\..*?)\n/\* タスク143', doha_s, re.S)
chk('相づちの部品をページから切り出せた', bool(m and 'pickAck0' in m.group(1) and 'ACKSOFT1223' in m.group(1)))
if m:
    js = m.group(1) + r"""
var G={scene:{d:{},turns:[{npc:'Hello.'},{npc:'Where to?'}]},ti:0};
function run(soft){G.scene.d=soft?{ackSoft:1}:{};var c={};for(var i=0;i<3000;i++){var a=pickAck();c[a]=(c[a]||0)+1}return c}
console.log(JSON.stringify({soft:run(true),plain:run(false)}));
"""
    try:
        out = subprocess.run(['node', '-e', js], capture_output=True, text=True, timeout=60)
        R = json.loads(out.stdout.strip().splitlines()[-1])
    except Exception as e:
        R = None; chk('node で動いた', False, repr(e)[:200])
    if R:
        stiff = set(A.SOFT_OUT)
        chk('印のある場面: 3000回で硬い4語が0回', not (stiff & set(R['soft'])), {k: R['soft'][k] for k in stiff & set(R['soft'])})
        chk('印のある場面: ほかの7語は出る(6語以上)', len(set(R['soft']) - stiff) >= 6, R['soft'])
        chk('印のない場面: 今までどおり硬い語も出る', len(stiff & set(R['plain'])) >= 3, R['plain'])
        chk('相づちは表の中の語だけ', set(R['soft']) | set(R['plain']) <= set(["Okay.", "Sure.", "I see.", "Right.", "Got it.", "Of course.", "All right.", "Understood.", "Very well.", "Certainly.", "Noted."]))

print('ack1223:', 'OK' if not bad else 'NG ' + ', '.join(bad))
sys.exit(1 if bad else 0)
