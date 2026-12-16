#!/usr/bin/env python3
"""同じ台詞を、各オープンソースTTSで合成し、速さ(RTF)を測る。
使い方: python3 -I gen.py <engine> <outdir>   (lines.json は同じフォルダ)
engine: kokoro1 kokoro019 piper_vctk piper_libritts piper_lessac pocket supertonic kitten
"""
import sys, os, json, time
import numpy as np, soundfile as sf, sherpa_onnx as so

M = '/tmp/models/x'
HERE = os.path.dirname(os.path.abspath(__file__))
LINES = json.load(open(os.path.join(HERE, 'lines.json')))
PLAN = json.load(open(os.path.join(HERE, 'plan.json'))) if os.path.exists(os.path.join(HERE, 'plan.json')) else {}   # engine -> {azure_voice: {sid/ref, label}}

def D(name):
    p = os.path.join(M, name, name)
    return p

def mk(engine, variant=None):
    nt = 2
    if engine == 'kokoro1':
        d = D('kokoro-multi-lang-v1_0')
        lex = 'lexicon-gb-en.txt' if variant == 'gb' else 'lexicon-us-en.txt'
        k = so.OfflineTtsKokoroModelConfig(model=d+'/model.onnx', voices=d+'/voices.bin', tokens=d+'/tokens.txt',
                                          data_dir=d+'/espeak-ng-data', lexicon=d+'/'+lex, dict_dir=d+'/dict')
        m = so.OfflineTtsModelConfig(kokoro=k, num_threads=nt, provider='cpu')
    elif engine == 'kokoro019':
        d = D('kokoro-en-v0_19')
        k = so.OfflineTtsKokoroModelConfig(model=d+'/model.onnx', voices=d+'/voices.bin', tokens=d+'/tokens.txt', data_dir=d+'/espeak-ng-data', lexicon='/tmp/models/lexicon-en-us.txt')
        m = so.OfflineTtsModelConfig(kokoro=k, num_threads=nt, provider='cpu')
    elif engine.startswith('piper'):
        nm = {'piper_vctk': 'vits-piper-en_GB-vctk-medium', 'piper_libritts': 'vits-piper-en_US-libritts_r-medium',
              'piper_lessac': 'vits-piper-en_US-lessac-medium', 'piper_alan': 'vits-piper-en_GB-alan-medium'}[engine]
        d = D(nm); f = [x for x in os.listdir(d) if x.endswith('.onnx')][0]
        v = so.OfflineTtsVitsModelConfig(model=d+'/'+f, tokens=d+'/tokens.txt', data_dir=d+'/espeak-ng-data')
        m = so.OfflineTtsModelConfig(vits=v, num_threads=nt, provider='cpu')
    elif engine == 'pocket':
        d = D('sherpa-onnx-pocket-tts-int8-2026-01-26')
        p = so.OfflineTtsPocketModelConfig(lm_flow=d+'/lm_flow.int8.onnx', lm_main=d+'/lm_main.int8.onnx', encoder=d+'/encoder.onnx',
                                           decoder=d+'/decoder.int8.onnx', text_conditioner=d+'/text_conditioner.onnx',
                                           vocab_json=d+'/vocab.json', token_scores_json=d+'/token_scores.json')
        m = so.OfflineTtsModelConfig(pocket=p, num_threads=nt, provider='cpu')
    elif engine == 'supertonic':
        d = D('sherpa-onnx-supertonic-3-tts-int8-2026-05-11')
        s = so.OfflineTtsSupertonicModelConfig(duration_predictor=d+'/duration_predictor.int8.onnx', text_encoder=d+'/text_encoder.int8.onnx',
                                               vector_estimator=d+'/vector_estimator.int8.onnx', vocoder=d+'/vocoder.int8.onnx',
                                               tts_json=d+'/tts.json', unicode_indexer=d+'/unicode_indexer.bin', voice_style=d+'/voice.bin')
        m = so.OfflineTtsModelConfig(supertonic=s, num_threads=nt, provider='cpu')
    elif engine == 'kitten':
        d = D('kitten-nano-en-v0_1-fp16')
        k = so.OfflineTtsKittenModelConfig(model=d+'/model.fp16.onnx', voices=d+'/voices.bin', tokens=d+'/tokens.txt', lexicon='/tmp/models/lexicon-en-us.txt')
        m = so.OfflineTtsModelConfig(kitten=k, num_threads=nt, provider='cpu')
    else:
        raise SystemExit('unknown engine')
    c = so.OfflineTtsConfig(model=m)
    if not c.validate():
        raise SystemExit('config invalid: ' + engine)
    return so.OfflineTts(c)

_PV = {}
def piper_gen(engine, text, sid, rate=1.0, _warm=True):
    from piper_tts import PiperVoice, SynthesisConfig
    nm = {'piper_vctk': 'vits-piper-en_GB-vctk-medium', 'piper_libritts': 'vits-piper-en_US-libritts_r-medium',
          'piper_lessac': 'vits-piper-en_US-lessac-medium', 'piper_alan': 'vits-piper-en_GB-alan-medium'}[engine]
    if engine not in _PV:
        d = D(nm) + '/'; f = [x for x in os.listdir(d) if x.endswith('.onnx')][0]
        _PV[engine] = PiperVoice.load(d + f, config_path=d + f + '.json')
    v = _PV[engine]
    parts = [c.audio_float_array for c in v.synthesize(text, syn_config=SynthesisConfig(speaker_id=sid if v.config.num_speakers > 1 else None, length_scale=1.0 / rate))]
    return np.concatenate(parts), v.config.sample_rate

def main():
    engine, out = sys.argv[1], sys.argv[2]
    os.makedirs(out, exist_ok=True)
    plan = PLAN[engine]
    res = []
    cache = {}
    for ln in LINES:
        pv = plan.get(ln['azure_voice'])
        if not pv: continue
        variant = pv.get('variant')
        key = (engine, variant)
        if engine.startswith('piper'):
            if engine not in _PV: piper_gen(engine, 'Hello.', pv.get('sid', 0), 1.0)   # 読み込みを計測から外す
            t0 = time.time(); x, sr_ = piper_gen(engine, ln['text'], pv.get('sid', 0), ln['rate']); el = time.time() - t0
            dur = len(x) / sr_; fn = f"{ln['key']}.wav"; sf.write(os.path.join(out, fn), x, sr_, subtype='PCM_16')
            res.append({'key': ln['key'], 'azure_voice': ln['azure_voice'], 'label': pv['label'], 'sec': round(dur, 2), 'gen_sec': round(el, 2), 'rtf': round(el / dur, 3), 'chars': len(ln['text']), 'sr': sr_, 'file': fn})
            print(ln['azure_voice'], pv['label'], 'dur', round(dur, 2), 'rtf', round(el / dur, 3), flush=True); continue
        if key not in cache:
            t0 = time.time(); cache[key] = mk(engine, variant); load = time.time() - t0
            print('load', engine, variant, round(load, 2), 's', flush=True)
        tts = cache[key]
        g = so.GenerationConfig()
        g.sid = pv.get('sid', 0); g.speed = ln['rate'] if engine != 'pocket' else 1.0   # Azure と同じ速さ(Pocket は速さの指定が無い)
        if engine == 'supertonic':
            g.num_steps = 8; g.extra['lang'] = 'en'
        if engine == 'pocket':
            ref, sr = sf.read(pv['ref'], dtype='float32')
            if ref.ndim > 1: ref = ref[:, 0]
            g.reference_audio = ref; g.reference_sample_rate = sr; g.num_steps = 5
        t0 = time.time(); a = tts.generate(ln['text'], g); el = time.time() - t0
        if len(a.samples) == 0:
            print('EMPTY', ln['azure_voice']); continue
        dur = len(a.samples) / a.sample_rate
        fn = f"{ln['key']}.wav"
        sf.write(os.path.join(out, fn), a.samples, a.sample_rate, subtype='PCM_16')
        res.append({'key': ln['key'], 'azure_voice': ln['azure_voice'], 'label': pv['label'], 'sec': round(dur, 2),
                    'gen_sec': round(el, 2), 'rtf': round(el / dur, 3), 'chars': len(ln['text']), 'sr': a.sample_rate, 'file': fn})
        print(ln['azure_voice'], pv['label'], 'dur', round(dur, 2), 'rtf', round(el / dur, 3), flush=True)
    json.dump(res, open(os.path.join(out, 'result.json'), 'w'), ensure_ascii=False, indent=1)

if __name__ == "__main__":
    main()
