/* タスク247(恒常テストの道具・ブラウザ不要): 生成ページを node の vm で動かし、正式な絵(PNG)を持つ相手(SP[k].png)の一覧を JSON で出す。
   使い方: node sp247_harness.js <ページの index.html> */
const fs=require('fs'),vm=require('vm');
const src=fs.readFileSync(__dirname+'/exit239_harness.js','utf8');
eval(src.slice(src.indexOf('function stub'),src.indexOf('const file=process.argv[2]')));
const r=boot(process.argv[2],{chk:1});let o;
try{o=r.ctx.__T239.ev('JSON.stringify(Object.keys(SP).filter(function(k){return SP[k].png}).map(function(k){return [k,SP[k].png]}))')}catch(e){o='[]'}
console.log(o);
