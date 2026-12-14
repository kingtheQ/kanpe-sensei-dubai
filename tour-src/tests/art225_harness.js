// タスク225 の恒常テスト(test_haneda225.py)用: tour-src/art.js の ART の表(var ART={...})だけを node で読み、JSON で出す。ブラウザ不要
// 使い方: node tour-src/tests/art225_harness.js tour-src/art.js
const fs=require('fs');const src=fs.readFileSync(process.argv[2],'utf8');
const i=src.indexOf('var ART={');let d=0,j=i+8;for(;j<src.length;j++){const c=src[j];if(c==='{')d++;else if(c==='}'){d--;if(d===0)break}}
const lit=src.slice(i+8,j+1);
const env=new Proxy({},{has:()=>true,get:(t,k)=>k===Symbol.unscopables?undefined:(k in globalThis?globalThis[k]:undefined)});
const ART=new Function('env','with(env){return ('+lit+')}')(env);
process.stdout.write(JSON.stringify(ART));
