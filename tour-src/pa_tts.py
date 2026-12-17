# -*- coding: utf-8 -*-
"""空港アナウンス用の合成音声(オフライン・コードだけ)。録音も外部の音声サービスも使わない。

- espeak-ng(pip の espeakng-loader が持ってくる共有ライブラリ)で、文字から声を作る。何度作っても同じ音になる。
- 出力は 22050Hz(amb236_data.SR と同じ)の float。呼び出し側(amb236_gen.py)が、放送らしい帯域・残響・音量にする。
- 声が見つからないとき(SetVoiceByName が 0 以外)は必ず止まる。別の声で黙って作らない。
- このファイルは「作る時」だけ使う。ゲームの本体(HTML)には何も入らない。入るのは tour/assets/amb/*.mp3 だけ。
"""
import ctypes

import numpy as np

_LIB = None
_BUF = []
_CB = None
SR = 22050


def _init():
    global _LIB, _CB
    if _LIB is not None:
        return _LIB
    import espeakng_loader as L
    lib = ctypes.CDLL(L.get_library_path())
    lib.espeak_Initialize.restype = ctypes.c_int
    sr = lib.espeak_Initialize(2, 0, L.get_data_path().encode(), 0)   # 2 = 音を返すだけ(再生しない)
    if sr != SR:
        raise SystemExit('pa_tts: espeak のサンプリング周波数が %r(期待 %d)' % (sr, SR))
    cb_t = ctypes.CFUNCTYPE(ctypes.c_int, ctypes.POINTER(ctypes.c_short), ctypes.c_int, ctypes.c_void_p)

    def cb(wav, n, ev):
        if wav and n > 0:
            _BUF.append(np.ctypeslib.as_array(wav, shape=(n,)).astype(np.float64) / 32768.0)
        return 0
    _CB = cb_t(cb)     # 参照を持っておく(消えると落ちる)
    lib.espeak_SetSynthCallback(_CB)
    _LIB = lib
    return lib


def synth(voice, text, wpm=135, pitch=50):
    """voice: espeak の声の名前(例 'el', 'en-gb-x-rp+f3')。戻り値: float の波形(-1〜1)"""
    lib = _init()
    rc = lib.espeak_SetVoiceByName(voice.encode())
    if rc != 0:
        raise SystemExit('pa_tts: 声 %r が見つからない(rc=%d)' % (voice, rc))
    lib.espeak_SetParameter(1, int(wpm), 0)     # espeakRATE
    lib.espeak_SetParameter(3, int(pitch), 0)   # espeakPITCH
    lib.espeak_SetParameter(2, 100, 0)          # espeakVOLUME
    _BUF.clear()
    b = text.encode('utf-8')
    rc = lib.espeak_Synth(b, len(b) + 1, 0, 0, 0, 1, None, None)   # 1 = espeakCHARS_UTF8
    if rc != 0:
        raise SystemExit('pa_tts: 合成に失敗 %r(rc=%d)' % (text[:30], rc))
    lib.espeak_Synchronize()
    if not _BUF:
        raise SystemExit('pa_tts: 音が出ない %r %r' % (voice, text[:30]))
    return np.concatenate(_BUF)
