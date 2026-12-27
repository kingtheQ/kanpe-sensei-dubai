/* 声づくりを速くする(水晶玉の試作だけ)。ゲームと同じ部品 ../../ptts/worker.js を、中身を変えずに使う。
   元の部品は、声の「おぼえ書き」を いつも1000コマぶん(約49MB)、1コマごとに出し入れしていた。この試作で使うのは多くて約290コマなので、入れものを N コマに小さくする。計算の中身・重み・声は同じ。 */
import '../../ptts/worker.js';
const N=320,LO=N&127|128,HI=N>>7;
/* モデルの入口と出口に書いてある大きさ [..,1000,16,64] だけを N に書きかえる(長さの変わらない2バイト) */
const P=[0x0a,3,8,0xe8,7,0x0a,2,8,0x10,0x0a,2,8,0x40];
function shrink(b){let n=0;for(let i=b.indexOf(0xe8);i>=0;i=b.indexOf(0xe8,i+1)){if(b[i+1]!==7)continue;let k=0;while(k<P.length&&b[i-3+k]===P[k])k++;if(k===P.length){b[i]=LO;b[i+1]=HI;n++}}return n}
const parse=JSON.parse;let ok=false;
JSON.parse=(...a)=>{const o=parse(...a);if(ok&&o&&o.flow_lm_state_manifest)o.flow_lm_state_manifest.forEach(e=>{if(e.shape.length===5&&e.shape[2]===1000)e.shape[2]=N});return o};
const run=self.onmessage;
self.onmessage=async e=>{const m=e.data;if(m&&m.type==='init'&&!ok&&!m.payload.slow)try{const x=await import(m.payload.ortBaseUrl+'ort.min.mjs'),S=(x.default||x).InferenceSession,mk=S.create.bind(S);S.create=(b,o)=>{if(b instanceof Uint8Array&&b.length>5e7){const k=shrink(b);if(!k)throw new Error('shape');postMessage({type:'fast',k,n:(x.default||x).env.wasm.numThreads})}return mk(b,o)};ok=true}catch(_){}return run.call(self,e)};
