import sys, json, numpy as np, soundfile as sf, sherpa_onnx as so
sys.path.insert(0, '/home/claude/work'); sys.argv=['x']; import gen
from probe_f0 import f0
T = "Good evening. Welcome to the airport. Please show me your passport."
res = {}
for eng, ids in [('kitten', range(8)), ('kokoro019', range(11)), ('piper_libritts', range(0, 904, 11))]:
    t = gen.mk(eng)
    for sid in ids:
        g = so.GenerationConfig(); g.sid = sid
        a = t.generate(T, g); x = np.array(a.samples)
        res[f'{eng}:{sid}'] = round(f0(x, a.sample_rate)); print(eng, sid, res[f'{eng}:{sid}'], flush=True)
for r in ['bria', 'loona']:
    x, sr = sf.read(f'/tmp/models/x/sherpa-onnx-pocket-tts-int8-2026-01-26/sherpa-onnx-pocket-tts-int8-2026-01-26/test_wavs/{r}.wav', dtype='float32')
    x = x if x.ndim == 1 else x[:, 0]; print('ref', r, sr, round(len(x)/sr,1), 's F0', round(f0(x, sr)))
json.dump(res, open('f0b.json', 'w'))
