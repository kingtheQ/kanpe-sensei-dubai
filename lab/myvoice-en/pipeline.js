/* 日本語テキスト → 英語 → 自分の声 の流れ（試作）。時間を段ごとに測る。
   ここは通信しない。翻訳器と声の部品は外から渡す（恒常テストは作り物を渡す）。 */
import MV from './core.cjs.js';

const now = () => (globalThis.performance && performance.now) ? performance.now() : Date.now();

// state: { tts, voiceRef, voiceKey } を呼び出し側が持ち、2回目からは読みこみ・手本の準備を省く
export async function speak({ ja, en, translator, makeTts, refPcm, refRate, refKey, refStretch, state, targetWpm, onChunk, onStage }) {
  const m = {}; const t0 = now();
  const stage = (s) => { try { onStage && onStage(s); } catch (e) {} };

  // 1 英語にする（英語が渡されたらそれを使う）
  let text = MV.cleanEn(en || '');
  if (!text) {
    const src = MV.cleanJa(ja);
    if (!src) throw new Error('empty');
    if (!translator) throw new Error('no-translator');
    stage('translate');
    const a = now();
    const out = await translator.translate(src);
    m.translateMs = now() - a;
    text = MV.cleanEn(out || '');
    if (!text) throw new Error('translate-empty');
  }
  m.words = MV.wordsOf(text);

  // 2 声のしくみ（初回だけ読みこむ）
  let cached = true;
  if (!state.tts) {
    stage('load'); cached = false;
    const a = now();
    state.tts = await makeTts();
    m.loadMs = now() - a;
  }
  // 3 声の手本（手本かゆっくりの倍率が変わったときだけ作り直す）
  const factor = Number(refStretch) > 0 ? Number(refStretch) : 1;
  const key = refKey + '|' + factor;
  if (!state.voiceRef || state.voiceKey !== key) {
    const chk = MV.refCheck(refPcm ? refPcm.length / refRate : 0);
    if (!chk.ok) throw new Error('ref-' + chk.why);
    stage('voice'); cached = false;
    const a = now();
    const prep = MV.prepRef(refPcm, refRate, factor);   // 24kHz にそろえ、手本をゆっくりにする（早口対策）
    state.voiceRef = await state.tts.cloneVoice(prep.pcm, { inputSampleRate: prep.rate });
    state.voiceKey = key;
    m.voiceMs = now() - a;
  }
  m.stretch = factor;
  // 4 英語の声を作る（最初の音までの時間も測る）
  stage('generate');
  const chunks = []; const g0 = now(); let first = -1;
  const met = await state.tts.generate(text, {
    voice: state.voiceRef,
    onChunk: (a) => { if (first < 0) first = now() - g0; chunks.push(a); try { onChunk && onChunk(a); } catch (e) {} }
  });
  m.genMs = now() - g0;
  m.firstAudioMs = first < 0 ? m.genMs : first;
  const sr = state.tts.sampleRate || 24000;
  let n = 0; for (const c of chunks) n += c.length;
  m.audioSec = (met && met.audioDuration) || n / sr;
  m.wpm = MV.wpm(m.audioSec * 1000, m.words);
  m.target = MV.clampWpm(targetWpm);
  m.rate = MV.fitRate(m.audioSec * 1000, m.words, m.target);
  m.totalMs = now() - t0;
  m.cached = cached;
  stage('done');
  return { en: text, chunks, sampleRate: sr, metrics: m };
}
