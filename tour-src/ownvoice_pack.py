# -*- coding: utf-8 -*-
"""自分の声のお手本(試作): 声パック(.kvp)を作る道具。ゲームの台本からお手本の文を取り出し、Pocket TTS で読ませ、1つのファイルにまとめる。

  使い方(Pocket TTS が動くPCで。重みの取得には Hugging Face で kyutai/pocket-tts の条件への同意が要る=本人の手続き):
    python3 tour-src/ownvoice_pack.py --list                                  # 試作の22文を表示するだけ(通信しない)
    python3 tour-src/ownvoice_pack.py --ref 自分の録音.wav --out ~/king-cafe.kvp  # 22文を作って声パックにする
      --scenes nbo_java1,nbo_java2,nbo_art1  … 対象の場面(既定はナイロビのカフェ3場面)
      --all                                  … data.D の全場面(約1,500文。時間がかかる)
      --kbps 48                              … MP3 の音質(既定 48kbps・24kHz・モノラル)

  守ること(公開リポジトリ):
   ・声パック(.kvp)・元の録音・声の埋め込み(safetensors)は、このリポジトリの中に作らない・置かない。--out がリポジトリの中ならエラーで止める。.gitignore でも *.kvp を外している。
   ・できたパックは本人の端末にだけ入れる(ownvoice/ のページで取り込む。ページは通信しない)。
   ・Pocket TTS の重みは CC BY 4.0(ゲームのクレジットに表示)。他人の声は、本人の明示的な同意なしに使わない(Kyutai の禁止事項)。

  声パックの形(ownvoice.js の OWNV.parse と同じ):
    'KVP1' + 見出しの長さ(4バイト・リトルエンディアン) + 見出し(JSON, UTF-8) + 音声データ(MP3 を並べたもの)
    見出し = {"v":1, "name":..., "made":..., "items":[{"t":文, "o":データ内の位置, "l":長さ}, ...]}
  文のキーは norm()(カンペの * を外し、空白を1つにして前後を削る)。お手本の sayD(cueText(T.cue)) に渡る文と同じになる。
"""
import os, sys, re, json, struct, time, subprocess, tempfile, argparse

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..'))
MAGIC = b'KVP1'
TRIAL_SCENES = ['nbo_java1', 'nbo_java2', 'nbo_art1']   # キング決定(2026-12-15): 最初の試作はナイロビのカフェ
MAX_HEAD = 4 * 1024 * 1024


def norm(s):
    return re.sub(r'\s+', ' ', str(s if s is not None else '').replace('*', '')).strip()


def _player_lines(pairs):
    """1場面の会話(pairs)から、プレイヤーが言う英語の文を出てくる順に返す(選択肢・その先の一言も含む)。"""
    out = []

    def add(s):
        if isinstance(s, str) and re.search('[A-Za-z]', s):
            out.append(norm(s))
    for p in pairs:
        if isinstance(p, tuple) and len(p) > 2:
            add(p[2])
        elif isinstance(p, dict):
            add(p.get('y'))
            for o in p.get('opts') or []:
                add(o.get('y'))
                th = o.get('then')
                if isinstance(th, dict):
                    add(th.get('y'))
    return out


def lines_for(scene_ids=None):
    sys.path.insert(0, HERE)
    import data
    want = None if scene_ids is None else list(scene_ids)
    by = dict((d['id'], d) for d in data.D)
    ids = want if want is not None else [d['id'] for d in data.D]
    seen, out = set(), []
    for sid in ids:
        if sid not in by:
            raise SystemExit('場面が見つかりません: %s' % sid)
        for t in _player_lines(by[sid].get('pairs', [])):
            if t and t not in seen:
                seen.add(t)
                out.append(t)
    return out


def write_pack(path, items, name=''):
    """items = [(文, MP3のバイト列), ...] を声パックにして書く。"""
    head, blob, off = [], bytearray(), 0
    for t, b in items:
        t = norm(t)
        if not t or not b:
            raise ValueError('空の文か音声があります')
        head.append({'t': t, 'o': off, 'l': len(b)})
        blob += b
        off += len(b)
    h = json.dumps({'v': 1, 'name': name, 'made': time.strftime('%Y-%m-%d'), 'items': head}, ensure_ascii=False).encode('utf-8')
    if len(h) > MAX_HEAD:
        raise ValueError('見出しが大きすぎます')
    with open(path, 'wb') as f:
        f.write(MAGIC + struct.pack('<I', len(h)) + h + bytes(blob))


def read_pack(path):
    b = open(path, 'rb').read()
    if b[:4] != MAGIC:
        raise ValueError('声パックではありません')
    n = struct.unpack('<I', b[4:8])[0]
    h = json.loads(b[8:8 + n].decode('utf-8'))
    base = 8 + n
    return h, [(it['t'], b[base + it['o']: base + it['o'] + it['l']]) for it in h['items']]


def _inside_repo(p):
    p = os.path.realpath(os.path.abspath(os.path.expanduser(p)))
    return p == ROOT or p.startswith(ROOT + os.sep)


def _to_mp3(wav_path, kbps):
    out = wav_path[:-4] + '.mp3'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', wav_path, '-ac', '1', '-ar', '24000', '-b:a', '%dk' % kbps, out], check=True)
    return open(out, 'rb').read()


class _FakeEngine:
    """確認用(テストだけ): 文の長さに合わせた静かな音を返す。声は作らない。"""
    sample_rate = 24000

    def voice(self, ref):
        return None

    def say(self, state, text):
        import array
        n = int(self.sample_rate * (0.4 + 0.06 * len(text)))
        return array.array('h', [0] * n)


class _PocketEngine:
    def __init__(self):
        from pocket_tts import TTSModel   # pip install pocket-tts(CPU版の PyTorch を使う)
        self.m = TTSModel.load_model()
        self.sample_rate = self.m.sample_rate

    def voice(self, ref):
        return self.m.get_state_for_audio_prompt(ref)   # 録音の最初の30秒だけが使われる(公式の説明)

    def say(self, state, text):
        return self.m.generate_audio(state, text)


def _write_wav(path, sr, audio):
    import wave
    if hasattr(audio, 'numpy'):   # torch の float(-1〜1)
        import numpy as np
        a = np.clip(audio.numpy(), -1, 1)
        pcm = (a * 32767).astype('<i2').tobytes()
    else:
        pcm = audio.tobytes()
    with wave.open(path, 'wb') as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(sr)
        w.writeframes(pcm)


def make(ref, out, lines, kbps=48, engine='pocket', name=''):
    if _inside_repo(out):
        raise SystemExit('声パックはリポジトリの外に作ってください(公開リポジトリに声を置かない): %s' % out)
    if ref and _inside_repo(ref):
        raise SystemExit('元の録音がリポジトリの中にあります。リポジトリの外へ移してください: %s' % ref)
    eng = _FakeEngine() if engine == 'fake' else _PocketEngine()
    t0 = time.time()
    st = eng.voice(ref)
    items, secs = [], 0.0
    with tempfile.TemporaryDirectory() as td:
        for i, t in enumerate(lines):
            a = eng.say(st, t)
            wp = os.path.join(td, '%04d.wav' % i)
            _write_wav(wp, eng.sample_rate, a)
            secs += (len(a) if not hasattr(a, 'shape') else a.shape[-1]) / float(eng.sample_rate)
            items.append((t, _to_mp3(wp, kbps)))
            print('%d/%d %s' % (i + 1, len(lines), t), flush=True)
    write_pack(out, items, name=name)
    took = time.time() - t0
    size = os.path.getsize(out)
    print('声パック: %s  %d文  音声%.1f秒  作る時間%.1f秒(実時間の%.2f倍速)  %.1fKB(1文平均%.1fKB)' % (
        out, len(items), secs, took, secs / took if took else 0, size / 1024., size / 1024. / max(1, len(items))))
    return {'n': len(items), 'sec': secs, 'took': took, 'bytes': size}


def main(argv=None):
    ap = argparse.ArgumentParser(description='自分の声のお手本: 声パックを作る')
    ap.add_argument('--list', action='store_true')
    ap.add_argument('--ref')
    ap.add_argument('--out')
    ap.add_argument('--scenes', default=','.join(TRIAL_SCENES))
    ap.add_argument('--all', action='store_true')
    ap.add_argument('--kbps', type=int, default=48)
    ap.add_argument('--name', default='')
    ap.add_argument('--engine', default='pocket', choices=['pocket', 'fake'])
    a = ap.parse_args(argv)
    lines = lines_for(None if a.all else [s for s in a.scenes.split(',') if s])
    if a.list:
        for i, t in enumerate(lines):
            print('%2d. %s' % (i + 1, t))
        print('%d文' % len(lines))
        return
    if not a.out or (a.engine == 'pocket' and not a.ref):
        ap.error('--ref(自分の録音) と --out(声パックの置き場所。リポジトリの外) が要ります')
    make(a.ref, a.out, lines, a.kbps, a.engine, a.name)


if __name__ == '__main__':
    main()
