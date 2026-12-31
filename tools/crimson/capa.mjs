// carro coberto: o corpo com folga, pano caindo até o chão com dobras
import{D}from'./forma.mjs';import{field}from'./corpo.mjs';import{isca,cl,poe}from'./geo.mjs';import fs from'fs';
const F=field({...D,pocket:null,line:null,crest:null}).F,at=(x,y,z)=>F(x,Math.max(y,.60),Math.abs(z)),ss=(a,b,x)=>{x=cl((x-a)/(b-a),0,1);return x*x*(3-2*x)};
const G=(x,y,z)=>{let s=0;for(const[a,b,c]of[[0,0,0],[.09,0,0],[-.09,0,0],[0,.07,0],[0,-.07,0],[0,0,.09],[0,0,-.09]])s+=at(x+a,y+b,z+c);const v=s/7-.055,k=1-ss(.05,.75,y),t=Math.atan2(z*2.2,x);return Math.max(v-k*(.045+.030*Math.sin(t*23+Math.sin(t*7)*1.5)+.014*Math.sin(t*51)),-y+.004)};
const m=isca(G,[-2.42,-.03,-1.16],[2.42,1.62,1.16],.036,5200);fs.writeFileSync('out/capa.json',JSON.stringify({p:m.p.map(p=>p.map(v=>+v.toFixed(4))),n:m.n.map(p=>p.map(v=>+v.toFixed(3))),i:m.i}));console.log(m.i.length/3)
