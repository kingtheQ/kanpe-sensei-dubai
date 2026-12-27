/* 口の形を1枚に並べて PNG にする(確認用)。node sheet.js out.png */
var M=require('../mouth.js'),zlib=require('zlib'),fs=require('fs');
var S=process.argv[3]?JSON.parse(process.argv[3]):[['rest'],['th',{ring:1}],['bite',{mark:'x'}],['th',{mark:'o'}],['th',{voice:1}],['th',{voice:1,air:1}],['e',{voice:1,air:1}],['m',{voice:1}],['n',{voice:1}],['r',{voice:1}],['z',{voice:1,mark:'x'}]];
var c=4,r=Math.ceil(S.length/c),w=M.W*c,h=M.H*r,o=Buffer.alloc((w*3+1)*h);
S.forEach(function(s,i){var b=M.rgba(new Uint8ClampedArray(M.W*M.H*4),M.draw(Object.assign({p:M.POSE[s[0]],T:.37},s[1]||{})));
 for(var y=0;y<M.H;y++)for(var x=0;x<M.W;x++){var q=(y*M.W+x)*4,d=((i/c|0)*M.H+y)*(w*3+1)+1+((i%c)*M.W+x)*3;o[d]=b[q];o[d+1]=b[q+1];o[d+2]=b[q+2]}});
function crc(b){var t=crc.t||(crc.t=Array.from({length:256},function(_,n){for(var k=0;k<8;k++)n=n&1?0xedb88320^(n>>>1):n>>>1;return n>>>0})),v=~0;for(var i=0;i<b.length;i++)v=t[(v^b[i])&255]^(v>>>8);return ~v>>>0}
function ck(t,d){var a=Buffer.concat([Buffer.from(t),d]),l=Buffer.alloc(4),e=Buffer.alloc(4);l.writeUInt32BE(d.length);e.writeUInt32BE(crc(a));return Buffer.concat([l,a,e])}
var ih=Buffer.alloc(13);ih.writeUInt32BE(w,0);ih.writeUInt32BE(h,4);ih[8]=8;ih[9]=2;
fs.writeFileSync(process.argv[2],Buffer.concat([Buffer.from([137,80,78,71,13,10,26,10]),ck('IHDR',ih),ck('IDAT',zlib.deflateSync(o)),ck('IEND',Buffer.alloc(0))]));
