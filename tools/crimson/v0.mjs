import{D,malha}from'./forma.mjs';import fs from'fs';const t=Date.now(),{P,X,grad}=malha(+process.argv[2]||.02);const N=P.map(p=>{const g=grad(p),l=Math.hypot(...g)||1;return g.map(v=>v/l)});
fs.writeFileSync('out/v0.json',JSON.stringify({p:P.flat().map(v=>+v.toFixed(5)),n:N.flat().map(v=>+v.toFixed(4)),i:X}));console.log(P.length,X.length/3,Date.now()-t+'ms')
