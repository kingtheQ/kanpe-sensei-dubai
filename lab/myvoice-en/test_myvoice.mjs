// 恒常テスト：自分の声で英語（試作）。ブラウザもモデルも使わない（通信なし）。
// 実行：node lab/myvoice-en/test_myvoice.mjs
import assert from 'node:assert/strict';
import { createRequire } from 'node:module';
import { readFileSync, readdirSync } from 'node:fs';
import { spawnSync } from 'node:child_process';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

const here = dirname(fileURLToPath(import.meta.url));
const require = createRequire(import.meta.url);
const MV = require('./core.js');
const { probe, createTranslator, TF_URL, OPUS_MODEL } = await import('./engines.js');
const { speak } = await import('./pipeline.js');

let n = 0;
const t = async (name, fn) => { try { await fn(); n++; } catch (e) { console.error('NG: ' + name); throw e; } };

// ---- core ----
await t('cleanJa: 制御文字・ゼロ幅・空白・200字', () => {
  assert.equal(MV.cleanJa('  コー​ヒー\n\tください\u0007 '), 'コーヒー ください');
  assert.equal(MV.cleanJa('あ'.repeat(250)).length, 200);
  assert.equal(MV.cleanJa(null), '');
});
await t('cleanEn: 全角の記号を半角に・400字', () => {
  assert.equal(MV.cleanEn('“Hi”、I’m here。Ok？ Yes！'), '"Hi",I\'m here.Ok? Yes!');
  assert.equal(MV.cleanEn('a '.repeat(300)).length, 400);
  assert.equal(MV.cleanEn('  '), '');
});
await t('wordsOf: 英数字のある語だけ数える', () => {
  assert.equal(MV.wordsOf('Could I have a coffee, please?'), 6);
  assert.equal(MV.wordsOf(' - ... '), 0);
  assert.equal(MV.wordsOf(''), 0);
});
await t('wpm / clampWpm', () => {
  assert.equal(MV.wpm(60000, 150), 150);
  assert.equal(MV.wpm(0, 10), 0);
  assert.equal(MV.clampWpm('abc'), 165);
  assert.equal(MV.clampWpm(50), 110);
  assert.equal(MV.clampWpm(999), 220);
});
await t('fitRate: 速いときだけ遅く、下限0.6', () => {
  assert.equal(MV.fitRate(10000, 20), 1);          // 毎分120語 → そのまま
  assert.equal(MV.fitRate(10000, 33, 165), 0.83);  // 毎分198語 → 165へ
  assert.equal(MV.fitRate(5000, 40, 165), 0.6);    // 毎分480語 → 下限
  assert.equal(MV.fitRate(0, 10), 1);
});
await t('pickEngine: おまかせの選び方と戻り先', () => {
  assert.equal(MV.pickEngine('auto', { translator: 'available', wasm: true }), 'chrome');
  assert.equal(MV.pickEngine('auto', { translator: 'downloadable', wasm: true }), 'opus');
  assert.equal(MV.pickEngine('auto', { translator: 'downloadable', wasm: false }), 'chrome');
  assert.equal(MV.pickEngine('auto', { translator: 'none', wasm: false }), 'manual');
  assert.equal(MV.pickEngine('chrome', { translator: 'unavailable', wasm: true }), 'opus');
  assert.equal(MV.pickEngine('opus', { wasm: false }), 'manual');
  assert.equal(MV.pickEngine('manual', { translator: 'available', wasm: true }), 'manual');
  assert.equal(MV.pickEngine(undefined, undefined), 'manual');
  assert.deepEqual(MV.ENGINES, ['auto', 'chrome', 'opus', 'manual']);
});
await t('refCheck: なし・短い・10秒で切る', () => {
  assert.deepEqual(MV.refCheck(0), { ok: false, why: 'none' });
  assert.deepEqual(MV.refCheck(1.2), { ok: false, why: 'short' });
  assert.deepEqual(MV.refCheck(4), { ok: true, used: 4, cut: false });
  assert.deepEqual(MV.refCheck(14), { ok: true, used: 10, cut: true });
});
await t('trimSilence: 前後の無音を切り、余白を残す', () => {
  const sr = 1000, x = new Float32Array(3000); for (let i = 1000; i < 2000; i++) x[i] = 0.5;
  const y = MV.trimSilence(x, sr);
  assert.equal(y.length, 1000 + 100 + 199);
  assert.equal(MV.trimSilence(new Float32Array(500), sr).length, 0);
});
await t('report: 段ごとの時間と速さの行', () => {
  const L = MV.report({ translateMs: 420, loadMs: 61000, voiceMs: 1500, firstAudioMs: 900, genMs: 4000, totalMs: 67000, audioSec: 3.2, wpm: 190, rate: 0.87, target: 165 });
  assert.deepEqual(L, ['英語にする：420ms', '声のしくみの読みこみ：61.0秒', '声の手本の準備：1.5秒', '最初の音ができるまで：900ms',
    '英語の声が全部できるまで：4.0秒', 'ボタンから全部できるまで：67.0秒', '英語の声の長さ：3.2秒', '作る速さ：実時間の0.80倍',
    '話す速さ：毎分190語（毎分165語に落として鳴らす）']);
  assert.ok(MV.report({ cached: true, wpm: 120, rate: 1 }).includes('（声のしくみ・手本は前の分を使った）'));
  assert.deepEqual(MV.report(null), []);
});
await t('CREDITS: ライセンス表示がそろっている', () => {
  const names = MV.CREDITS.map((c) => c.name).join('|');
  for (const k of ['Pocket TTS', 'pocket-tts-onnx', 'pocket-tts-js', 'ONNX Runtime Web', 'opus-mt-ja-en', 'Transformers.js', 'Chrome 内蔵の翻訳'])
    assert.ok(names.includes(k), k);
  for (const c of MV.CREDITS) { assert.ok(c.license && c.use); assert.match(c.url, /^https:\/\//); }
  assert.ok(MV.CREDITS.some((c) => c.name.includes('Pocket TTS') && c.license === 'CC BY 4.0'));
  // 商用不可・売上上限つきのモデルは使わない
  assert.ok(!/nllb|lfm2|cc-by-nc/i.test(JSON.stringify(MV.CREDITS)));
});

await t('resample: 長さが比で変わり、同じなら写すだけ', () => {
  assert.equal(MV.resample(new Float32Array(48000), 48000, 24000).length, 24000);
  assert.equal(MV.resample(new Float32Array(16000), 16000, 24000).length, 24000);
  const x = Float32Array.from([1, 2, 3]); const y = MV.resample(x, 8000, 8000);
  assert.deepEqual(Array.from(y), [1, 2, 3]); assert.notEqual(x, y);
  assert.deepEqual(Array.from(MV.resample(Float32Array.from([0, 1]), 1, 2)), [0, 0.5, 1, 1]);
});
const sr = 24000;
const sine = (sec, hz) => { const x = new Float32Array(Math.round(sr * sec)); for (let i = 0; i < x.length; i++) x[i] = 0.5 * Math.sin(2 * Math.PI * hz * i / sr); return x; };
const zcRate = (a) => { let c = 0; for (let i = 1; i < a.length; i++) if ((a[i - 1] < 0) !== (a[i] < 0)) c++; return c / (a.length / sr); };
await t('stretch: 長さは倍率どおり、音の高さは変わらない', () => {
  const x = sine(2, 200);
  for (const f of [1.15, 1.3, 1.5]) {
    const y = MV.stretch(x, sr, f);
    assert.equal(y.length, Math.round(x.length * f));
    assert.ok(Math.abs(zcRate(y) - zcRate(x)) / zcRate(x) < 0.02, 'pitch ' + f);
    let e = 0; for (let i = sr * 0.1; i < y.length - sr * 0.1; i++) e += y[i] * y[i];
    const rms = Math.sqrt(e / (y.length - sr * 0.2));
    assert.ok(rms > 0.3 && rms < 0.4, 'rms ' + rms);   // 0.5 の正弦波の実効値は約0.354（途切れや二重がない）
  }
  assert.equal(MV.stretch(x, sr, 1).length, x.length);
  assert.equal(MV.stretch(new Float32Array(0), sr, 1.3).length, 0);
});
await t('stretch: 拍の間隔が倍率どおりに広がる（話す速さが遅くなる）', () => {
  // 0.25秒ごとに 40ms の音、を4秒
  const x = new Float32Array(sr * 4);
  for (let b = 0; b < 16; b++) for (let i = 0; i < sr * 0.04; i++) x[Math.round(b * sr * 0.25) + i] = 0.5 * Math.sin(2 * Math.PI * 300 * i / sr);
  const onsets = (a) => { const o = []; let on = false; const w = Math.round(sr * 0.005);
    for (let i = 0; i + w < a.length; i += w) { let e = 0; for (let j = 0; j < w; j++) e = Math.max(e, Math.abs(a[i + j])); if (!on && e > 0.25) { o.push(i / sr); on = true; } else if (on && e < 0.05) on = false; } return o; };
  const y = MV.stretch(x, sr, 1.3), oy = onsets(y);
  assert.ok(oy.length >= 14 && oy.length <= 16, 'beats ' + oy.length);
  const gap = (oy[oy.length - 1] - oy[0]) / (oy.length - 1);
  assert.ok(Math.abs(gap - 0.325) < 0.02, 'gap ' + gap);
});
await t('prepRef: 24kHz にそろえ、伸ばしたあとも10秒に収まる', () => {
  const p = MV.prepRef(new Float32Array(48000 * 12), 48000, 1.5);
  assert.equal(p.rate, 24000); assert.ok(Math.abs(p.sec - 10) < 0.01); assert.equal(p.factor, 1.5);
  const q = MV.prepRef(new Float32Array(16000 * 4), 16000, 1.3);
  assert.ok(Math.abs(q.sec - 5.2) < 0.01);
  assert.equal(MV.prepRef(new Float32Array(24000 * 3), 24000, 'x').factor, 1);
  assert.deepEqual(MV.STRETCHES, [1, 1.15, 1.3, 1.5]); assert.equal(MV.STRETCH_DEFAULT, 1.3);
});
await t('summaryText: 数字と端末だけ（英語の文は入らない）', () => {
  const s = MV.summaryText([{ translateMs: 500, genMs: 3000, audioSec: 2.5, wpm: 170, stretch: 1.3, en: 'SECRET TEXT' }], { ua: 'UA', cores: 8, mem: 4, coi: false, engine: 'opus' });
  assert.ok(s.includes('1回目：英語にする 500ms、英語の声が全部できるまで 3.0秒、声の長さ 2.5秒、毎分170語、手本×1.3'));
  assert.ok(s.includes('コア 8／メモリ 4GB／並列 なし／翻訳 opus'));
  assert.ok(!s.includes('SECRET'));
  assert.equal(MV.summaryText(), '自分の声で英語 試作の計測\nコア 不明／メモリ 不明／並列 なし／翻訳 不明');
});

// ---- engines（作り物で） ----
await t('probe: Translator が無い・ある・壊れている', async () => {
  assert.deepEqual(await probe({ WebAssembly: {}, navigator: {} }), { translator: 'none', wasm: true, webgpu: false });
  const g = { WebAssembly: {}, navigator: { gpu: {} }, Translator: { availability: async (o) => (o.sourceLanguage === 'ja' && o.targetLanguage === 'en' ? 'downloadable' : 'x') } };
  assert.deepEqual(await probe(g), { translator: 'downloadable', wasm: true, webgpu: true });
  const bad = { Translator: { availability: async () => { throw new Error('x'); } } };
  assert.equal((await probe(bad)).translator, 'error');
});
await t('createTranslator: manual は訳さない', async () => {
  const tr = await createTranslator('manual', { g: {} });
  assert.equal(await tr.translate('こんにちは'), null);
});
await t('createTranslator: chrome は ja→en で作り、進みを知らせる', async () => {
  let opts = null; const prog = [];
  const g = { Translator: { create: async (o) => { opts = o; const ev = { addEventListener: (k, f) => { if (k === 'downloadprogress') f({ loaded: 0.5 }); } }; o.monitor(ev);
    return { translate: async (s) => 'EN:' + s, destroy() {} }; } } };
  const tr = await createTranslator('chrome', { g, onProgress: (p) => prog.push(p) });
  assert.equal(opts.sourceLanguage, 'ja'); assert.equal(opts.targetLanguage, 'en');
  assert.equal(await tr.translate('はい'), 'EN:はい');
  assert.equal(prog[0].loaded, 0.5);
  await assert.rejects(createTranslator('chrome', { g: {} }), /chrome-unavailable/);
});
await t('createTranslator: opus は決めた版・決めたモデル・q8 で作る', async () => {
  let url = '', args = null; const prog = [];
  const fakeTf = { env: {}, pipeline: async (task, model, o) => {
    args = { task, model, dtype: o.dtype };
    o.progress_callback({ file: 'a', loaded: 50, total: 100 }); o.progress_callback({ file: 'b', loaded: 0, total: 100 }); o.progress_callback({ status: 'ready' });
    return async (text, p) => [{ translation_text: 'I want a coffee.' + (p.max_new_tokens === 256 ? '' : '!') }];
  } };
  const tr = await createTranslator('opus', { imp: async (u) => { url = u; return fakeTf; }, onProgress: (p) => prog.push(p) });
  assert.equal(url, TF_URL); assert.match(TF_URL, /@huggingface\/transformers@4\.3\.2$/);
  assert.deepEqual(args, { task: 'translation', model: OPUS_MODEL, dtype: 'q8' });
  assert.equal(OPUS_MODEL, 'Xenova/opus-mt-ja-en');
  assert.equal(fakeTf.env.allowLocalModels, false); assert.equal(fakeTf.env.useBrowserCache, true);
  assert.deepEqual(prog.at(-1), { label: '翻訳モデル', loaded: 50, total: 200 });
  assert.equal(await tr.translate('コーヒーください'), 'I want a coffee.');
  await assert.rejects(createTranslator('nllb', {}), /unknown-engine:nllb/);
});

// ---- pipeline（作り物の声で） ----
function fakeTts(log) {
  return {
    sampleRate: 24000,
    async cloneVoice(pcm, o) { log.push('clone:' + pcm.length + '@' + o.inputSampleRate); return 'v' + log.length; },
    async generate(text, o) { log.push('gen:' + text + ':' + o.voice); o.onChunk(new Float32Array(24000)); o.onChunk(new Float32Array(24000)); return { audioDuration: 2 }; }
  };
}
await t('speak: 訳して・読みこんで・手本を作って・声を作る、時間を測る', async () => {
  const log = [], st = [], state = {}; let made = 0;
  const r = await speak({
    ja: ' コーヒーを​ください ', translator: { translate: async (s) => { log.push('tr:' + s); return 'Could I have a coffee, please?'; } },
    makeTts: async () => { made++; return fakeTts(log); }, refPcm: new Float32Array(48000), refRate: 16000, refKey: 'k1', state,
    targetWpm: 165, onStage: (s) => st.push(s)
  });
  assert.equal(r.en, 'Could I have a coffee, please?');
  assert.deepEqual(st, ['translate', 'load', 'voice', 'generate', 'done']);
  assert.equal(log[0], 'tr:コーヒーをください');
  assert.equal(log[1], 'clone:72000@24000');   // 24kHz にそろえてから手本にする
  assert.equal(r.metrics.stretch, 1);
  assert.equal(r.chunks.length, 2); assert.equal(r.sampleRate, 24000);
  const m = r.metrics;
  for (const k of ['translateMs', 'loadMs', 'voiceMs', 'firstAudioMs', 'genMs', 'totalMs']) assert.ok(m[k] >= 0, k);
  assert.equal(m.words, 6); assert.equal(m.audioSec, 2); assert.equal(m.wpm, 180); assert.equal(m.rate, 0.92); assert.equal(m.cached, false);
  assert.equal(made, 1);
});
await t('speak: 2回目は読みこみと手本を使い回す・手本が変われば作り直す', async () => {
  const log = [], state = {}; let made = 0;
  const base = { makeTts: async () => { made++; return fakeTts(log); }, refPcm: new Float32Array(32000), refRate: 16000, state };
  await speak({ ...base, en: 'Hello there.', refKey: 'a' });
  const r2 = await speak({ ...base, en: 'Thank you.', refKey: 'a' });
  assert.equal(made, 1); assert.equal(r2.metrics.cached, true);
  assert.equal(r2.metrics.loadMs, undefined); assert.equal(r2.metrics.voiceMs, undefined); assert.equal(r2.metrics.translateMs, undefined);
  await speak({ ...base, en: 'Bye.', refKey: 'b' });
  assert.equal(log.filter((s) => s.startsWith('clone:')).length, 2);
  assert.equal(made, 1);
});
await t('speak: ゆっくりの倍率を変えたら手本を作り直す', async () => {
  const log = [], state = {};
  const base = { makeTts: async () => fakeTts(log), refPcm: new Float32Array(24000 * 4), refRate: 24000, refKey: 'a', state };
  const r1 = await speak({ ...base, en: 'Hi.', refStretch: 1.3 });
  assert.equal(r1.metrics.stretch, 1.3); assert.equal(log[0], 'clone:124800@24000');
  await speak({ ...base, en: 'Hi.', refStretch: 1.3 });
  await speak({ ...base, en: 'Hi.', refStretch: 1 });
  assert.equal(log.filter((s) => s.startsWith('clone:')).length, 2);
});
await t('speak: 英語があれば翻訳しない（翻訳器なしでよい）', async () => {
  const r = await speak({ ja: 'これは使わない', en: '“Yes”。', makeTts: async () => fakeTts([]), refPcm: new Float32Array(32000), refRate: 16000, refKey: 'x', state: {} });
  assert.equal(r.en, '"Yes".');
});
await t('speak: まちがいの知らせ', async () => {
  const base = { makeTts: async () => fakeTts([]), refPcm: new Float32Array(32000), refRate: 16000, refKey: 'x' };
  await assert.rejects(speak({ ...base, ja: '  ', state: {} }), /^Error: empty$/);
  await assert.rejects(speak({ ...base, ja: 'はい', state: {} }), /no-translator/);
  await assert.rejects(speak({ ...base, ja: 'はい', translator: { translate: async () => ' ' }, state: {} }), /translate-empty/);
  await assert.rejects(speak({ ...base, en: 'Hi.', refPcm: null, state: {} }), /ref-none/);
  await assert.rejects(speak({ ...base, en: 'Hi.', refPcm: new Float32Array(16000), state: {} }), /ref-short/);
});

// ---- 静的な点検（このフォルダ） ----
const files = readdirSync(here).filter((f) => /\.(js|mjs|html|md)$/.test(f) && f !== 'test_myvoice.mjs');
const src = Object.fromEntries(files.map((f) => [f, readFileSync(join(here, f), 'utf8')]));
const code = Object.entries(src).filter(([f]) => !f.endsWith('.md'));
await t('通信の口を自分で開かない（モデル・部品の読みこみは部品に任せる）', () => {
  for (const [f, s] of code) {
    assert.ok(!/\bfetch\s*\(|XMLHttpRequest|sendBeacon|new\s+WebSocket|EventSource|RTCPeerConnection/.test(s), f);
  }
});
await t('できた声を保存・書き出し・アップロードする口がない', () => {
  for (const [f, s] of code) {
    assert.ok(!/\bdownload\s*=|\.download\s*=|type\s*=\s*["']file["']|showSaveFilePicker|navigator\.share\b/.test(s), f);
  }
});
await t('画面への差しこみは textContent だけ（innerHTML・eval なし）', () => {
  for (const [f, s] of code) assert.ok(!/innerHTML|outerHTML|insertAdjacentHTML|document\.write|\beval\s*\(|new Function/.test(s), f);
});
await t('読みこむ外の場所は決まったものだけ', () => {
  const all = code.map(([, s]) => s).join('\n');
  const hosts = new Set((all.match(/https:\/\/[a-z0-9.-]+/gi) || []).map((u) => u.toLowerCase()));
  const ok = new Set(['https://cdn.jsdelivr.net', 'https://huggingface.co', 'https://www.npmjs.com', 'https://github.com', 'https://developer.chrome.com']);
  for (const h of hosts) assert.ok(ok.has(h), h);
});
await t('ページ：AI の声の表示・本人の声だけの注意・クレジット欄・水晶は読むだけ', () => {
  const h = src['index.html'];
  assert.ok(h.includes('この声はAIで作りました'));
  assert.ok(h.includes('使えるのは自分の声だけ'));
  assert.ok(h.includes('id="cr"') && h.includes('MV.CREDITS'));
  assert.ok(h.includes("idbGet(MV.CRYSTAL_DB, 'c', 'ja', false)"));
  assert.ok(!/idbPut\([^)]*CRYSTAL/.test(h));
  assert.ok(h.includes("new URL('../../ptts/index.js', location.href)"));
  assert.ok(h.includes('maxlength="200"') && h.includes('maxlength="400"'));
});
await t('ページ：手本をゆっくりにする選択・くらべる・3回測る・数字だけコピー', () => {
  const h = src['index.html'];
  for (const v of ['1', '1.15', '1.3', '1.5']) assert.ok(h.includes('<option value="' + v + '"'), v);
  assert.ok(/<option value="1.3" selected/.test(h));
  for (const id of ['stretch', 'cmp', 'bench', 'copy', 'bres']) assert.ok(h.includes('id="' + id + '"'), id);
  assert.ok(h.includes('MV.summaryText(runs'));
  assert.ok(h.includes("const MODEL_BASE = ''"));   // 置き場はキングが同意して用意してから入れる
});
await t('音声認識の確認ページ：版とモデルの版を固定・状態の形・大きさの注意・聞いた声は外に出さない', () => {
  const h = src['asr-check.html'];
  assert.ok(h.includes('parakeet.js@1.4.4/+esm'));
  assert.ok(h.includes("'amazake13/Haas-ja-v1.0-onnx'"));
  assert.ok(/REV = 'f042fb2926330a369ace2c32996b9de6e15e0bdf'/.test(h));
  assert.ok(h.includes('[2, 1, 20480]'));
  assert.ok(h.includes('660MB'));
  assert.ok(h.includes('Wi-Fi'));
  assert.ok(!/MediaRecorder[\s\S]*idbPut/.test(h));
});
await t('ページの中のスクリプトが文法どおり', () => {
  for (const f of ['index.html', 'asr-check.html']) {
    const m = src[f].match(/<script type="module">([\s\S]*?)<\/script>/);
    assert.ok(m, f);
    const r = spawnSync(process.execPath, ['--input-type=module', '--check'], { input: m[1], encoding: 'utf8' });
    assert.equal(r.status, 0, f + ' ' + r.stderr);
  }
});
await t('ほかのファイルも文法どおり', () => {
  for (const f of ['core.js', 'core.cjs.js', 'engines.js', 'pipeline.js']) {
    const r = spawnSync(process.execPath, ['--check', join(here, f)], { encoding: 'utf8' });
    assert.equal(r.status, 0, f + ' ' + r.stderr);
  }
});
await t('声のファイル・録音・鍵を置いていない', () => {
  const bad = readdirSync(here).filter((f) => /\.(wav|mp3|m4a|webm|ogg|opus|kvp|npy|onnx|bin|safetensors|pem|key)$/i.test(f) || /^\.env/.test(f));
  assert.deepEqual(bad, []);
  for (const [f, s] of Object.entries(src)) assert.ok(!/(api[_-]?key|secret|token)\s*[:=]\s*['"][A-Za-z0-9_\-]{12,}/i.test(s), f);
});

// ---- 速さをそろえる・流しながら鳴らす（2026-12-16 追加） ----
const SR = 24000;
const tone = (sec, f = 200, amp = 0.5) => { const n = Math.round(sec * SR), x = new Float32Array(n); for (let i = 0; i < n; i++) x[i] = amp * Math.sin(2 * Math.PI * f * i / SR) * (0.6 + 0.4 * Math.sin(2 * Math.PI * 4 * i / SR)); return x; };
const sil = (sec) => new Float32Array(Math.round(sec * SR));
const crossings = (x) => { let c = 0; for (let i = 1; i < x.length; i++) if ((x[i - 1] < 0) !== (x[i] < 0)) c++; return c; };
const phrase = (lead, trail) => MV.concat([sil(lead), tone(1.2), sil(0.12), tone(1.0), sil(0.2), tone(0.8), sil(trail)]);
await t('speechMap: 前後の無音を除き、文の中の間を見つける', () => {
  const m = MV.speechMap(phrase(0.4, 0.5), SR);
  assert.ok(Math.abs(m.sec - 3.32) < 0.03, m.sec);
  assert.equal(m.gaps.length, 2);
});
await t('speechWpm: 前後の無音の長さが違っても速さは2%以内（短い文のばらつき対策）', () => {
  const a = MV.speechWpm(phrase(0.05, 0.05), SR, 12), b = MV.speechWpm(phrase(0.6, 0.9), SR, 12);
  assert.ok(Math.abs(a - b) / a < 0.02, a + ' ' + b);
  assert.ok(MV.wpm(phrase(0.6, 0.9).length / SR * 1000, 12) < a * 0.8);   // 全体の長さで割ると遅く出てしまう
});
await t('paceOut: 毎分約217語を150に寄せる。伸ばしは1.25倍まで・間は1つ0.18秒まで・目標より遅くしない', () => {
  const x = phrase(0.4, 0.5);
  const r = MV.paceOut(x, SR, 12, 150);
  assert.ok(r.before > 210 && r.before < 225, r.before);
  assert.ok(r.stretch <= MV.PACE_MAX_STRETCH + 1e-9);
  assert.ok(r.pauseAddMs <= 2 * MV.PACE_GAP_ADD * 1000 + 1);
  assert.ok(r.after >= 150 && r.after < r.before, r.after);
  assert.ok(Math.abs(MV.speechWpm(r.pcm, SR, 12) - r.after) / r.after < 0.02);
  const r2 = MV.paceOut(x, SR, 12, 175);
  assert.ok(Math.abs(r2.after - 175) < 3, r2.after);     // 上限の中なら目標どおり
});
await t('paceOut: 遅い声は速くしない・目標0はそろえない・音の高さは変えない', () => {
  const x = phrase(0.1, 0.1);
  const slowR = MV.paceOut(x, SR, 8, 160);                // 毎分約145語
  assert.equal(slowR.stretch, 1); assert.equal(slowR.pauseAddMs, 0);
  const off = MV.paceOut(x, SR, 12, 0);
  assert.equal(off.stretch, 1);
  const one = tone(2), r = MV.paceOut(one, SR, 10, 240);  // 間のない1かたまり（毎分300語）
  const per = (y) => crossings(y) / (y.length / SR);
  assert.ok(Math.abs(per(r.pcm.subarray(1200, r.pcm.length - 3600)) - per(one)) / per(one) < 0.03);
});
await t('StreamStretch: 少しずつ入れても、まとめて伸ばしたのと同じ音になる', () => {
  const x = phrase(0.2, 0.2);
  for (const f of [1, 1.15, 1.25, 1.6]) {
    for (const step of [1920 * 3, 1920 * 12, 777]) {
      const ss = new MV.StreamStretch(SR, f), parts = [];
      for (let i = 0; i < x.length; i += step) parts.push(ss.push(x.subarray(i, i + step)));
      parts.push(ss.end());
      const on = MV.concat(parts), off = MV.stretch(x, SR, f);
      assert.equal(on.length, off.length, f + '/' + step);
      let md = 0; for (let i = 0; i < on.length; i++) md = Math.max(md, Math.abs(on[i] - off[i]));
      assert.ok(md < 1e-6, f + '/' + step + ' ' + md);
    }
  }
});
await t('streamSim / streamMinStart: 作るのが遅いと、すぐ鳴らすと止まる。最短の待ち時間なら止まらない', () => {
  // 1秒分の声を2.5秒かけて作る（キングの実機に近い）。最初の音は約1秒
  const ch = []; for (let i = 0; i < 6; i++) ch.push({ at: 1000 + i * 2500, sec: 1 });
  const now = MV.streamSim(ch, 0);
  assert.equal(now.stalls, 5);
  const ms = MV.streamMinStart(ch);
  assert.equal(ms, 8500);                                // 最後が届く13.5秒 − それより前の声5秒
  assert.equal(MV.streamSim(ch, ms).stalls, 0);
  // 1.6倍に伸ばすと待ち時間は短くなる
  const ch2 = ch.map((c) => ({ at: c.at, sec: c.sec * 1.6 }));
  assert.ok(MV.streamMinStart(ch2) < ms);
  assert.equal(MV.streamSim(ch2, MV.streamMinStart(ch2)).stalls, 0);
  // 見積もりの式：声の長さ×(作る倍率−伸ばし)＋余裕
  assert.equal(MV.streamLeadMs(6, 2.5, 1, 1000), 9300);
  assert.equal(MV.streamLeadMs(6, 0.5, 1, 800), 800);
});
await t('speak: 速さをそろえると再生は1倍・計算の結果が入る', async () => {
  const tts = { sampleRate: 24000, async cloneVoice() { return 'v'; },
    async generate(text, o) { o.onChunk(phrase(0.4, 0).subarray(0, 48000)); o.onChunk(phrase(0.4, 0.5).subarray(48000)); return { audioDuration: 4.22 }; } };
  const r = await speak({ en: 'one two three four five six seven eight nine ten eleven twelve', makeTts: async () => tts, refPcm: new Float32Array(32000), refRate: 16000, refKey: 'p', state: {}, pace: 150 });
  const m = r.metrics;
  assert.equal(r.chunks.length, 1); assert.equal(r.rawChunks.length, 2);
  assert.equal(m.rate, 1); assert.equal(m.pace, 150);
  assert.ok(m.wpmSpeech > 210 && m.wpmOut >= 150 && m.wpmOut < m.wpmSpeech);
  assert.ok(m.simNow && typeof m.simMinStartMs === 'number' && m.rtf >= 0);
  const txt = MV.summaryText([m], {});
  assert.ok(txt.includes('話している部分だけで毎分') && txt.includes('そろえた後'));
  assert.ok(!txt.includes('one two'));                    // 文は入らない
});
await t('ページ：速さの目標と流しながら鳴らすの切りかえがある・保存の口は増やしていない', () => {
  const h = src['index.html'];
  assert.ok(h.includes('id="pace"') && h.includes('value="150" selected') && h.includes('id="stream"'));
  assert.ok(h.includes('この声はAIで作りました。'));
  assert.ok(!/download=|showSaveFilePicker|navigator\.share\(/.test(h));
});

console.log('myvoice tests OK (' + n + '/' + n + ')');
