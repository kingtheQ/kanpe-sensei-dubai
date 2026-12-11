# -*- coding: utf-8 -*-
# タスク182: 175と同じ式で、場面ごとの発話行・音声の推定秒を数える。使い方: python3 -I measure182.py <repo> <scene...>
import sys, re, os, json
repo = sys.argv[1]; ids = sys.argv[2:]
sys.path.insert(0, os.path.join(repo, 'tour-src'))
os.chdir(os.path.join(repo, 'tour-src'))
import data, cmudict
CD = cmudict.dict()
def syl(w):
    w = re.sub(r"[^a-z']", '', w.lower())
    if not w: return 0
    if w in CD: return sum(1 for p in CD[w][0] if p[-1].isdigit())
    return max(1, len(re.findall(r'[aeiouy]+', w)))
def stats(text):
    t = text.replace('*', '')
    ws = re.findall(r"[A-Za-z']+", t)
    ns = max(1, len(re.findall(r'[.!?…]+', t)))
    return len(ws), sum(syl(w) for w in ws), ns
def voice_sec(text, speed):
    w, s, n = stats(text)
    return s / (4.0 * speed) + 0.3 * n
out = {}
D = {x['id']: x for x in data.D}
for i in ids:
    x = D.get(i)
    if not x: out[i] = None; continue
    npc = []; me = []
    for p in x['pairs']:
        npc.append(p['n'])
        if p.get('opts'):
            me.append(p['opts'][0]['y'])   # 選択は2択。長さは1つ目で数える(2択の語数の差は小さい)
            npc.append(p['opts'][0]['rep'][0])
        else:
            me.append(p['y'])
    nv = sum(voice_sec(t, .95) for t in npc); mv = sum(voice_sec(t, .90) for t in me)
    out[i] = dict(rounds=len(x['pairs']), npc_lines=len(npc), my_lines=len(me), words=sum(stats(t)[0] for t in npc + me),
                  syll=sum(stats(t)[1] for t in npc + me), voice_sec=round(nv + mv, 1))
print(json.dumps(out, ensure_ascii=False))
