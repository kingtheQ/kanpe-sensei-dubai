/* 翻訳のしかた（試作）。どれも文を端末の外に送らない。
   - chrome : Chrome 内蔵の翻訳（Translator API）。言語パックは Chrome が入れる。文は端末内で訳す（Google の説明）。
   - opus   : Opus-MT ja→en を Transformers.js で端末内で動かす。初回だけモデル約109MB を読みこむ（Cache Storage に残る）。
   - manual : 英語を自分で書く（翻訳を使わない）。
   読みこむ先（モデル・部品だけ）：cdn.jsdelivr.net（Transformers.js と ONNX Runtime）、huggingface.co（モデル）。 */

export const TF_URL = 'https://cdn.jsdelivr.net/npm/@huggingface/transformers@4.3.2';
export const OPUS_MODEL = 'Xenova/opus-mt-ja-en';   // q8 で encoder 50.7MB + decoder 58.0MB（2026-12-13 の一覧）

// 端末で何が使えるか（ダウンロードは始めない）
export async function probe(g = globalThis) {
  const caps = { translator: 'none', wasm: typeof g.WebAssembly === 'object', webgpu: !!(g.navigator && g.navigator.gpu) };
  try {
    if (g.Translator && typeof g.Translator.availability === 'function') {
      caps.translator = await g.Translator.availability({ sourceLanguage: 'ja', targetLanguage: 'en' });
    }
  } catch (e) { caps.translator = 'error'; }
  return caps;
}

// 翻訳器を作る。onProgress({label, loaded, total}) で読みこみの進みを知らせる
export async function createTranslator(id, { g = globalThis, imp = (u) => import(u), onProgress } = {}) {
  if (id === 'manual') return { id, translate: async () => null, destroy() {} };

  if (id === 'chrome') {
    if (!g.Translator) throw new Error('chrome-unavailable');
    const t = await g.Translator.create({
      sourceLanguage: 'ja', targetLanguage: 'en',
      monitor(m) {
        try { m.addEventListener('downloadprogress', (e) => onProgress && onProgress({ label: 'Chrome の翻訳パック', loaded: e.loaded, total: 1 })); } catch (e) {}
      }
    });
    return { id, translate: async (text) => String(await t.translate(text)), destroy() { try { t.destroy(); } catch (e) {} } };
  }

  if (id === 'opus') {
    const tf = await imp(TF_URL);
    try { tf.env.allowLocalModels = false; tf.env.useBrowserCache = true; } catch (e) {}
    const files = {};
    const pipe = await tf.pipeline('translation', OPUS_MODEL, {
      dtype: 'q8',
      progress_callback: (p) => {
        if (!p || !p.file || !(p.total > 0)) return;
        files[p.file] = { loaded: p.loaded || 0, total: p.total };
        let L = 0, T = 0; for (const k in files) { L += files[k].loaded; T += files[k].total; }
        onProgress && onProgress({ label: '翻訳モデル', loaded: L, total: T });
      }
    });
    return {
      id,
      translate: async (text) => {
        const out = await pipe(text, { max_new_tokens: 256 });
        const first = Array.isArray(out) ? out[0] : out;
        return String((first && (first.translation_text || first.generated_text)) || '');
      },
      destroy() { try { pipe.dispose && pipe.dispose(); } catch (e) {} }
    };
  }
  throw new Error('unknown-engine:' + id);
}
