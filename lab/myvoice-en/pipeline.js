/* 日本語テキスト → 英語 → 自分の声 の流れ（試作）。時間を段ごとに測る。
   ここは通信しない。翻訳器と声の部品は外から渡す（恒常テストは作り物を渡す）。 */
import MV from './core.cjs.js';

const now = () => (globalThis.performance && performance.now) ? performance.now() : Date.now();

// state: { tts, voiceRef, voiceKey } を呼び出し側が持ち、2回目からは読みこみ・手本の準備を省く
// pace：毎分◯語にそろえる（0 ならそろえない＝前と同じく速すぎるときだけ再生を遅くする）2026-12-16 追加
export async function speak({ ja, en, translator, makeTts, refPcm, refRate, refKey, refStretch, state, targetWpm, pace, onChunk, onStage }) {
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
  const chunks = []; const arrivals = []; const g0 = now(); let first = -1;
  const met = await state.tts.generate(text, {
    voice: state.voiceRef,
    onChunk: (a, meta) => {
      const at = now() - g0;
      if (first < 0) first = at;
      chunks.push(a); arrivals.push({ at, n: a.length });
      try { onChunk && onChunk(a, meta); } catch (e) {}
    }
  });
  m.genMs = now() - g0;
  m.firstAudioMs = first < 0 ? m.genMs : first;
  const sr = state.tts.sampleRate || 24000;
  let n = 0; for (const c of chunks) n += c.length;
  m.audioSec = (met && met.audioDuration) || n / sr;
  m.wpm = MV.wpm(m.audioSec * 1000, m.words);
  m.target = MV.clampWpm(targetWpm);
  m.rate = MV.fitRate(m.audioSec * 1000, m.words, m.target);
  m.rtf = m.audioSec > 0 ? Math.round(m.genMs / 1000 / m.audioSec * 100) / 100 : 0;   // 作る時間 ÷ 声の長さ
  // 前後の無音を除いた「話している部分」の速さ（短い文ほど無音の分でばらつくため）
  let out = chunks;
  const all = MV.concat(chunks);
  m.wpmSpeech = MV.speechWpm(all, sr, m.words);
  let slow = 1;
  const p = Number(pace) || 0;
  if (p > 0) {
    const r = MV.paceOut(all, sr, m.words, p);
    out = [r.pcm];
    m.pace = p; m.wpmOut = r.after; m.paceStretch = r.stretch; m.pauseAddMs = r.pauseAddMs;
    m.rate = 1;   // そろえたので、再生では遅くしない
    slow = r.before > 0 && r.after > 0 ? r.before / r.after : 1;
  }
  // 流しながら鳴らしたらどうなったか（届いた時刻から計算する。実際には鳴らしていない）
  const sim = arrivals.map((c) => ({ at: c.at, sec: c.n / sr * slow }));
  m.simNow = MV.streamSim(sim, 0);                 // 最初の音が届いたらすぐ鳴らす
  m.simMinStartMs = MV.streamMinStart(sim);        // 途中で止まらない最短の鳴り始め
  m.totalMs = now() - t0;
  m.cached = cached;
  stage('done');
  return { en: text, chunks: out, rawChunks: chunks, sampleRate: sr, metrics: m };
}
