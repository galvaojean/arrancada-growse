// Peças do Crimson: ópticas, grades, aerodinâmica, espelhos, cabine, cofre e porta-malas. Lado direito (z>0) e espelho.
import{D,curve,poly,rpoly,ss,smax,smin}from'./forma.mjs';import{field}from'./corpo.mjs';import{cabine as cabineG}from'./cabine.mjs';import{marca,CLARO,ROXO}from'./marca.mjs';
import{PORTA,CAPO,TAMPA,FAROL,LANT,BOCA,AR,VID}from'./lataria.mjs';
import{lp,cl,PI,cos,sin,add,sub,cross,norm,len,dot,M,junta,poe,esp,par,grade,caixa,bolha,torno,tubo,extr,isca,menos,rot,limpa,racha}from'./geo.mjs';
const S=field({...D,pocket:null}),F=S.F,Rf=curve(D.roof);
const gr=(p,e=.002)=>norm([F(p[0]+e,p[1],Math.abs(p[2]))-F(p[0]-e,p[1],Math.abs(p[2])),F(p[0],p[1]+e,Math.abs(p[2]))-F(p[0],p[1]-e,Math.abs(p[2])),F(p[0],p[1],Math.abs(p[2]+e))-F(p[0],p[1],Math.abs(p[2]-e))]);
const ray=(p,d)=>{let t=0;for(let i=0;i<400;i++){const q=add(p,d,t),f=F(q[0],q[1],Math.abs(q[2]));if(f<.0003)return q;t+=Math.max(.0008,Math.min(f*.55,.05));if(t>4)return null}return null};
export const fre=(z,y)=>ray([2.6,y,z],[-1,0,0]),tras=(z,y)=>ray([-2.6,y,z],[1,0,0]),lad=(x,y)=>ray([x,y,1.3],[0,0,-1]),cima=(x,z)=>ray([x,1.8,z],[0,-1,0]);
const lado=(p,z)=>[p[0],p[1],z];
// amostra polígono arredondado em n pontos
const amostra=(Q,n)=>{const L=[0];for(let i=0;i<Q.length;i++){const a=Q[i],b=Q[(i+1)%Q.length];L.push(L[i]+Math.hypot(a[0]-b[0],a[1]-b[1]))}const T=L[Q.length],o=[];for(let k=0;k<n;k++){const s=T*k/n;let i=0;while(L[i+1]<s)i++;const a=Q[i],b=Q[(i+1)%Q.length],t=(s-L[i])/(L[i+1]-L[i]);o.push([lp(a[0],b[0],t),lp(a[1],b[1],t)])}return o};
const encolhe=(Q,r)=>{let A=0;const n=Q.length;Q.forEach((a,i)=>{const b=Q[(i+1)%n];A+=a[0]*b[1]-b[0]*a[1]});const s=A>0?1:-1;return Q.map((p,i)=>{const a=Q[(i+n-1)%n],b=Q[(i+1)%n];let u=[p[0]-a[0],p[1]-a[1]],v=[b[0]-p[0],b[1]-p[1]];const lu=Math.hypot(...u)||1,lv=Math.hypot(...v)||1;u=u.map(x=>x/lu);v=v.map(x=>x/lv);let q=[-u[1]-v[1],u[0]+v[0]];const l=Math.hypot(...q)||1;q=q.map(x=>x/l);const c=Math.max(.45,-u[1]*q[0]+u[0]*q[1]);return[p[0]+q[0]*r/c*s,p[1]+q[1]*r/c*s]})};
// faixa entre duas linhas de pontos
const faixa=(A,B,fech,vira)=>{const m=M(),n=A.length;for(let i=0;i<(fech?n:n-1);i++){const j=(i+1)%n,a=A[i],b=A[j],c=B[i],d=B[j];let N=norm(cross(sub(b,a),sub(c,a)));if(vira)N=N.map(x=>-x);const k=m.p.length;m.p.push(a,b,c,d);m.n.push(N,N,N,N);vira?m.i.push(k,k+2,k+1,k+1,k+2,k+3):m.i.push(k,k+1,k+2,k+1,k+3,k+2)}return m};
const PRE={c:'#0c0c0e',r:.55},PIA={c:'#050506',r:.12},MET={c:'#c9ccd1',r:.22,m:1},ESC={c:'#4a4c52',r:.3,m:1},COU={c:'#141417',r:.62},ALC={c:'#0d0d10',r:.95},COS={c:'#b01020',r:.7},CAR={c:'#17171a',r:.9};
// letras em traço, altura 1
const LET={G:[[[.62,.98],[.12,.98],[0,.86],[0,.14],[.12,.02],[.62,.02],[.62,.48],[.34,.48]]],R:[[[0,0],[0,.98],[.5,.98],[.62,.86],[.62,.58],[.5,.46],[.02,.46]],[[.32,.46],[.62,0]]],O:[[[.12,.98],[0,.86],[0,.14],[.12,.02],[.5,.02],[.62,.14],[.62,.86],[.5,.98],[.12,.98]]],W:[[[0,1],[.18,.02],[.42,.72],[.66,.02],[.84,1]]],S:[[[.62,.98],[.12,.98],[0,.86],[0,.62],[.12,.52],[.5,.48],[.62,.38],[.62,.14],[.5,.02],[0,.02]]],E:[[[.6,.98],[0,.98],[0,.02],[.6,.02]],[[0,.5],[.5,.5]]],C:[[[.62,.98],[.12,.98],[0,.86],[0,.14],[.12,.02],[.62,.02]]],I:[[[0,0],[0,1]]],M:[[[0,0],[0,1],[.38,.4],[.76,1],[.76,0]]],N:[[[0,0],[0,1],[.62,0],[.62,1]]]};
// texto em relevo: f(s,h) leva a posição na linha para o espaço
export const texto=(t,alt,f,esp_=.13,prof=.002,pas=.3)=>{let x=0;const W=[];for(const c of t){W.push([c,x]);const w=Math.max(...LET[c].flat().map(p=>p[0]));x+=w+pas}const T=x-pas,ms=[];for(const[c,x0]of W)for(const L of LET[c]){const n=L.length,of=L.map((p,i)=>{const a=L[Math.max(0,i-1)],b=L[Math.min(n-1,i+1)],u=norm([p[0]-a[0],p[1]-a[1],0]),v=norm([b[0]-p[0],b[1]-p[1],0]),d=i==0?v:i==n-1?u:norm(add(u,v)),k=i==0||i==n-1?1:Math.max(.6,dot(d,u));return[-d[1]/k,d[0]/k]}),P=(i,s,z)=>f((L[i][0]+x0+of[i][0]*s*esp_/2-T/2)*alt,(L[i][1]+of[i][1]*s*esp_/2-.5)*alt,z);const A=[],B=[],C=[],E=[];for(let i=0;i<n;i++){A.push(P(i,1,prof));B.push(P(i,-1,prof));C.push(P(i,1,0));E.push(P(i,-1,0))}ms.push(faixa(A,B),faixa(C,A),faixa(B,E))}return junta(...ms)};
export function pecas(car){let dentro=0;const b=(pn,mt,...a)=>car.bota(pn,mt=='misto'&&dentro?dentro:mt,...a);
 // ambos os lados: painel direito e esquerdo
 const LE={pd:'pe',pt:'pf'},dois=(pn,mt,m,o)=>{b(pn,mt,m,o);b(LE[pn]||pn,mt,esp(m),o)};
 // ---------- farol
 const cx=(Q)=>[(Math.min(...Q.map(p=>p[0]))+Math.max(...Q.map(p=>p[0])))/2,(Math.min(...Q.map(p=>p[1]))+Math.max(...Q.map(p=>p[1])))/2];
 const balde=(Q,f,dir,prof,n=56,k=.86)=>{const c=cx(Q),A=amostra(Q,n),o=A.map(q=>f(q[0],q[1])),i=A.map(q=>{const w=[lp(c[0],q[0],k),lp(c[1],q[1],k)],p=f(w[0],w[1]);return p&&add(p,dir,prof)});const ok=o.every(x=>x)&&i.every(x=>x);if(!ok)return M();const m=junta(faixa(o,i,1,dir[0]>0)),t=M(),cc=add(f(c[0],c[1]),dir,prof);t.p.push(cc);t.n.push(dir.map(v=>-v));for(const p of i){t.p.push(p);t.n.push(dir.map(v=>-v))}for(let j=0;j<n;j++)dir[0]<0?t.i.push(0,1+j,1+(j+1)%n):t.i.push(0,1+(j+1)%n,1+j);return junta(m,t)};
 dois('fixo','misto',balde(encolhe(FAROL,.001),fre,[-1,0,0],.055),{c:'#121316',r:.25});
 for(const[z,y,r]of[[.545,.688,.0215],[.635,.695,.0225],[.725,.706,.0225]]){const p=fre(z,y),q=add(p,[-1,0,.0],.034),e=[0,PI/2+.16,0],ob=m=>poe(m,q,e);dois('fixo','misto',ob(torno([[r+.007,-.004],[r+.007,.010],[r+.003,.013],[r,.009],[r-.001,-.002]],28)),MET);dois('fixo','misto',ob(torno([[r,-.002],[r*.8,.006],[r*.45,.011],[.0001,.0125]],24,{lim:-2})),{c:'#aebed2',r:.03,m:.35});dois('fixo','luzB',ob(torno([[r*.42,.0118],[.0001,.0132]],14,{lim:-2})),{c:'#ffffff'});
  dois('fixo','misto',poe(caixa([.004,.0014,.030],.001,1),add(p,[-.02,-.031,0])),MET)}
 // assinatura: três traços diagonais e um fio embaixo
 const fio=(Q,f,rec,r,mt,pn,o,N=8)=>{const P=[];for(let i=0;i<Q.length-1;i++)for(let k=0;k<(i==Q.length-2?5:4);k++){const p=f(lp(Q[i][0],Q[i+1][0],k/4),lp(Q[i][1],Q[i+1][1],k/4));if(p)P.push(add(p,rec))}dois(pn,mt,tubo(P,r,N,{tampa:1}),o)};
 for(const z of[.775,.803,.831])fio([[z-.012,.690],[z+.010,.752]],fre,[-.010,0,0],[.0042,.0042],'luzB','fixo',{c:'#ffffff'});
 fio([[.425,.679],[.60,.668],[.765,.676]],fre,[-.012,0,0],.0036,'luzB','fixo',{c:'#ffffff'});
 fio([[.48,.7125],[.70,.7435],[.84,.7555]],fre,[-.012,0,0],.0026,'luzA','fixo',{c:'#ffffff'});
 // barra luminosa em segmentos no centro
 for(let i=0;i<13;i++){const z=.012+i*.0285+.006,p=fre(z,.688);if(z>.375)break;dois('fixo','luzB',poe(caixa([.0022,.0042,.0098],.0015,1),add(p,[.0006,0,0]),[0,-(p[0]-fre(z+.01,.688)[0])/.01*.9,0]),{c:'#dfe8f5'})}
 // ---------- lanterna
 {const Q=LANT,dentro=(z,y)=>{const p=tras(z,y);return p};const A=[[.335,.834],[.60,.810],[.79,.806],[.80,.905],[.70,.915],[.42,.895],[.335,.884]];
  for(const[q,pn]of[[[[.335,.834],[.604,.811],[.612,.905],[.42,.895],[.335,.884]],'tampa'],[[[.622,.810],[.79,.806],[.80,.905],[.72,.915],[.632,.908]],'fixo']])dois(pn,'misto',balde(q,tras,[1,0,0],.045,40,.9),{c:'#1a0405',r:.3});
  for(const[z,pn]of[[.40,'tampa'],[.455,'tampa'],[.51,'tampa'],[.565,'tampa'],[.665,'fixo'],[.715,'fixo'],[.765,'fixo']])fio([[z-.014,.838],[z+.016,.888]],tras,[.014,0,0],[.0085,.004],'luzT',pn,{c:'#ffffff'},8);
  fio([[.35,.8335],[.60,.817]],tras,[.012,0,0],.0032,'luzT','tampa',{c:'#ffffff'});fio([[.63,.8155],[.785,.8135]],tras,[.012,0,0],.0032,'luzT','fixo',{c:'#ffffff'});
  fio([[.64,.8985],[.785,.8955]],tras,[.012,0,0],.0036,'luzA','fixo',{c:'#ffffff'})}
 {const[a,c]=marca(.060,(s,h,z)=>{const p=fre(-s,.765+h),n=gr(p);return add(p,n,.0012+z)},.0026);b('fixo','misto',a,CLARO);b('fixo','misto',c,ROXO)}
 {const p0=tras(0,.86);b('tampa','misto',texto('GROWSE',.036,(s,h,z)=>{const p=tras(s,.861+h);return add(p,[-1,0,0],.0015+z)},.17,.003,.34),MET)}
 // refletores e sensores
 dois('fixo','misto',poe(caixa([.004,.011,.055],.003,1),add(tras(.70,.44),[-.001,0,0]),[0,.42,0]),{c:'#7a0a0c',r:.2});
 for(const[z,y,f,s]of[[.30,.545,fre,1],[.62,.56,fre,1],[.36,.62,tras,-1],[.66,.60,tras,-1]]){const p=f(z,y),n=gr(p);dois('fixo','misto',poe(torno([[.0095,0],[.0095,.0008],[.0085,.0012],[.0001,.0012]],14),p,[0,s>0?PI/2-Math.asin(n[2])*s:-PI/2+Math.asin(n[2]),0]),{c:'#3a0610',r:.3})}
 // ---------- grade colmeia
 {const bar=[],hx=.0205,dentro=rpoly(BOCA,.03),vis=new Set(),bz=(z,y)=>add(fre(z,cl(y,.2,.6)),[-.040,0,0]);const mk=(a,c)=>{const k=[a,c].map(p=>p.map(v=>Math.round(v*1e4)).join()).sort().join('|');if(vis.has(k))return;vis.add(k);const A=bz(...a),B=bz(...c),d=norm(sub(B,A)),s=norm(cross(d,[1,0,0])),w=.0021,q=[A,B].map(P=>[add(add(P,s,w),[-.022,0,0]),add(add(P,s,w),[0,0,0]),add(add(P,s,-w),[0,0,0]),add(add(P,s,-w),[-.022,0,0])]);for(let i=0;i<3;i++)bar.push(faixa([q[0][i],q[1][i]],[q[0][i+1],q[1][i+1]],0,0))};
  const dy=hx*1.5,dz=hx*Math.sqrt(3);for(let r=-1;r<9;r++)for(let c=-18;c<=18;c++){const z=(c+(r&1?.5:0))*dz,y=.222+r*dy,V=[...Array(6)].map((_,k)=>[z+hx*cos(PI/6+k*PI/3),y+hx*sin(PI/6+k*PI/3)]);if(dentro(z,y)>.012)continue;for(let k=0;k<6;k++){const a=V[k],c2=V[(k+1)%6];if(dentro(...a)<.004&&dentro(...c2)<.004)mk(a,c2)}}
  // faces viradas para fora
  const m=junta(...bar);b('fixo','misto',m,{c:'#0a0a0c',r:.28});b('fixo','misto',poe(caixa([.012,.004,.56],.002,1),[2.045,.330,0]),{c:'#0a0a0c',r:.2})}
 for(const y of[.30,.365,.43]){const p=fre(.70,y);dois('fixo','misto',poe(caixa([.020,.0036,.050],.003,1),add(p,[-.046,0,-.004]),[0,-.55,.35]),PIA)}
 // ---------- aerodinâmica
 {const N=26,zz=i=>lp(-.835,.835,i/N),pf=(z,d,y)=>{const p=fre(z,.19)||[1.7,.19,z];return[p[0]+d,y,z*(1+.012*Math.abs(d)/.03)]},r=[[-.09,.142],[.012,.142],[.032,.1445],[.036,.148],[.032,.1525],[.010,.156],[-.05,.168]],L=r.map(([d,y])=>[...Array(N+1)].map((_,i)=>pf(zz(i),d*(1-.35*Math.pow(Math.abs(zz(i))/.835,6)),y)));for(let k=0;k<L.length-1;k++)b('fixo','misto',faixa(L[k],L[k+1]),PIA);
  for(const z of[.40]){const p=fre(z,.17);dois('fixo','misto',poe(caixa([.03,.022,.0025],.002,1),add(p,[.0,-.005,0])),PIA)}}
 {const N=16,q=(x,d,y)=>{const p=lad(x,.21)||[x,.21,.84];return[x,y,p[2]+d]},xs=i=>lp(.885,-.93,i/N),L=[[-.05,.150],[.012,.147],[.022,.152],[.020,.158],[-.01,.170]].map(([d,y])=>[...Array(N+1)].map((_,i)=>q(xs(i),d*(1-.7*Math.pow(1-i/N,4)),y+.035*Math.pow(i/N,7)*(d>0?1:.3))));for(let k=0;k<L.length-1;k++)dois('fixo','misto',faixa(L[k],L[k+1]),PIA)}
 for(const z of[.13,.32])dois('fixo','misto',poe(extr([[-.15,-.045],[.20,-.012],[.20,.05],[-.10,.075],[-.145,.02]],-.003,.003,.0015),[-1.99,.222,z]),PIA);
 for(const z of[.445,.555]){dois('fixo','misto',poe(torno([[.036,-.10],[.036,.0],[.0375,.018],[.041,.024],[.0445,.022],[.046,.014],[.046,-.10]],36),[-2.085,.255,z],[0,-PI/2,0]),{c:'#8d9096',r:.18,m:1});dois('fixo','misto',poe(torno([[.036,-.09],[.0001,-.09]],20),[-2.085,.255,z],[0,-PI/2,0]),{c:'#050505',r:.95})}
 // aerofólio do teto, com vão no meio
 {const N=22,prof=(t,z)=>{const u=z/.52,x0=-1.655,x1=-1.90+.05*u*u,yt=cima(-1.64,Math.min(.45,Math.abs(z)))[1]-.028*Math.pow(Math.abs(u),5),x=lp(x0,x1,t);return[x,yt+.004-.052*t*t+.012*t]},C=[[0,.002],[.12,.007],[.35,.010],[.7,.010],[.93,.008],[1,.003],[1,-.004],[.9,-.007],[.6,-.012],[.25,-.018],[0,-.02]],L=C.map(([t,d])=>[...Array(N+1)].map((_,i)=>{const z=lp(-.52,.52,i/N),p=prof(t,z),v=Math.exp(-Math.pow(z/.10,8))*.05*ss(.45,.95,t);return[p[0]+v,p[1]+d,z]}));for(let k=0;k<L.length-1;k++)b('tampa','piano',faixa(L[k],L[k+1],0,1));
  const cap=s=>{const P=L.map(l=>l[s?N:0]),m=M(),c=P.reduce((a,p)=>add(a,p,1/P.length),[0,0,0]);m.p.push(c,...P);for(let i=0;i<=P.length;i++)m.n.push([0,0,s?1:-1]);for(let i=0;i<P.length-1;i++)s?m.i.push(0,1+i,2+i):m.i.push(0,2+i,1+i);return m};b('tampa','piano',junta(cap(0),cap(1)));
  const q=prof(.96,0);b('tampa','luzT',poe(caixa([.003,.0042,.15],.002,1),[q[0]+.046,q[1]-.012,0]),{c:'#ffffff'})}
 b('fixo','piano',poe(menos(isca((x,y,z)=>{const t=cl((x+.10)/.2,0,1);return smax(Math.abs(z)-.020*Math.pow(1-Math.abs(t*2-1)**2,.5)*(1-y/.075)-.004,smax(y-.062*Math.pow(cl(1-t,0,1),.55),-y-.01,.004),.006)},[-.12,-.02,-.04],[.12,.08,.04],.006),260),cima(-1.40,0),[0,0,0],[1,.72,1]),{});
 // ---------- espelhos
 {const o=[.800,.975,.915],cas=menos(isca((x,y,z)=>{const q=[x/.072,(y+(z)*.10)/.066,z/.112],e=Math.pow(Math.pow(Math.abs(q[0]),2.6)+Math.pow(Math.abs(q[1]),2.8)+Math.pow(Math.abs(q[2]),3),1/2.8)-1;return smax(e*.062,-x-.036,.008)},[-.09,-.09,-.14],[.10,.09,.14],.009),620);dois('pd','piano',poe(cas,o,[0,-.12,0]));dois('pd','misto',poe(caixa([.0025,.050,.092],.012,2),add(o,[-.0385,-.002,-.006]),[0,-.12,0]),{c:'#e8edf2',r:.02,m:1});dois('pd','luzA',poe(caixa([.004,.0035,.06],.002,1),add(o,[.062,-.012,.035]),[0,.42,0]),{c:'#ffffff'});
  dois('pd','misto',tubo([[.83,.935,.765],[.825,.940,.81],[.815,.950,.86]],[.028,.011],10),PIA)}
 for(const[x,y,pn]of[[-.085,.790,'pd'],[-.925,.812,'pt']]){const p=lad(x,y),n=gr(p),e=[-Math.asin(n[1])*-1,0,0];dois(pn,'misto',poe(bolha([.092,.021,.006],.35,20,8),add(p,n,-.0035),e),{c:'#08080a',r:.5});dois(pn,'tinta',poe(caixa([.082,.0105,.006],.0055,2),add(p,n,.004),e),{})}
 // limpadores
 for(const[z0,z1]of[[-.30,.33],[.34,.66]]){}
 {const wi=(za,zb)=>{const a=cima(1.115,za),P=[],Q=[];for(let i=0;i<=8;i++){const z=lp(za,zb,i/8),p=cima(1.03-.17*(z/.895)**2,z);P.push(add(p,gr(p),.010))}b('fixo','misto',tubo(P,[.004,.007],6,{tampa:1}),PRE);b('fixo','misto',tubo([add(a,[0,.004,0]),add(P[2],[.03,.012,0]),add(P[5],[0,.010,0])],[.006,.004],6,{tampa:1}),PRE)};wi(-.60,-.02);wi(.03,.62)}
 {const P=[];for(let i=0;i<=6;i++){const z=lp(-.02,.36,i/6),p=tras(z,1.105);P.push(add(p,gr(p),.010))}b('tampa','misto',tubo(P,[.005,.004],6,{tampa:1}),PRE);b('tampa','misto',poe(bolha([.02,.014,.026],.6,12,8),add(tras(0,1.085),[-.012,0,0])),PRE)}
 // ---------- forro e batentes
 const pol2=(Q,r)=>rpoly(Q,r),mol=(Q,n,f,pn,o,oo=o,ri=.022,di=.034)=>{const A=amostra(Q,n),B=amostra(encolhe(Q,ri),n),a=[],c=[];for(let i=0;i<n;i++){const p=f(A[i]);const w=Array.from(B).sort((x,y)=>Math.hypot(x[0]-A[i][0],x[1]-A[i][1])-Math.hypot(y[0]-A[i][0],y[1]-A[i][1]))[0],q=f(w);if(!p||!q){a.push(null);c.push(null);continue}a.push(add(p,gr(p),-.013));c.push(add(q,gr(q),-di))}const s1=[];let run=[[],[]];const fim=()=>{if(run[0].length>1)s1.push(faixa(run[0],run[1]));run=[[],[]]};for(let i=0;i<=n;i++){const k=i%n;if(!a[k]){fim();continue}run[0].push(a[k]);run[1].push(c[k])}fim();return junta(...s1)};
 const du=m=>{const e={p:m.p.slice(),n:m.n.map(v=>v.map(x=>-x)),i:m.i.map((_,i)=>m.i[i%3==1?i+1:i%3==2?i-1:i])};return junta(m,e)};
 const fl=q=>lad(q[0],q[1]);
 for(const pn of['pd','pt']){const m=du(mol(PORTA[pn],96,fl,pn));dois('fixo','tinta',m,{ao:.55});dois(pn,'tinta',m,{ao:.55})}
 {const m=du(mol(CAPO,80,q=>cima(q[0],q[1])));b('fixo','tinta',m,{ao:.5});b('capo','tinta',m,{ao:.5})}
 {const m=du(mol(TAMPA,80,q=>{const p=tras(q[0],q[1]);return p&&p[0]<-1.6?p:null}));b('fixo','tinta',m,{ao:.5});b('tampa','tinta',m,{ao:.5})}
 dentro='mistoI';
 // pele interna: superfície do corpo recuada 34 mm, sem os vidros, repartida entre carroceria e portas
 {const di=.034,h=.030,Fi=(x,y,z)=>F(x,y,Math.abs(z))+di;const cheio=isca(Fi,[-2.12,.20,-.02],[2.12,1.45,.92],h);const vid=Object.keys(VID).map(k=>rpoly(encolhe(VID[k],-.012),.02)),pd=rpoly(encolhe(PORTA.pd,.022),.03),pt=rpoly(encolhe(PORTA.pt,.022),.03),ta=rpoly(encolhe(TAMPA,.022),.03),cp=rpoly(encolhe(CAPO,.022),.04),wb=rpoly([[-.72,.945],[.72,.945],[.60,1.335],[-.60,1.335]],.03),tb=rpoly([[-.55,1.06],[.55,1.06],[.49,1.33],[-.49,1.33]],.03),G={};
  // só a metade direita; cada recorte é exato e só vale na face certa
  const face=(m,ok)=>{const a=[],b=[];for(let t=0;t<m.i.length;t+=3){const q=[m.i[t],m.i[t+1],m.i[t+2]],c=[0,1,2].map(k=>(m.p[q[0]][k]+m.p[q[1]][k]+m.p[q[2]][k])/3),n=norm(add(add(m.n[q[0]],m.n[q[1]]),m.n[q[2]]));(ok(c,n)?a:b).push(...q)}return[limpa({...m,i:a}),limpa({...m,i:b})]};
  let meio=racha(cheio,p=>-p[2])[0];for(const a of[D.xf,D.xr])meio=racha(meio,p=>Math.max(Math.hypot(p[0]-a,p[1]-D.R)-S.Ra-.012,.42-p[2]))[1];
  let[La,Re]=face(meio,(c,n)=>n[2]>.2&&c[2]>.4&&c[1]>.22);for(const f of vid)La=racha(La,p=>f(p[0],p[1]))[1];let x;[x,La]=racha(La,p=>pd(p[0],p[1]));G.pd=x;[x,La]=racha(La,p=>pt(p[0],p[1]));G.pt=x;
  let[Fr,R2]=face(Re,(c,n)=>n[0]>.2&&c[0]<1.3&&c[0]>.1&&c[1]>.90);Fr=racha(Fr,p=>wb(p[2],p[1]))[1];let[Tr,R3]=face(R2,(c,n)=>n[0]<-.12&&c[0]<-1.6);Tr=racha(Tr,p=>tb(p[2],p[1]))[1];[x,Tr]=racha(Tr,p=>Math.max(ta(p[2],p[1]),.62-p[1]));G.tampa=x;let[Ca,R4]=face(R3,(c,n)=>n[1]>.3&&c[0]>1.0&&c[1]>.6);G.capo=racha(Ca,p=>cp(p[0],p[2]))[0];
  G.fixo=face(junta(La,Fr,Tr,R4),(c,n)=>c[1]>.34&&!(c[0]>1.0&&c[1]<.9))[0];
  for(const q in G){let m=G[q];m={p:m.p,n:m.n.map(v=>v.map(x=>-x)),i:m.i.map((_,i)=>m.i[i%3==1?i+1:i%3==2?i-1:i])};const teto=(p)=>p[1]>1.0?[.20,.19,.18]:[.018,.018,.02];dois(q,'misto',menos(m,q=='fixo'?1500:q=='pd'||q=='pt'?420:360,{err:.006}),q=='capo'||q=='tampa'?{c:'#141416',r:.8}:{cf:teto,r:.92})}}
 dentro=0;
 // caixas de roda
 for(const a of[D.xf,D.xr]){const Ra=S.Ra+.012,N=30,A=[],B=[];for(let i=0;i<=N;i++){const t=-.38+(PI+.76)*i/N,x=a+cos(t)*Ra,y=D.R+sin(t)*Ra,p=lad(x,Math.max(y,.2));A.push([x,y,(p?p[2]:.86)-.030]);B.push([x,y,.46])}dois('fixo','misto',faixa(A,B),{c:'#0a0a0b',r:.95});const m=M();m.p.push([a,D.R,.46]);m.n.push([0,0,1]);for(const p of B){m.p.push(p);m.n.push([0,0,1])}for(let i=0;i<N;i++)m.i.push(0,1+i,2+i);dois('fixo','misto',m,{c:'#070708',r:.95})}
 // assoalho por baixo
 b('fixo','misto',poe(caixa([1.98,.012,.70],.01,1),[0,.150,0]),{c:'#09090a',r:.9});
 dentro='mistoI';cabineG(b,dois,{couro:'#74503d',linha:'#c9a58c',texto,z:(x,y)=>lad(x,y)[2],portas:{pd:[-.235,.86],pt:[-.86,-.29]}});dentro='mistoM';cofre();mala();dentro=0;
 function cofre(){
  const y0=.50,W=[];{const A=amostra(encolhe(CAPO,.026),64),a=A.map(q=>{const p=cima(q[0],q[1]);return add(p,[0,-1,0],.045)}),c=A.map(q=>[q[0],y0,q[1]]);b('fixo','misto',du(faixa(a,c,1)),{c:'#101012',r:.8});const m=M();m.p.push([1.5,y0,0]);m.n.push([0,1,0]);for(const p of c){m.p.push(p);m.n.push([0,1,0])}for(let i=0;i<64;i++)m.i.push(0,1+(i+1)%64,1+i);b('fixo','misto',du(m),{c:'#0a0a0b',r:.9})}
  const cx=(h,p,o,r=.02,e=[0,0,0],k=2)=>b('fixo','misto',poe(caixa(h,r,k),p,e),o);
  cx([.21,.055,.27],[1.46,.70,.02],{c:'#0c0c0e',r:.35},.03);for(const z of[-.15,-.05,.05,.15])cx([.18,.008,.012],[1.46,.757,.02+z],{c:'#17171a',r:.3},.006,[0,0,0],1);
  b('fixo','misto',texto('GROWSE',.045,(s,h,z)=>[1.60-h,.7565+z,.02-s],.18,.004,.34),{c:'#c01526',r:.3});
  cx([.09,.09,.09],[1.27,.66,.50],{c:'#111114',r:.6},.012);cx([.092,.012,.092],[1.27,.752,.50],{c:'#2a2b30',r:.5},.006);cx([.012,.012,.016],[1.31,.772,.46],{c:'#b01020',r:.4},.004,[0,0,0],1);cx([.012,.012,.016],[1.31,.772,.55],{c:'#2a2a2a',r:.4},.004,[0,0,0],1);
  cx([.055,.06,.055],[1.24,.70,-.50],{c:'#cfd3cf',r:.35},.02);b('fixo','misto',poe(torno([[.028,0],[.028,.022],[.02,.026],[.0001,.026]],18),[1.24,.758,-.50],[-PI/2,0,0]),{c:'#0b0b0c',r:.4});b('fixo','misto',poe(torno([[.024,0],[.024,.02],[.017,.024],[.0001,.024]],18),[1.60,.70,-.42],[-PI/2,0,0]),{c:'#1d55b8',r:.4});
  for(const z of[.545,-.545])b('fixo','misto',poe(torno([[.085,0],[.085,.02],[.06,.034],[.03,.036],[.03,.044],[.0001,.044]],26),[1.40,.74,z],[-PI/2,0,0]),{c:'#1b1c20',r:.45,m:.4});
  cx([.11,.06,.12],[1.66,.66,.40],{c:'#121215',r:.5},.02);b('fixo','misto',tubo([[1.62,.70,.32],[1.58,.735,.27],[1.50,.72,.29]],.034,12),{c:'#0c0c0d',r:.7});b('fixo','misto',tubo([[1.70,.66,-.30],[1.62,.69,-.26],[1.48,.685,-.27]],.026,12),{c:'#a30f1d',r:.45});b('fixo','misto',tubo([[1.76,.62,.10],[1.70,.67,.05],[1.62,.68,.03]],.022,10),{c:'#0c0c0d',r:.7});
  cx([.025,.03,.50],[1.80,.655,0],{c:'#17181b',r:.5},.01);cx([.03,.016,.55],[1.20,.79,0],{c:'#8f9298',r:.3,m:1},.008)}
 function mala(){const x0=-1.24,x1=-2.0,y0=.60,z=.52,o={c:'#111113',r:.95},q=(A,B)=>b('fixo','misto',du(faixa(A,B)),o);q([[x0,y0,-z],[x0,y0,z]],[[x1,y0,-z],[x1,y0,z]]);for(const s of[z,-z])q([[x0,y0,s],[x1,y0,s]],[[x0,1.0,s*1.08],[x1,1.0,s*1.12]]);q([[x1,y0,-z],[x1,y0,z]],[[-2.06,.665,-z*1.08],[-2.06,.665,z*1.08]]);q([[x0,y0,-z],[x0,y0,z]],[[x0-.02,.98,-z],[x0-.02,.98,z]]);
  b('fixo','misto',poe(caixa([.03,.006,.50],.004,1),[-2.02,.662,0]),{c:'#7d8087',r:.35,m:1});b('fixo','misto',texto('GROWSE',.06,(s,h,zz)=>[-1.62+h*1,y0+.003+zz,-s],.17,.002,.34),COS)}
}
