/* 物の声を「耳」に聞かせて、母音の始まりと終わり(ミリ秒)・どちらに聞こえたかを出す。 node times.js <ear.js> <net.json> <ソースのフォルダ> */
const E=require(require('path').resolve(process.argv[2])),fs=require('fs'),cp=require('child_process'),W=JSON.parse(fs.readFileSync(process.argv[3])),H=process.argv[4],T={};
for(const k of ['cap','cup','bag','bug','hat','hut']){const b=cp.execFileSync('ffmpeg',['-loglevel','error','-i',H+'/voice/'+k+'.mp3','-ac','1','-ar','16000','-f','f32le','-'],{maxBuffer:1e8}),x=new Float32Array(b.buffer.slice(b.byteOffset,b.byteOffset+b.length)),y=new Float32Array(x.length+6400);y.set(x);
 const F=[];for(let o=0;o+480<=y.length;o+=80)F.push([o/16,E.frame(y,o,16000)]);const pk=Math.max(...F.map(f=>f[1].rms)),V=F.filter(f=>f[1].rms>pk*.4&&f[1].v>.5);const J=E.judge(W);let r=null;for(const [t,f] of F)r=J.push(f,t)||r;
 T[k]=[Math.round(V[0][0]+8),Math.round(V[V.length-1][0]+22),Math.round(x.length/16)];console.log(k,T[k],r&&['cap側','cup側','まんなか','ほか'][r.k],r&&r.s.toFixed(1))}
fs.writeFileSync(H+'/times.json',JSON.stringify(T));
