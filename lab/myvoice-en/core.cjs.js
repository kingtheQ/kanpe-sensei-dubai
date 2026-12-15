/* core.js を ES モジュールから読むための入口。
   ブラウザでは core.js が globalThis.MVCORE に入り、node では module.exports が default に入る */
import * as ns from './core.js';
const M = (ns && ns.default && ns.default.cleanJa) ? ns.default : globalThis.MVCORE;
export default M;
