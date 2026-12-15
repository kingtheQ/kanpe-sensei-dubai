/* 自分の声で英語（試作）— 計算だけの部品。ブラウザでも node でも読める。
   本編（tour/ tour-src/）とは無関係。通信・録音・保存はここでは一切しない。 */
(function (root, factory) {
  if (typeof module === 'object' && module.exports) module.exports = factory();
  else root.MVCORE = factory();
})(typeof self !== 'undefined' ? self : this, function () {
  'use strict';

  var LIMIT_JA = 200;          // 日本語の入力は200文字まで（短い会話の1〜3文を想定）
  var LIMIT_EN = 400;          // 英語は400文字まで（声を作る時間とメモリを抑える）
  var REF_MIN_SEC = 1.5;       // 声の手本はこれより短いと作らない（水晶と同じ）
  var REF_MAX_SEC = 10;        // 声を作る部品（pocket-tts-js）が使うのは最初の10秒まで
  var WPM_DEFAULT = 165;       // 速さの上限の初期値（水晶と同じ。前の試作の約13秒・36語の速さ）
  var WPM_MIN = 110, WPM_MAX = 220;
  var RATE_FLOOR = 0.6;        // これより遅くはしない（声がにごるため。水晶と同じ）
  var DB_NAME = 'kanpe-myvoice-v1';      // この試作の保存場所（端末の IndexedDB だけ）
  var CRYSTAL_DB = 'kanpe-crystal-v1';   // 水晶の日本語の声（読むだけ。書きかえない）

  // 文字の掃除：制御文字を消し、空白をまとめ、上限で切る
  function clean(s, limit) {
    s = String(s == null ? '' : s);
    s = s.replace(/[\u0000-\u0008\u000B\u000C\u000E-\u001F\u007F\u200B-\u200F\u2028\u2029\uFEFF]/g, '');
    s = s.replace(/\s+/g, ' ').trim();
    if (s.length > limit) s = s.slice(0, limit);
    return s;
  }
  function cleanJa(s) { return clean(s, LIMIT_JA); }
  function cleanEn(s) {
    // 声の部品は英語のつづりを読む。全角の記号は半角にそろえる（読めない記号で止まらないように）
    s = String(s == null ? '' : s)
      .replace(/[\u2018\u2019\u2032]/g, "'").replace(/[\u201C\u201D\u2033]/g, '"')
      .replace(/\u3002/g, '.').replace(/\u3001/g, ',').replace(/\uFF1F/g, '?').replace(/\uFF01/g, '!');
    return clean(s, LIMIT_EN);
  }

  function wordsOf(en) {
    var t = String(en || '').split(/\s+/), n = 0;
    for (var i = 0; i < t.length; i++) if (/[A-Za-z0-9]/.test(t[i])) n++;
    return n;
  }
  function wpm(ms, words) { return ms > 0 && words > 0 ? words / (ms / 60000) : 0; }
  function clampWpm(v) { v = Number(v); if (!isFinite(v)) return WPM_DEFAULT; return Math.max(WPM_MIN, Math.min(WPM_MAX, Math.round(v))); }
  // 速すぎるときだけ遅くする（遅い声は速くしない）。下限 RATE_FLOOR
  function fitRate(ms, words, target) {
    var w = wpm(ms, words), t = clampWpm(target == null ? WPM_DEFAULT : target);
    if (!(w > t)) return 1;
    return Math.max(RATE_FLOOR, Math.round(t / w * 100) / 100);
  }

  // 翻訳のしかたを選ぶ。'auto' は「ダウンロード不要の Chrome 内蔵翻訳が使えればそれ、なければ端末内の Opus-MT」
  var ENGINES = ['auto', 'chrome', 'opus', 'manual'];
  function pickEngine(pref, caps) {
    caps = caps || {};
    var chromeOk = caps.translator === 'available' || caps.translator === 'downloadable' || caps.translator === 'downloading';
    if (pref === 'manual') return 'manual';
    if (pref === 'chrome') return chromeOk ? 'chrome' : (caps.wasm ? 'opus' : 'manual');
    if (pref === 'opus') return caps.wasm ? 'opus' : 'manual';
    if (caps.translator === 'available') return 'chrome';     // auto: 追加ダウンロードなしで使えるとき
    if (caps.wasm) return 'opus';
    if (chromeOk) return 'chrome';
    return 'manual';
  }

  // 声の手本の長さを判定
  function refCheck(sec) {
    if (!(sec > 0)) return { ok: false, why: 'none' };
    if (sec < REF_MIN_SEC) return { ok: false, why: 'short' };
    return { ok: true, used: Math.min(sec, REF_MAX_SEC), cut: sec > REF_MAX_SEC };
  }

  // 前後の無音を切る（水晶と同じ考え方。少し余白を残す）
  function trimSilence(x, sr, th) {
    th = th == null ? 0.02 : th;
    var a = 0, b = x.length - 1;
    while (a < x.length && Math.abs(x[a]) < th) a++;
    while (b > a && Math.abs(x[b]) < th) b--;
    if (a >= x.length) return x.subarray ? x.subarray(0, 0) : x.slice(0, 0);
    a = Math.max(0, a - Math.floor(sr * 0.1));
    b = Math.min(x.length, b + Math.floor(sr * 0.2));
    return x.subarray ? x.subarray(a, b) : x.slice(a, b);
  }


  // ---- 早口対策：声の手本をゆっくりにする（音の高さは変えない） ----
  // 声のモデルは手本の話しぶりをまねるので、手本そのものを遅くしてから声を作る。
  var STRETCHES = [1, 1.15, 1.3, 1.5];
  var STRETCH_DEFAULT = 1.3;
  var REF_RATE = 24000;   // 声のモデル（Pocket TTS）の音の細かさ。先にそろえて計算を軽くする

  // 直線でつなぐ簡単な音の細かさの変換
  function resample(x, from, to) {
    if (!(from > 0) || !(to > 0) || from === to) return Float32Array.from(x);
    var n = Math.max(0, Math.round(x.length * to / from)), y = new Float32Array(n), r = from / to;
    for (var i = 0; i < n; i++) {
      var p = i * r, k = Math.floor(p), f = p - k;
      var a = x[k] || 0, b = (k + 1 < x.length) ? x[k + 1] : a;
      y[i] = a + (b - a) * f;
    }
    return y;
  }

  // WSOLA：短い区切りを、つながりが一番よい位置で少しずつ重ねて長くする（factor>1 で遅く）
  function stretch(x, sr, factor) {
    factor = Number(factor);
    if (!(factor > 0) || Math.abs(factor - 1) < 1e-3 || x.length === 0) return Float32Array.from(x);
    var N = Math.max(64, Math.round(sr * 0.03)) & ~1;   // 30ms の区切り
    var Hs = N >> 1;                                     // 書き出す間隔
    var Ha = Hs / factor;                                // 読みとる間隔
    var tol = Math.max(8, Math.round(sr * 0.01));        // ±10ms の範囲で合う位置をさがす
    var outLen = Math.round(x.length * factor);
    var y = new Float32Array(outLen + N), wsum = new Float32Array(outLen + N);
    var win = new Float32Array(N);
    for (var i = 0; i < N; i++) win[i] = 0.5 - 0.5 * Math.cos(2 * Math.PI * i / N);
    var prev = 0;  // 前の区切りの「自然な続き」の読みとり位置
    for (var k = 0, out = 0; out < outLen; k++, out += Hs) {
      var target = Math.round(k * Ha), best = target;
      if (k > 0) {
        var nat = prev + Hs, bestC = -Infinity;
        for (var d = -tol; d <= tol; d += 2) {
          var c = 0, st = target + d;
          if (st < 0 || st + N > x.length) continue;
          for (var j = 0; j < N; j += 2) c += x[st + j] * (x[nat + j] || 0);
          if (c > bestC) { bestC = c; best = st; }
        }
      }
      if (best + N > x.length) best = Math.max(0, x.length - N);
      for (var m = 0; m < N; m++) {
        var v = x[best + m] || 0;
        y[out + m] += v * win[m]; wsum[out + m] += win[m];
      }
      prev = best;
    }
    var z = new Float32Array(outLen);
    for (var q = 0; q < outLen; q++) z[q] = wsum[q] > 1e-3 ? y[q] / wsum[q] : 0;
    return z;
  }

  // 声の手本を用意する：24kHz にそろえ、ゆっくりにしたあとも10秒に収まるよう先に切ってから伸ばす
  function prepRef(pcm, sr, factor) {
    factor = (Number(factor) > 0) ? Number(factor) : 1;
    var x = resample(pcm, sr, REF_RATE);
    var keep = Math.floor(REF_MAX_SEC / factor * REF_RATE);
    if (x.length > keep) x = x.subarray(0, keep);
    var y = stretch(x, REF_RATE, factor);
    return { pcm: y, rate: REF_RATE, sec: y.length / REF_RATE, factor: factor };
  }

  // 実機の計測結果を、コピーして送れる文字にする（声や文は入れない。数字と端末の情報だけ）
  function summaryText(runs, env) {
    runs = runs || []; env = env || {};
    var L = ['自分の声で英語 試作の計測'];
    if (env.ua) L.push('端末：' + env.ua);
    L.push('コア ' + (env.cores || '不明') + '／メモリ ' + (env.mem ? env.mem + 'GB' : '不明') + '／並列 ' + (env.coi ? 'あり' : 'なし') + '／翻訳 ' + (env.engine || '不明'));
    runs.forEach(function (r, i) {
      var m = r || {};
      var parts = [];
      STAGES.forEach(function (s) { if (typeof m[s[0]] === 'number') parts.push(s[1] + ' ' + fmtMs(m[s[0]])); });
      if (m.audioSec > 0) parts.push('声の長さ ' + m.audioSec.toFixed(1) + '秒');
      if (m.wpm > 0) parts.push('毎分' + Math.round(m.wpm) + '語');
      if (m.stretch) parts.push('手本×' + m.stretch);
      L.push((i + 1) + '回目：' + parts.join('、'));
    });
    return L.join('\n');
  }

  // 計った時間を、画面に出す行にする（数字は ms）
  var STAGES = [
    ['translateMs', '英語にする'],
    ['loadMs', '声のしくみの読みこみ'],
    ['voiceMs', '声の手本の準備'],
    ['firstAudioMs', '最初の音ができるまで'],
    ['genMs', '英語の声が全部できるまで'],
    ['totalMs', 'ボタンから全部できるまで']
  ];
  function fmtMs(v) { return v < 1000 ? Math.round(v) + 'ms' : (v / 1000).toFixed(1) + '秒'; }
  function report(m) {
    m = m || {};
    var out = [];
    STAGES.forEach(function (s) { if (typeof m[s[0]] === 'number' && m[s[0]] >= 0) out.push(s[1] + '：' + fmtMs(m[s[0]])); });
    if (m.audioSec > 0) out.push('英語の声の長さ：' + m.audioSec.toFixed(1) + '秒');
    if (m.genMs > 0 && m.audioSec > 0) out.push('作る速さ：実時間の' + (m.audioSec / (m.genMs / 1000)).toFixed(2) + '倍');
    if (m.wpm > 0) out.push('話す速さ：毎分' + Math.round(m.wpm) + '語' + (m.rate < 1 ? '（毎分' + m.target + '語に落として鳴らす）' : ''));
    if (m.cached) out.push('（声のしくみ・手本は前の分を使った）');
    return out;
  }

  // 画面に出すクレジット（ライセンス表示）。順番も表示どおり
  var CREDITS = [
    { name: 'Pocket TTS（Kyutai）', license: 'CC BY 4.0', use: '自分の声で英語を読む', url: 'https://huggingface.co/kyutai/pocket-tts' },
    { name: 'pocket-tts-onnx（ONNX 変換）', license: 'CC BY 4.0（元の重みにしたがう）', use: '上のブラウザ用の形', url: 'https://huggingface.co/vlapky/pocket-tts-onnx' },
    { name: 'pocket-tts-js 0.1.0', license: 'MIT', use: 'ブラウザで声を作る部品（../../ptts/）', url: 'https://www.npmjs.com/package/pocket-tts-js' },
    { name: 'ONNX Runtime Web', license: 'MIT', use: 'モデルを動かす部品', url: 'https://github.com/microsoft/onnxruntime' },
    { name: 'opus-mt-ja-en（Helsinki-NLP）', license: 'Apache-2.0（変換版の表示は CC BY 4.0）', use: '端末内の日→英翻訳', url: 'https://huggingface.co/Helsinki-NLP/opus-mt-ja-en' },
    { name: 'Xenova/opus-mt-ja-en（ONNX 変換）', license: '元のモデルにしたがう', use: '上のブラウザ用の形', url: 'https://huggingface.co/Xenova/opus-mt-ja-en' },
    { name: 'Transformers.js 4.3.2（Hugging Face）', license: 'Apache-2.0', use: '翻訳モデルを動かす部品', url: 'https://github.com/huggingface/transformers.js' },
    { name: 'Chrome 内蔵の翻訳（Translator API）', license: 'Google Chrome の機能', use: '使える端末だけ', url: 'https://developer.chrome.com/docs/ai/translate-on-device' }
  ];

  return {
    LIMIT_JA: LIMIT_JA, LIMIT_EN: LIMIT_EN, REF_MIN_SEC: REF_MIN_SEC, REF_MAX_SEC: REF_MAX_SEC,
    WPM_DEFAULT: WPM_DEFAULT, WPM_MIN: WPM_MIN, WPM_MAX: WPM_MAX, RATE_FLOOR: RATE_FLOOR,
    DB_NAME: DB_NAME, CRYSTAL_DB: CRYSTAL_DB, ENGINES: ENGINES, CREDITS: CREDITS, STAGES: STAGES,
    cleanJa: cleanJa, cleanEn: cleanEn, wordsOf: wordsOf, wpm: wpm, clampWpm: clampWpm, fitRate: fitRate,
    pickEngine: pickEngine, refCheck: refCheck, trimSilence: trimSilence, report: report, fmtMs: fmtMs,
    STRETCHES: STRETCHES, STRETCH_DEFAULT: STRETCH_DEFAULT, REF_RATE: REF_RATE,
    resample: resample, stretch: stretch, prepRef: prepRef, summaryText: summaryText
  };
});
