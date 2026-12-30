/* お手本の声を、ページと同じ耳で測って、「短い」と見る長さを決める: 短い = つぶす版とはっきり版のまんなか(か、つぶす版の1.2倍)まで。短すぎる = つぶす版の3割より短い(物音など) */
const fs=require('fs'),{execFileSync}=require('child_process'),H=__dirname+'/..',E=require(H+'/ear.js');
const dur=f=>{const b=execFileSync('ffmpeg',['-loglevel','error','-i',f,'-af','apad=pad_dur=0.8','-f','f32le','-ar','48000','-ac','1','-'],{maxBuffer:1e8}),x=new Float32Array(b.buffer.slice(b.byteOffset,b.byteOffset+b.length)),J=E.hear();let t=0,m=0;for(let o=0;o+1440<=x.length;o+=576){t+=12;const r=J.push(E.frame(x,o,48000),t);if(r)m=Math.max(m,r.dur)}return m};
if(require.main===module){const T=JSON.parse(fs.readFileSync(H+'/times.json'));T.lim={};for(const k of Object.keys(JSON.parse(fs.readFileSync(H+'/lines.json')))){const r=dur(`${H}/voice/${k}-r.mp3`),c=dur(`${H}/voice/${k}-c.mp3`);T.lim[k]=[Math.round(r*.3),Math.round(Math.max((r+c)/2,r*1.2)),r,c]}fs.writeFileSync(H+'/times.json',JSON.stringify(T));console.log(T.lim)}
module.exports={dur};
