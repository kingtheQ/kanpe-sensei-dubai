#!/usr/bin/env python3
"""国の名前の英語の声(仮)。使い方: python3 make_voice.py <Kokoro のフォルダ> <出力先>
 声: Kokoro v1.0 (Apache-2.0。k2-fsa/sherpa-onnx の GitHub リリース kokoro-multi-lang-v1_0)。発音は IPA を手で書いた。"""
import sys, os, subprocess
import numpy as np, onnxruntime as ort
D, OUT = sys.argv[1], sys.argv[2]
TOK = {}
for l in open(os.path.join(D, 'tokens.txt'), encoding='utf-8'):
    k = l.rstrip('\n').rsplit(' ', 1); TOK[k[0] if k[0] else ' '] = int(k[1])
VO = np.fromfile(os.path.join(D, 'voices.bin'), dtype=np.float32).reshape(54, 510, 1, 256); HEART = 3
S = ort.InferenceSession(os.path.join(D, 'model.onnx'))
W = {'JPN': 'ʤəpˈæn', 'THA': 'tˈIlˌænd', 'IND': 'ˈɪndiə', 'EGY': 'ˈiʤəpt', 'TUR': 'tˈɜɹki', 'GRC': 'ɡɹˈiːs', 'ITA': 'ˈɪTəli', 'FRA': 'fɹˈæns', 'ESP': 'spˈAn', 'MAR': 'məɹˈɑkˌO',
     'ARG': 'ˌɑɹʤəntˈinə', 'CHL': 'ʧˈɪli', 'BOL': 'bəlˈɪviə', 'PER': 'pəɹˈu', 'MEX': 'mˈɛksəkˌO', 'USA': 'ðə junˈITᵻd stˈAts', 'KEN': 'kˈɛnjə', 'QAT': 'kətˈɑɹ', 'FIN': 'fˈɪnlənd', 'CHE': 'swˈɪtsəɹlənd',
     'DEU': 'ʤˈɜɹməni', 'GBR': 'ðə junˈITᵻd kˈɪŋdəm', 'PRT': 'pˈɔɹʧəɡəl', 'NZL': 'nˌu zˈilənd', 'AUS': 'ɔstɹˈAljə', 'NPL': 'nəpˈɔl', 'TZA': 'tˌænzənˈiə', 'ZMB': 'zˈæmbiə', 'NAM': 'nəmˈɪbiə', 'ZAF': 'sˌWθ ˈæfɹəkə',
     'BRA': 'bɹəzˈɪl', 'ECU': 'ˈɛkwədˌɔɹ', 'CAN': 'kˈænədə', 'KOR': 'sˌWθ kəɹˈiə', 'VNM': 'viˌɛtnˈɑm', 'KHM': 'kæmbˈOdiə', 'UZB': 'ʊzbˈɛkəstˌæn', 'JOR': 'ʤˈɔɹdən', 'HUN': 'hˈʌŋɡəɹi', 'CZE': 'ʧˈɛkiˌə', 'ISL': 'ˈIslənd', 'CUB': 'kjˈubə'}
for a, ph in W.items():
    ids = [TOK[c] for c in ph + '!']
    x = S.run(None, {'tokens': np.array([[0] + ids + [0]], np.int64), 'style': VO[HEART][len(ids)], 'speed': np.array([.92], np.float32)})[0].reshape(-1).astype(np.float64)
    on = np.flatnonzero(np.abs(x) > .02 * np.abs(x).max()); x = x[max(0, on[0] - 1600):on[-1] + 1900]; x[:240] *= np.linspace(0, 1, 240); x[-1200:] *= np.linspace(1, 0, 1200)
    x *= .13 / np.sqrt(np.mean(x[np.abs(x) > .02 * np.abs(x).max()] ** 2)); x = np.clip(x, -.95, .95); p = os.path.join(OUT, a.lower() + '.mp3')
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'f32le', '-ar', '24000', '-ac', '1', '-i', '-', '-c:a', 'libmp3lame', '-b:a', '48k', p], input=x.astype(np.float32).tobytes(), check=True); print(a, round(len(x) / 24000, 2), '秒', os.path.getsize(p))
