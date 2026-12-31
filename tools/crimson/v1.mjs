import{lataria}from'./lataria.mjs';import fs from'fs';const t=Date.now(),L=lataria(null,{h:+process.argv[2]||.016});const J=[];let c={};
for(const[pn,mt,m]of L.saida){c[pn+'/'+mt]=(c[pn+'/'+mt]||0)+m.i.length/3;for(const s of[1,-1]){J.push({k:mt,p:m.p.map(p=>[p[0],p[1],p[2]*s]).flat().map(v=>+v.toFixed(5)),n:m.n.map(p=>[p[0],p[1],p[2]*s]).flat().map(v=>+v.toFixed(4)),i:s>0?m.i:m.i.map((_,i)=>m.i[i%3==1?i+1:i%3==2?i-1:i])})}}
fs.writeFileSync('out/v1.json',JSON.stringify(J));console.log(Date.now()-t+'ms',c,Object.values(c).reduce((a,b)=>a+b)*2)
