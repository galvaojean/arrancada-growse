// Roda aro 19 do Crimson: nove braços em Y, desenho próprio. Eixo z para fora.
import{lp,cl,PI,cos,sin,M,junta,poe,torno,caixa,tubo,extr,add,sub,cross,norm}from'./geo.mjs';import{marca,CLARO,ROXO}from'./marca.mjs';
export function roda(ri=.2413,fora=.075){const Z=fora,aro=[],mis=[];
 aro.push(torno([[ri+.012,Z+.006],[ri+.010,Z+.011],[ri+.004,Z+.0115],[ri-.001,Z+.008],[ri-.004,Z-.004],[ri-.012,Z-.022],[ri-.016,Z-.05],[ri-.018,Z-.10],[ri-.010,-.09],[ri+.006,-.098]],72));
 // braço: seção em trapézio com quinas quebradas, varrida ao longo de uma linha
 const braco=(P,W,H)=>{const n=P.length,m=M(),sec=[[-1,-1],[-1,.55],[-.72,1],[.72,1],[1,.55],[1,-1]],ns=sec.length;for(let i=0;i<n;i++){const a=P[Math.max(0,i-1)],b=P[Math.min(n-1,i+1)],t=norm(sub(b,a)),s=norm(cross([0,0,1],t)),u=norm(cross(t,s));for(let k=0;k<ns-1;k++){const q=[sec[k],sec[k+1]].map(([x,y])=>add(add(P[i],s,-x*W[i]),u,(y-1)*H[i]/2)),nn=[sec[k+1][1]-sec[k][1],-(sec[k+1][0]-sec[k][0])],N=norm(add([s[0]*nn[0]*1,s[1]*nn[0],s[2]*nn[0]].map(v=>v/H[i]*2),u,-nn[1]/W[i]));m.p.push(...q);m.n.push(N,N)}}const w=(ns-1)*2;for(let i=0;i<n-1;i++)for(let k=0;k<ns-1;k++){const a=i*w+k*2,b=a+1,c=a+w,d=c+1,g=cross(sub(m.p[b],m.p[a]),sub(m.p[c],m.p[a])),o=g[0]*m.n[a][0]+g[1]*m.n[a][1]+g[2]*m.n[a][2]>0;o?m.i.push(a,b,c,b,d,c):m.i.push(a,c,b,b,c,d)}return m};
 const zf=r=>Z-.020+.026*Math.pow(cl((r-.05)/(ri-.05),0,1),2.2);const N=9;for(let k=0;k<N;k++){const a0=k/N*2*PI,pt=(r,da)=>[cos(a0+da)*r,sin(a0+da)*r,zf(r)];
  aro.push(braco([.040,.075,.105,.125].map(r=>pt(r,0)),[.0145,.0118,.0110,.0112],[.030,.030,.027,.026]));
  for(const s of[1,-1])aro.push(braco([[.112,0],[.140,.050],[.175,.105],[.210,.142],[ri-.004,.160]].map(([r,d])=>pt(r,d*s)),[.0090,.0078,.0074,.0076,.0098],[.026,.024,.022,.021,.024]));
  const b=(k+.5)/N*2*PI;mis.push([poe(caixa([.0012,.0012,.0012],.0002,1),[0,0,0]),{}])}
 aro.push(torno([[.060,Z-.060],[.060,Z-.026],[.056,Z-.0205],[.040,Z-.0195],[.036,Z-.024],[.0335,Z-.024],[.0335,Z-.018]],48));
 mis.push([torno([[.0325,Z-.024],[.0325,Z-.0145],[.031,Z-.013],[.0001,Z-.0125]],40),{c:'#0a0a0c',r:.18}]);
 {const[a,c]=marca(.040,(s,h,z)=>[s,h,Z-.0127+z],.0016);mis.push([a,CLARO],[c,ROXO])}
 for(let k=0;k<5;k++){const a=k/5*2*PI+PI/9;mis.push([poe(torno([[.0088,-.02],[.0088,.001],[.0074,.0028],[.0045,.0028],[.0045,-.004],[.0001,-.004]],6,{lim:2}),[cos(a)*.0485,sin(a)*.0485,Z-.0205]),{c:'#3a3b40',r:.3,m:.9}])}
 mis.push([poe(tubo([[ri-.012,0,Z-.006],[ri-.030,0,Z+.004]],.0034,8,{tampa:1}),[0,0,0],[0,0,PI/N]),{c:'#111',r:.6}]);
 // disco ventilado com furos escuros
 const di=[];di.push([torno([[.175,-.004],[.175,.004],[.095,.004]],72,{lim:.9}),{c:'#8f9196',r:.28,m:1}],[torno([[.175,-.018],[.175,-.010],[.171,-.010],[.171,-.004]],72,{lim:.9}),{c:'#5d5f64',r:.4,m:1}],[torno([[.0951,.0045],[.093,.008],[.060,.014],[.0001,.014]],48),{c:'#17171a',r:.5,m:.4}]);
 for(let k=0;k<30;k++)for(let j=0;j<3;j++){const a=(k+j*.33)/30*2*PI,r=.112+j*.022;di.push([poe(torno([[.0032,.00445],[.0001,.00445]],8),[cos(a)*r,sin(a)*r,0]),{c:'#0b0b0c',r:.9}])}
 // pinça
 const pi=[];const arc=(r0,r1,a0,a1,z0,z1,n=12)=>{const m=M(),P=(a,r,z)=>[cos(a)*r,sin(a)*r,z],q=(A,B)=>{for(let i=0;i<n;i++){const a=A(i/n),b=A((i+1)/n),c=B(i/n),d=B((i+1)/n),N=norm(cross(sub(b,a),sub(c,a))),k=m.p.length;m.p.push(a,b,c,d);m.n.push(N,N,N,N);m.i.push(k,k+1,k+2,k+1,k+3,k+2)}},L=(r,z)=>t=>P(lp(a0,a1,t),r,z),ch=.006;q(L(r1-ch,z1),L(r0+ch,z1));q(L(r0+ch,z1),L(r0,z1-ch));q(L(r0,z1-ch),L(r0,z0));q(L(r1,z1-ch),L(r1-ch,z1));q(L(r1,z0),L(r1,z1-ch));for(const[a,s]of[[a0,1],[a1,-1]]){const k=m.p.length,N=[-sin(a)*-s,cos(a)*-s,0];m.p.push(P(a,r0,z0),P(a,r1,z0),P(a,r0,z1),P(a,r1,z1));m.n.push(N,N,N,N);s>0?m.i.push(k,k+1,k+2,k+1,k+3,k+2):m.i.push(k,k+2,k+1,k+1,k+2,k+3)}return m};
 pi.push([arc(.100,.196,-.42,.42,-.04,.034),0]);pi.push([arc(.128,.168,-.30,.30,.030,.0375),0]);
 return{aro:junta(...aro),mis,disco:di,pinca:junta(...pi.map(x=>x[0]))}}
