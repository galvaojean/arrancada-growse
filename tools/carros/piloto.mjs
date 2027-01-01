// piloto de macacão: corpo por distância com dobras de tecido -> malha -> simplificada -> pessoas.bin (chave "piloto")
import{MeshoptSimplifier as S}from'meshoptimizer';import fs from'fs';
const cl=(x,a,b)=>Math.min(b,Math.max(a,x)),lp=(a,b,k)=>a+(b-a)*k,ss=(a,b,x)=>{x=cl((x-a)/(b-a),0,1);return x*x*(3-2*x)};
const sm=(a,b,k)=>{const h=Math.max(k-Math.abs(a-b),0)/k;return Math.min(a,b)-h*h*k*.25};
const cone=(p,a,b,r1,r2)=>{const x=b[0]-a[0],y=b[1]-a[1],z=b[2]-a[2],u=p[0]-a[0],v=p[1]-a[1],w=p[2]-a[2],h=cl((u*x+v*y+w*z)/(x*x+y*y+z*z),0,1);return Math.hypot(u-x*h,v-y*h,w-z*h)-lp(r1,r2,h)};
const ell=(p,c,r)=>{const x=(p[0]-c[0])/r[0],y=(p[1]-c[1])/r[1],z=(p[2]-c[2])/r[2],k=Math.hypot(x,y,z),g=Math.hypot(x/r[0],y/r[1],z/r[2]);return k<1e-6?-Math.min(...r):k*(k-1)/g};
const R=new Float32Array(32768);{let s=7;for(let i=0;i<R.length;i++){s=(s*16807)%2147483647;R[i]=s/2147483647}}
const no=(x,y,z)=>{const a=Math.floor(x),b=Math.floor(y),c=Math.floor(z);let u=x-a,v=y-b,w=z-c;u=u*u*(3-2*u);v=v*v*(3-2*v);w=w*w*(3-2*w);const q=(i,j,k)=>R[((i&31)|((j&31)<<5)|((k&31)<<10))];return lp(lp(lp(q(a,b,c),q(a+1,b,c),u),lp(q(a,b+1,c),q(a+1,b+1,c),u),v),lp(lp(q(a,b,c+1),q(a+1,b,c+1),u),lp(q(a,b+1,c+1),q(a+1,b+1,c+1),u),v),w)*2-1};
const S0=[0,1.4,.162],EL=[0,1.215,.345],WR=[.03,1.035,.51],HA=[.035,.985,.553];
const n3=v=>{const l=Math.hypot(...v);return v.map(x=>x/l)},sub=(a,b)=>a.map((x,i)=>x-b[i]),add=(a,b,k=1)=>a.map((x,i)=>x+b[i]*k),dot=(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2];
const dh=n3(sub(HA,WR)),pn=n3([1,.1,.0]),sd=n3([dh[1]*pn[2]-dh[2]*pn[1],dh[2]*pn[0]-dh[0]*pn[2],dh[0]*pn[1]-dh[1]*pn[0]]);// direção da mão, frente da palma, lado
const dA=n3(sub(EL,S0)),lA=Math.hypot(...sub(EL,S0)),dB=n3(sub(WR,EL));
function mao(q){// mão meio fechada, com quatro dedos e polegar
 const c=add(WR,dh,.052),l=sub(q,c),a=dot(l,dh),b=dot(l,sd),e=dot(l,pn);let d=Math.hypot(Math.max(0,Math.abs(a)-.030),Math.max(0,Math.abs(b)-.028),Math.max(0,Math.abs(e)-.008))-.014;
 for(let i=0;i<4;i++){const o=(i-1.5)*.0185,L=[.044,.050,.048,.038][i],k0=add(add(c,dh,.036),sd,o),k1=add(add(k0,dh,L*.75),pn,.008),k2=add(add(k1,dh,L*.42),pn,.028);d=sm(d,Math.min(cone(q,k0,k1,.0115,.0108),cone(q,k1,k2,.0108,.0095)),.007)}
 const t0=add(add(c,dh,-.018),sd,-.030),t1=add(add(add(t0,dh,.036),sd,-.024),pn,.010),t2=add(add(t1,dh,.032),pn,.012);d=sm(d,Math.min(cone(q,t0,t1,.0145,.0125),cone(q,t1,t2,.0125,.0105)),.012);return d}
export function corpo(p){const z=Math.abs(p[2]),q=[p[0],p[1],z],y=p[1];
 // tronco
 let t=ell(q,[-.004,.93,0],[.122,.135,.172]);t=sm(t,ell(q,[0,1.075,0],[.108,.15,.142]),.09);t=sm(t,ell(q,[.006,1.27,.045],[.128,.165,.135]),.09);t=sm(t,cone(q,[-.012,1.385,0],[-.008,1.392,.15],.076,.064),.07);t=sm(t,cone(q,[-.012,1.40,.10],[-.004,1.475,.035],.050,.058),.05);
 // braços
 let a=Math.min(cone(q,S0,EL,.068,.0545),cone(q,EL,WR,.0545,.0435));let d=sm(t,a,.055);
 // pernas
 let l=Math.min(cone(q,[-.002,.885,.092],[.012,.49,.103],.094,.066),cone(q,[.012,.49,.103],[-.004,.17,.108],.066,.056));l=sm(l,ell(q,[-.03,.36,.107],[.062,.12,.058]),.05);d=sm(d,l,.045);
 // dobras do tecido: cotovelo, joelho, tornozelo, cintura e virilha
 const sg=p[2]<0?31:0,u=dot(sub(q,S0),dA),v=dot(sub(q,EL),dB),nz=no(p[0]*16+sg,y*16,z*16+sg);let f=0;const arm=ss(.10,.075,cone(q,S0,WR,0,0)+(y>1.3&&z<.2?.03:0));
 if(arm>0){const e1=Math.exp(-((u-lA)*(u-lA))/.0032);f+=arm*e1*.0062*Math.sin(u*150+nz*2.6);f+=arm*Math.exp(-((v-.19)**2)/.0025)*.005*Math.sin(v*190+nz*2.2);f+=arm*Math.exp(-((u-.05)**2)/.004)*.0045*Math.sin(u*120+p[0]*40+nz*3)}
 const lg=y<.86&&z<.25?1:0;if(lg){f+=Math.exp(-((y-.49)**2)/.0045)*.0068*Math.sin(y*128+p[0]*26+nz*2.6);f+=Math.exp(-((y-.225)**2)/.0032)*.0085*Math.sin(y*150+nz*2.4);f+=Math.exp(-((y-.80)**2)/.004)*.006*Math.sin((y*1.0-z*1.1)*110+nz*2.4)}
 if(arm<.3&&y>.9)f+=Math.exp(-((y-1.055)**2)/.0016)*.0075*(1+.6*Math.sin(p[2]*70+nz*3))+Math.exp(-((y-.955)**2)/.0014)*.005*Math.sin(p[2]*60+y*70+nz*3);
 f+=.0028*no(p[0]*9+sg,y*7,z*9)+.0016*nz;d-=f;
 // cinto marca a cintura
 d+=.010*Math.exp(-((y-1.006)**2)/.00030)*(arm<.3?1:0);
 let m=0;
 // pescoço (balaclava)
 {const k=cone(q,[-.006,1.44,0],[.002,1.60,0],.060,.060);if(k<d-.001)m=2;d=sm(d,k,.018)}
 // luva: punho largo e mão
 {const g=Math.min(cone(q,add(WR,dh,-.075),add(WR,dh,-.004),.0535,.0465),cone(q,add(WR,dh,-.004),add(WR,dh,.03),.0365,.032)),k=sm(g,mao(q),.02);if(k<d)m=1;d=Math.min(d,k)}
 // bota
 {let b=cone(q,[-.008,.075,.108],[-.006,.205,.108],.054,.0515);b=sm(b,cone(q,[-.035,.048,.108],[.105,.040,.116],.050,.043),.05);b=sm(b,ell(q,[.125,.034,.118],[.052,.036,.044]),.03);b=Math.max(b,.006-y);const sola=Math.max(cone([q[0],0,z],[-.045,0,.108],[.135,0,.118],.050,.046),y-.022,.004-y);b=Math.min(b,sola-.002);if(b<d)m=1;d=Math.min(d,b)}
 return[d,m]}
if(process.argv[2]=='faz'){const h=.0062,lo=[-.17,-.004,-.70],hi=[.22,1.535,.70],N=lo.map((l,i)=>Math.ceil((hi[i]-l)/h)+1),[A,B,C]=N,D=new Float32Array(A*B*C),id=(i,j,k)=>i+A*(j+B*k);
 for(let k=0;k<C;k++)for(let j=0;j<B;j++)for(let i=0;i<A;i++)D[id(i,j,k)]=corpo([lo[0]+i*h,lo[1]+j*h,lo[2]+k*h])[0];
 const I=new Int32Array(A*B*C).fill(-1),P=[],ix=[];for(let k=0;k<C-1;k++)for(let j=0;j<B-1;j++)for(let i=0;i<A-1;i++){let n=0,x=0,y=0,z=0,o=id(i,j,k);const c=[0,1,A,A+1,A*B,A*B+1,A*B+A,A*B+A+1].map(e=>D[o+e]);if(c.every(v=>v<0)||c.every(v=>v>=0))continue;for(const[a,b]of[[0,1],[2,3],[4,5],[6,7],[0,2],[1,3],[4,6],[5,7],[0,4],[1,5],[2,6],[3,7]])if((c[a]<0)!=(c[b]<0)){const t=c[a]/(c[a]-c[b]),f=(e,s)=>(e>>s)&1;n++;x+=lp(f(a,0),f(b,0),t);y+=lp(f(a,1),f(b,1),t);z+=lp(f(a,2),f(b,2),t)}I[o]=P.length/3;P.push(lo[0]+(i+x/n)*h,lo[1]+(j+y/n)*h,lo[2]+(k+z/n)*h)}
 for(let k=1;k<C-1;k++)for(let j=1;j<B-1;j++)for(let i=1;i<A-1;i++){const o=id(i,j,k),d=D[o]<0,Q=(e,a,b,c,g)=>{if(d==(D[e]<0))return;d?ix.push(a,b,c,a,c,g):ix.push(a,c,b,a,g,c)};Q(o+1,I[o-A-A*B],I[o-A*B],I[o],I[o-A]);Q(o+A,I[o-1-A*B],I[o-1],I[o],I[o-A*B]);Q(o+A*B,I[o-1-A],I[o-A],I[o],I[o-1])}
 await S.ready;const F=new Float32Array(P);console.log('bruto',F.length/3,ix.length/3);let[si]=S.simplify(new Uint32Array(ix),F,3,24000*3,.004);const mp=new Map(),V=[],M=[],J=[];for(const i of si){if(!mp.has(i)){mp.set(i,V.length/3);const p=[F[i*3],F[i*3+1],F[i*3+2]];V.push(...p);M.push(corpo(p)[1])}J.push(mp.get(i))}
 // confere o lado das faces
 let sv=0;for(let i=0;i<J.length;i+=3){const[a,b,c]=[0,1,2].map(k=>V.slice(J[i+k]*3,J[i+k]*3+3));sv+=a[0]*(b[1]*c[2]-b[2]*c[1])-a[1]*(b[0]*c[2]-b[2]*c[0])+a[2]*(b[0]*c[1]-b[1]*c[0])}if(sv<0)for(let i=0;i<J.length;i+=3){const t=J[i+1];J[i+1]=J[i+2];J[i+2]=t}console.log('simples',V.length/3,J.length/3,sv/6);
 // troca só a chave piloto dentro de pessoas.bin
 const fp='/home/claude/g/assets/pessoas.bin',b=fs.readFileSync(fp),n=b.readUInt32LE(0),H=JSON.parse(b.slice(4,4+n)),o0=4+n;const v=V.length/3,l=[0,1,2].map(k=>{let m=1e9;for(let i=k;i<V.length;i+=3)m=Math.min(m,V[i]);return m}),s=[0,1,2].map(k=>{let m=-1e9;for(let i=k;i<V.length;i+=3)m=Math.max(m,V[i]);return(m-l[k])/65535});
 const parts=[];let off=0;const put=b=>{const p=(4-off%4)%4;if(p){parts.push(Buffer.alloc(p));off+=p}const o=off;parts.push(b);off+=b.length;return o};for(const k in H){if(k=='piloto')continue;const a=H[k];const cp=(o,len)=>put(b.slice(o0+o,o0+o+len));a.p=cp(a.p,a.v*6);a.i=cp(a.i,a.n*(a.w?4:2));a.m=cp(a.m,a.v)}
 const q=new Uint16Array(V.length);for(let i=0;i<V.length;i++)q[i]=Math.round((V[i]-l[i%3])/s[i%3]);const ib=new Uint16Array(J);H.piloto={v,n:J.length,w:0,lo:l,s,p:put(Buffer.from(q.buffer)),i:put(Buffer.from(ib.buffer)),m:put(Buffer.from(Uint8Array.from(M)))};let j=Buffer.from(JSON.stringify(H));while((j.length+4)%4)j=Buffer.concat([j,Buffer.from(' ')]);const hd=Buffer.alloc(4);hd.writeUInt32LE(j.length);fs.writeFileSync(fp,Buffer.concat([hd,j,...parts]));console.log('pessoas.bin',fs.statSync(fp).size)}
