# -*- coding: utf-8 -*-
"""タスク132: Travel Together の行タイミング表の下書きを作る(初版の概算)。
使い方: python3 -I analyze_travel_together132.py <伴奏wav> <歌入りwav(song-chant.mp3 を wav にしたもの)>
やり方: 歌入りから伴奏を引き(ずれ -23ms を合わせる)、残った声のエネルギー(10msごと)を出す。声のかたまりの始まりを並べ、小節のまとまり(拍の格子)にそろえて21行に割る。
出てくる数字は目安。ktv_data.py の表の数字だけを直せば、あとから合わせられる。"""
import sys, wave, numpy as np
def rd(p):
    w = wave.open(p); d = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32) / 32768
    return d.reshape(-1, w.getnchannels()).mean(1), w.getframerate()
inst, sr = rd(sys.argv[1]); ch, sr2 = rd(sys.argv[2]); assert sr == sr2
sh = int(sr * 0.023); ch = np.concatenate([np.zeros(sh, np.float32), ch])      # 歌入りが23ms早い分を合わせる
n = min(len(inst), len(ch)); voc = ch[:n] - inst[:n] * (np.dot(ch[:n], inst[:n]) / np.dot(inst[:n], inst[:n]))
hop = sr // 100; env = np.array([np.sqrt(np.mean(voc[i:i + hop * 2] ** 2)) for i in range(0, n - hop * 2, hop)])
thr = max(env.max() * 0.08, 0.004); on = env > thr
segs = []; i = 0
while i < len(on):
    if on[i]:
        j = i
        while j < len(on) and (on[j] or (j + 12 < len(on) and on[j:j + 12].any())): j += 1
        segs.append((round(i / 100, 2), round(j / 100, 2))); i = j
    else: i += 1
for k, s in enumerate(segs): print(k, s)
