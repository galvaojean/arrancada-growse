import{C,FAROL,LANT}from'./carros.mjs';import{monta,leve}from'./monta.mjs';import fs from'fs';import zlib from'zlib';
const J={},B=[];let off=0;const put=b=>{while(off%4){B.push(Buffer.from([0]));off++}const o=off;B.push(b);off+=b.length;return o};
const pack=a=>{const v=a.c.length,lo=[1e9,1e9,1e9],hi=[-1e9,-1e9,-1e9];
 // ordem de uso dos vértices: índices em diferença comprimem bem
 const mp=new Int32Array(v).fill(-1),ord=[];for(const i of a.i)if(mp[i]<0){mp[i]=ord.length;ord.push(i)}const n=ord.length;
 for(const i of ord)for(let k=0;k<3;k++){lo[k]=Math.min(lo[k],a.p[i*3+k]);hi[k]=Math.max(hi[k],a.p[i*3+k])}const s=lo.map((l,k)=>(hi[k]-l)/65535||1),P=new Uint16Array(n*3),N=new Int8Array(n*3),K=new Uint8Array(n),U=new Uint8Array(n*2),I=new Uint16Array(a.i.length);let uv=0;
 ord.forEach((i,j)=>{for(let k=0;k<3;k++){P[j+k*n]=Math.round((a.p[i*3+k]-lo[k])/s[k]);N[j+k*n]=Math.round(Math.max(-1,Math.min(1,a.n[i*3+k]))*127)}K[j]=Math.round(a.c[i]*255);for(let k=0;k<2;k++){const u=a.u[i*2+k];if(u)uv=1;U[j+k*n]=Math.round(Math.max(0,Math.min(1,u))*255)}});
 a.i.forEach((i,j)=>I[j]=mp[i]);if(n>65535)throw Error('grande');
 const D=new Uint16Array(I.length);let pr=0;for(let i=0;i<I.length;i++){const d=(I[i]-pr)<<16>>16;D[i]=(d<<1^d>>31)&65535;pr=I[i]}const Q=new Uint16Array(P.length);for(let k=0;k<3;k++){let p=0;for(let i=0;i<n;i++){const d=(P[i+k*n]-p)<<16>>16;Q[i+k*n]=(d<<1^d>>31)&65535;p=P[i+k*n]}}
 const sp=u=>{const b=Buffer.from(u.buffer,u.byteOffset,u.byteLength),o=Buffer.alloc(b.length),h=b.length/2;for(let i=0;i<h;i++){o[i]=b[i*2];o[i+h]=b[i*2+1]}return o};
 return{n,m:I.length,lo:lo.map(x=>+x.toFixed(5)),s:s.map(x=>+x.toPrecision(6)),p:put(sp(Q)),i:put(sp(D)),q:put(Buffer.from(N.buffer)),c:put(Buffer.from(K.buffer)),...(uv?{u:put(Buffer.from(U.buffer))}:{})}};
for(const k in C){const o=monta(C[k],{h:/^(supr|hipr|gtm|cupm|sport|wagon|suvs)$/.test(k)?.018:.021,alvo:4400}),r={info:o.info,f:FAROL[k],t:LANT[k],m:{},lo:leve(o).map(pack)};for(const n in o)if(n!='info')r.m[n]=pack(o[n]);J[k]=r;console.log(k,Object.entries(r.m).map(([n,a])=>n+' '+a.m/3).join(', '),'| leve',r.lo.map(a=>a.m/3).join('+'))}
{const B2=await import('../cr/bin.mjs');// Crimson: versão de corrida
 B2.completa();const X=B2.cria(),[t,lo]=B2.corrida(X.J,X.pack);const F=X.fim(),n=F.readUInt32LE(0),jx=JSON.parse(F.slice(4,4+n)),base=put(F.slice(4+n)),mv=a=>{for(const k of['p','i','N','c','k','u'])if(a[k]!=null)a[k]+=base;return a};for(const k in jx.crim.m)mv(jx.crim.m[k]);mv(jx.crim.r.aro);mv(jx.crim.r.mis);jx.crim.lo=lo.map(pack);J.crim=jx.crim;console.log('crim',t)}
let j=Buffer.from(JSON.stringify(J));while((j.length+4)%4)j=Buffer.concat([j,Buffer.from(' ')]);const h=Buffer.alloc(4);h.writeUInt32LE(j.length);const all=Buffer.concat([h,j,...B]);fs.writeFileSync('../g/assets/carros.raw',all);fs.writeFileSync('../g/assets/carros.bin',zlib.gzipSync(all,{level:9}));console.log('bruto',all.length,'comprimido',fs.statSync('../g/assets/carros.bin').size);
