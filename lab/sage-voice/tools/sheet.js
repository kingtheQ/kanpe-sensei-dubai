/* 口の形を1枚に並べて PNG にする(確認用)。NODE_PATH=<@napi-rs/canvas を入れた場所>/node_modules node sheet.js out.png [形の一覧] [1枚の幅] [列] */
var M=require('../mouth.js'),fs=require('fs'),cv=require('@napi-rs/canvas');
var S=process.argv[3]?JSON.parse(process.argv[3]):[['rest'],['th',{ring:1}],['bite',{mark:'x',bite:1}],['th',{mark:'o',air:1}],['th',{voice:1,air:1}],['e',{voice:1,air:1}],['m',{voice:1}],['n',{voice:1}],['r',{voice:1}],['z',{voice:1,mark:'x'}]];
var w=+process.argv[4]||540,h=Math.round(w*M.H/M.W),c=+process.argv[5]||4,O=cv.createCanvas(w*c,h*Math.ceil(S.length/c)),o=O.getContext('2d');
S.forEach(function(s,i){var a=cv.createCanvas(w,h);M.draw(a.getContext('2d'),w,h,Object.assign({p:M.POSE[s[0]],T:.37},s[1]||{}));o.drawImage(a,(i%c)*w,(i/c|0)*h)});
fs.writeFileSync(process.argv[2],O.toBuffer('image/png'));
