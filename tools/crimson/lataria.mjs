import{D,S,malha,curve,poly,rpoly,ss}from'./forma.mjs';import{lp,cl,add,sub,cross,norm,len,dot,M,simp,Carro,PI}from'./geo.mjs';
const F=S.F,Rf=curve(D.roof),T=curve(D.top);
export const G=.0046; // folga entre painéis
// ---- desenhos (vista lateral x,y | frente e traseira z,y | cima x,z)
const tet=(x0,x1,n,f)=>[...Array(n+1)].map((_,i)=>{const x=lp(x0,x1,i/n);return[x,Rf(x)-f]});
export const VID={frente:[[.905,.968],...tet(.335,-.205,4,.078),[-.215,.992]],tras:[[-.305,.994],...tet(-.295,-1.10,4,.078),[-1.155,1.27],[-1.03,1.018]],quina:[[-1.115,1.058],[-1.235,1.292],...tet(-1.25,-1.40,2,.092),[-1.50,1.215],[-1.385,1.125]]};
export const PORTA={pd:[[.90,.262],[.958,.52],[.974,.78],[.962,.935],[.915,.98],...tet(.345,-.24,5,.048),[-.262,1.0],[-.262,.262]],pt:[[-.262,.262],[-.262,1.0],...tet(-.24,-1.10,5,.048),[-1.205,1.262],[-1.075,1.02],[-1.035,.86],[-.93,.66],[-.845,.50],[-.80,.36],[-.785,.262]]};
export const FAROL=[[.395,.668],[.60,.656],[.845,.680],[.862,.762],[.70,.750],[.47,.718],[.405,.702]];
export const LANT=[[.33,.825],[.60,.800],[.90,.795],[.90,.935],[.72,.925],[.42,.905],[.33,.892]];
export const BOCA=[[-.50,.435],[-.575,.345],[-.49,.225],[.49,.225],[.575,.345],[.50,.435]],AR=[[.635,.490],[.755,.520],[.765,.335],[.735,.240],[.655,.240]];
export const CAPO=[[1.935,-.02],[1.93,.20],[1.90,.42],[1.835,.60],[1.72,.665],[1.40,.695],[1.18,.715],[1.085,.70],[1.13,.45],[1.165,.2],[1.175,-.02]].concat([[1.175,-.2],[1.13,-.45],[1.085,-.70],[1.18,-.715],[1.40,-.695],[1.72,-.665],[1.835,-.60],[1.90,-.42],[1.93,-.20]]);
export const TAMPA=[[-.585,.665],[.585,.665],[.61,.80],[.628,.94],[.612,1.05],[.555,1.22],[.515,1.40],[-.515,1.40],[-.555,1.22],[-.612,1.05],[-.628,.94],[-.61,.80]];
export function lataria(car,{h=.013,alvo=30000}={}){
 const{P,X,grad,proj}=malha(h);const Ts=[];for(let i=0;i<X.length;i+=3)Ts.push([X[i],X[i+1],X[i+2],'tinta','fixo']);let TT=Ts;
 const cx=(t,k)=>(P[t[0]][k]+P[t[1]][k]+P[t[2]][k])/3,tn=t=>norm(cross(sub(P[t[1]],P[t[0]]),sub(P[t[2]],P[t[0]])));
 const cut=(g,set,only)=>{const Gv=new Map(),val=i=>{let v=Gv.get(i);if(v==null){v=g(P[i]);if(Math.abs(v)<1e-4)v=v<0?-1e-4:1e-4;Gv.set(i,v)}return v},C=new Map(),O=[];
  const mid=(a,b)=>{const k=a<b?a*1e7+b:b*1e7+a;let m=C.get(k);if(m!=null)return m;const A=P[a],B=P[b];let lo=0,hi=1,ga=val(a),fa=ga,fb=val(b),t,p;for(let i=0;i<7;i++){t=cl(lo+(hi-lo)*(fa/(fa-fb)),lo,hi);p=[lp(A[0],B[0],t),lp(A[1],B[1],t),lp(A[2],B[2],t)];const v=g(p);if(Math.abs(v)<1e-5)break;if((v<0)==(ga<0)){lo=t;fa=v}else{hi=t;fb=v}}m=P.length;P.push(p);Gv.set(m,1e-4);C.set(k,m);return m};
  for(const t of TT){if(only&&!only(t)){O.push(t);continue}const s=[val(t[0])<0,val(t[1])<0,val(t[2])<0],n=s[0]+s[1]+s[2];if(!n){O.push(t);continue}if(n==3){const q=t.slice();set(q);O.push(q);continue}const o=n==1?s.indexOf(true):s.indexOf(false),a=t[o],b=t[(o+1)%3],c=t[(o+2)%3],ab=mid(a,b),ac=mid(a,c),mk=(x,y,z,neg)=>{const q=[x,y,z,t[3],t[4]];if(neg)set(q);O.push(q)};mk(a,ab,ac,n==1);mk(ab,b,c,n==2);mk(ab,c,ac,n==2)}TT=O.filter(t=>t[3]!='X')};
 const mat=m=>t=>{t[3]=m},pan=m=>t=>{t[4]=m},fora=t=>{t[3]='X'};
 cut(p=>p[2],fora);
 for(const a of[D.xf,D.xr])cut(p=>Math.max(Math.hypot(p[0]-a,p[1]-D.R)-S.Ra,.44-p[2]),fora);
 const lado=t=>cx(t,2)>.5&&tn(t)[2]>.12&&cx(t,1)>.92,fr=t=>tn(t)[0]>.18&&cx(t,1)>D.cowl[1]-.1&&cx(t,0)<D.cowl[0]+.25,tr=t=>tn(t)[0]<-.1&&cx(t,1)>1.0&&cx(t,0)<-1.5;
 // vidros laterais: acabamento piano em volta, vidro por dentro
 const tir=[[.955,.952],[.35,1.312],...tet(.30,-1.38,8,.066),[-1.53,1.21],[-1.395,1.09],[-1.10,1.035],[-1.02,1.000]];
 {const a=rpoly(tir,.012);cut(p=>a(p[0],p[1]),mat('piano'),t=>lado(t)&&t[3]=='tinta');for(const k in VID){const v=rpoly(VID[k],k=='quina'?.016:.02);cut(p=>v(p[0],p[1]),mat('vidro'),t=>lado(t)&&t[3]=='piano')}}
 // para-brisa e vidro da tampa
 const wb=(P,r,ok,m='vidro',de=['tinta','piano'])=>{const a=rpoly(P,r);cut(p=>a(p[2],p[1]),mat(m),t=>ok(t)&&de.includes(t[3]))};
 wb([[-.735,D.cowl[1]+.012],[.735,D.cowl[1]+.012],[.61,D.header[1]-.012],[-.61,D.header[1]-.012]],.03,fr,'piano');wb([[-.70,D.cowl[1]+.03],[.70,D.cowl[1]+.03],[.578,D.header[1]-.04],[-.578,D.header[1]-.04]],.05,fr);
 wb([[-.555,1.052],[.555,1.052],[.495,1.345],[-.495,1.345]],.05,tr,'piano');wb([[-.528,1.078],[.528,1.078],[.472,1.312],[-.472,1.312]],.045,tr);
 // teto e colunas da frente em preto piano
 cut(p=>Rf(p[0])-.092-p[1],mat('piano'),t=>t[3]=='tinta'&&cx(t,1)>1.2&&cx(t,0)>-1.74&&cx(t,0)<.75);
 cut(p=>{const y=lp(D.cowl[1],D.header[1],(D.cowl[0]-p[0])/(D.cowl[0]-D.header[0]));return Math.max(y-.075-p[1],.935-p[1])},mat('piano'),t=>t[3]=='tinta'&&cx(t,1)>.90&&cx(t,0)>.2&&cx(t,0)<1.05&&cx(t,2)>.45);
 // churrasqueira (base do para-brisa)
 cut(p=>{const u=p[2]/D.hw,x=D.cowl[0]+.078-D.wcv*u*u;return Math.max(p[0]-x,Math.abs(p[2])-.72)},mat('preto'),t=>t[3]=='tinta'&&tn(t)[1]>.4&&cx(t,0)>.8&&cx(t,0)<1.25&&cx(t,1)<1.02);
 // frente
 const fz=x0=>t=>tn(t)[0]>-.2&&cx(t,0)>x0,tz=x0=>t=>tn(t)[0]<.25&&cx(t,0)<x0;
 const reg=(Q,r,m,ok,de=['tinta'],b=0)=>{const a=rpoly(Q,r);cut(p=>a(p[2],p[1])-b,mat(m),t=>ok(t)&&de.includes(t[3]))};
 reg(BOCA,.03,'preto',t=>cx(t,0)>1.5,['tinta'],.014);reg(AR,.022,'preto',t=>cx(t,0)>1.5,['tinta'],.010);
 reg([[-.42,.668],[.42,.668],[.42,.708],[.0,.708],[-.42,.708]],.006,'piano',fz(1.5));
 reg(FAROL,.018,'piano',fz(1.35),['tinta','piano'],.009);reg(FAROL,.014,'lente',fz(1.35),['piano']);
 // traseira
 reg([[-.36,.83],[.36,.83],[.36,.89],[-.36,.89]],.006,'piano',tz(-1.7));{const a=rpoly(LANT,.016),q=p=>Math.max(a(p[2],p[1]),p[0]+1.865+(p[1]-.86)*.5);cut(p=>q(p)-.008,mat('piano'),t=>tz(-1.7)(t)&&t[3]!='preto');cut(q,mat('lanterna'),t=>tz(-1.7)(t)&&t[3]=='piano')}
 reg([[-.29,.415],[.29,.415],[.27,.575],[-.27,.575]],.02,'preto',tz(-1.7));
 reg([[-.80,.12],[.80,.12],[.70,.30],[.56,.375],[-.56,.375],[-.70,.30]],.03,'preto',tz(-1.6));
 // saia e base
 {const c=curve([[-2.2,.24],[-1.7,.23],[-1.0,.232],[.9,.222],[1.7,.215],[2.2,.215]],0);cut(p=>p[1]-c(p[0]),mat('preto'),t=>t[3]=='tinta')}
 for(const t of TT)if(t[3]=='tinta'&&tn(t)[1]<-.8&&cx(t,1)<.4)t[3]='preto';
 // ---- painéis móveis, com folga de verdade
 const naSup=d=>p=>{const v=d(p);if(Math.abs(v)>.03)return v;const e=1e-3,g=[0,1,2].map(k=>{const a=p.slice(),b=p.slice();a[k]+=e;b[k]-=e;return(d(a)-d(b))/2/e}),n=norm(grad(p)),q=dot(g,n),l=Math.sqrt(Math.max(.03,dot(g,g)-q*q));return v/l};
 const painel=(d0,nome,ok)=>{const d=naSup(d0);cut(p=>d(p)-G/2,t=>{t[4]='~'+nome},t=>ok(t)&&t[4]=='fixo');cut(p=>-(d(p)+G/2),fora,t=>t[4]=='~'+nome);for(const t of TT)if(t[4]=='~'+nome)t[4]=nome};
 const fecha=(Q,r)=>{const a=rpoly(Q,r);return p=>a(p[0],p[1])};
 {const lz=t=>cx(t,2)>.52&&tn(t)[2]>.05&&cx(t,1)>.2;painel(fecha(PORTA.pd,.03),'pd',lz);painel(fecha(PORTA.pt,.03),'pt',lz)}
 {const a=rpoly(CAPO,.045);painel(p=>a(p[0],p[2]),'capo',t=>tn(t)[1]>.35&&cx(t,1)>.7&&cx(t,0)>1.0)}
 {const a=rpoly(TAMPA,.035);painel(p=>Math.max(a(p[2],p[1]),p[0]+1.655),'tampa',t=>cx(t,0)<-1.6&&tn(t)[0]<.3)}
 // junções fixas: para-choques
 const risco=(Q,ok)=>{const w=G*.42;cut(p=>{let d=1e9;for(let i=0;i<Q.length-1;i++){const a=Q[i],b=Q[i+1],vx=b[0]-a[0],vy=b[1]-a[1],t=cl(((p[0]-a[0])*vx+(p[1]-a[1])*vy)/(vx*vx+vy*vy),0,1);d=Math.min(d,Math.hypot(p[0]-a[0]-vx*t,p[1]-a[1]-vy*t))}return d-w},fora,ok)};
 risco([[1.60,.540],[1.72,.635],[1.80,.692]],t=>cx(t,2)>.5&&t[3]=='tinta'&&t[4]=='fixo'&&cx(t,0)>1.4);
 risco([[-1.655,.56],[-1.78,.70],[-1.90,.795]],t=>cx(t,2)>.5&&t[3]=='tinta'&&t[4]=='fixo'&&cx(t,0)<-1.4);
 // ---- normais e vértices finais
 const N=new Map(),nor=i=>{let n=N.get(i);if(!n){n=norm(grad(P[i]));N.set(i,n)}return n};
 const aoC=(p,n)=>{let s=0,w=0;for(const[d,k]of[[.03,1],[.08,.8],[.17,.6],[.32,.4]]){const q=add(p,n,d),f=Math.min(F(q[0],q[1],Math.abs(q[2])),q[1]*1.1+.02);s+=k*cl(1-f/d,0,1);w+=k}return cl(1-s/w*1.1,.2,1)};
 const gr={},tot={};for(const t of TT)(gr[t[4]+'/'+t[3]]=gr[t[4]+'/'+t[3]]||[]).push(t);
 // bordas de verdade: arestas sem vizinho no painel (folga, caixa de roda, moldura do vidro)
 const lim=new Set(['vidro','lente','lanterna']),lb={},bv={};for(const t of TT){if(lim.has(t[3]))continue;const L=lb[t[4]]||(lb[t[4]]=new Map());for(let e=0;e<3;e++){const a=t[e],b=t[(e+1)%3],k=a<b?a+'_'+b:b+'_'+a;L.has(k)?L.set(k,null):L.set(k,[a,b])}}
 for(const pn in lb){const q=bv[pn]=new Set();for(const v of lb[pn].values())if(v&&!(P[v[0]][2]<6e-4&&P[v[1]][2]<6e-4)){q.add(v[0]);q.add(v[1])}}
 const saida=[];const O=(pn,mt,m)=>saida.push([pn,mt,m]);const nTri=TT.length,FT={};
 for(const k in gr){const[pn,mt]=k.split('/'),mp=new Map(),id=[],p=[],n=[],x=[];for(const t of gr[k])for(let i=0;i<3;i++){let q=mp.get(t[i]);if(q==null){q=p.length;mp.set(t[i],q);id.push(t[i]);p.push(P[t[i]]);n.push(nor(t[i]))}x.push(q)}
  const al=Math.max(60,Math.round(alvo*gr[k].length/nTri*(mt=='vidro'||mt=='preto'?.45:1.25))),ix=x.length/3>al?Array.from(simp(p,n,x,al,{w:.35,err:.0012})):x;FT[k]=ix.map(i=>id[i]);
  const mp2=new Map(),m=M();m.ao=[];const rec=mt=='vidro'?.0035:0;for(const i of ix){let q=mp2.get(i);if(q==null){q=m.p.length;mp2.set(i,q);m.p.push(rec?add(p[i],n[i],-rec):p[i]);m.n.push(n[i]);m.ao.push(aoC(p[i],n[i]))}m.i.push(q)}O(pn,mt,m)}
 // tira da borda usa os vértices que sobraram
 const lb2={};for(const k in FT){const[pn,mt]=k.split('/');if(lim.has(mt)||!bv[pn])continue;const E=new Map(),x=FT[k];for(let t=0;t<x.length;t+=3)for(let e=0;e<3;e++){const a=x[t+e],b=x[t+(e+1)%3],q=a<b?a+'_'+b:b+'_'+a;E.has(q)?E.set(q,null):E.set(q,[a,b,x[t+(e+2)%3],mt])}for(const v of E.values())if(v&&bv[pn].has(v[0])&&bv[pn].has(v[1]))(lb2[pn]=lb2[pn]||[]).push(v)}
 const PF=[[0,0],[.0014,.0009],[.0020,.0034],[.0020,.016]];
 for(const pn in lb2){const by={},tg=new Map();for(const v of lb2[pn]){const[a,b,c,mt]=v;const e=norm(sub(P[b],P[a])),nn=norm(add(nor(a),nor(b)));let o=norm(cross(e,nn));if(dot(o,sub(P[c],P[a]))>0)o=o.map(q=>-q);for(const i of[a,b]){const g=tg.get(i)||[0,0,0];tg.set(i,add(g,o))}(by[mt]=by[mt]||[]).push([a,b,o])}
  for(const mt in by){const m=M();m.ao=[];const ch=new Map(),fil=i=>{let q=ch.get(i);if(q!=null)return q;q=m.p.length;ch.set(i,q);const n=nor(i),t=norm(tg.get(i)),arco=[D.xf,D.xr].some(a=>Math.abs(Math.hypot(P[i][0]-a,P[i][1]-D.R)-S.Ra)<.002)&&P[i][2]>.45;PF.forEach(([s,d],j)=>{const ang=[0,.7,1.4,1.5][j],dd=arco&&j==3?.045:d;m.p.push(add(add(P[i],t,arco?-s:s*.0),n,-d*(1)).map((v,k)=>v));m.p[m.p.length-1]=add(add(P[i],t,(arco?0:s*.35)),n,-dd);m.n.push(norm(add(n.map(v=>v*cos_(ang)),t,sin_(ang))));m.ao.push([1,.95,.6,.16][j])});return q};
   for(const[a,b,o]of by[mt]){const A=fil(a),B=fil(b);for(let j=0;j<3;j++){const q=[A+j,B+j,A+j+1,B+j+1],nx=cross(sub(m.p[q[1]],m.p[q[0]]),sub(m.p[q[2]],m.p[q[0]])),av=add(m.n[q[0]],m.n[q[3]]);dot(nx,av)>0?m.i.push(q[0],q[1],q[2],q[1],q[3],q[2]):m.i.push(q[0],q[2],q[1],q[1],q[2],q[3])}}O(pn,mt,m)}}
 return{saida,P,nor,F,grad,proj}}
const cos_=Math.cos,sin_=Math.sin;
