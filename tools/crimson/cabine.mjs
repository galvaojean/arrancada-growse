// Cabine da família Growse: painel em camadas, telas curvas, volante com o símbolo, bancos costurados, console e portas. Medidas no espaço do Crimson.
import{lp,cl,PI,cos,sin,add,sub,cross,norm,len,dot,M,junta,poe,esp,bolha,torno,tubo,extr,isca,menos,rot,limpa,racha,hex}from'./geo.mjs';
import{caixa as caixa_}from'./geo.mjs';
import{smax,smin,ss}from'./corpo.mjs';import{marca,CLARO,ROXO}from'./marca.mjs';
const caixa=(h,r,k)=>caixa_(h,r,Math.max(...h)<.03||r<.0035?1:k);
const rb=(p,h,r)=>{const q=p.map((v,i)=>Math.abs(v)-h[i]+r);return Math.hypot(Math.max(q[0],0),Math.max(q[1],0),Math.max(q[2],0))+Math.min(Math.max(...q),0)-r},g2=(p,c,a)=>{const x=p[0]-c[0],y=p[1]-c[1];return[x*cos(a)+y*sin(a),-x*sin(a)+y*cos(a),p[2]-c[2]]};
// b(painel,mat,malha,opções); dois() espelha; o: {couro,couro2,linha,luz,fundo,z(x,y),portas:{pd:[x0,x1],pt:[x0,x1]},texto}
export function cabine(b,dois,o){
 const CO={c:o.couro,r:.62},CE={c:o.couro2||'#121215',r:.66},LI={c:o.linha,r:.7},PT={c:'#0d0d10',r:.80},PIA={c:'#050506',r:.10},ALU={c:'#b9bdc4',r:.26,m:1},ESC={c:'#3b3d43',r:.32,m:1},CAR={c:'#131316',r:.95},BOR={c:'#08080a',r:.9};
 const put=(m,q)=>b('fixo','misto',m,q),selo=(alt,f,z)=>{const[a,c]=marca(alt,f,z);put(a,CLARO);put(c,ROXO)};
 // ---------- bancos da frente
 const inc=.30,X0=.19,flu=(s,p)=>Math.pow(Math.abs(Math.sin(s*PI/p)),.55);
 const ban=(x,y,z)=>{const p=[x,y,z],az=Math.abs(z),a=g2(p,[.02,.105,0],.10);let v=rb([a[0],a[1]+.018*cos(cl(z/.17,-1,1)*PI/2),a[2]],[.255,.060,.185],.05);
  v=smin(v,rb(g2([x,y,az],[.03,.150,.205],.08),[.235,.062,.042],.038),.03);const e=g2(p,[-.225,.12,0],inc),s=e[1],w=lp(.205,.165,cl((s-.25)/.4,0,1))-.035*ss(.55,.72,s);v=smin(v,rb([e[0]+.015*cos(cl(z/.16,-1,1)*PI/2),s-.33,z],[.052,.34,w],.045),.045);
  v=smin(v,rb([e[0]-.045,s-.29,az-lp(.215,.185,cl(s/.5,0,1))],[.062,.215,.036],.034),.03);v=smin(v,rb([e[0]-.015,s-.735,z],[.050,.095,.115],.045),.045);v=smax(v,-rb([e[0],s-.635,z],[.2,.018,.060],.016),.012);
  // gomos do miolo
  const k=ss(.140,.122,az);if(k>0){if(e[0]>-.005&&s>.05&&s<.57)v+=k*.0085*(1-flu(s-.05,.058));if(a[1]>.01&&a[0]>-.17&&a[0]<.24)v+=k*.0085*(1-flu(a[0]+.17,.058))}
  return v};
 const BB=isca(ban,[-.52,-.02,-.30],[.36,1.02,.30],.0125,5200,0);
 const miolo=p=>{const e=g2(p,[-.225,.12,0],inc),a=g2(p,[.02,.105,0],.10),az=Math.abs(p[2]);const enc=Math.max(az-.136,-(e[0]-.002),.045-e[1],e[1]-.578),ass=Math.max(az-.136,.02-a[1],-.185-a[0],a[0]-.243);return Math.min(enc,ass)};
 const costas=p=>{const e=g2(p,[-.225,.12,0],inc);return Math.max(e[0]+.018,.02-e[1])};
 const[Bm,Br]=racha(BB,miolo),[Bc,Bl]=racha(Br,costas);
 // linha de costura por cima do banco
 const naBan=(p0,d)=>{let p=p0.slice();for(let i=0;i<60;i++){const v=ban(...p);if(v<.0006)break;p=add(p,d,v*.8)}return p};
 const inv=(e)=>{const c=cos(inc),s=sin(inc);return[e[0]*c-e[1]*s-.225,e[0]*s+e[1]*c+.12,e[2]]},dEnc=[-cos(inc),-sin(inc),0];
 const cs=[];for(const s of[1,-1]){const q=[];for(let i=0;i<=18;i++)q.push(naBan(inv([.20,.06+.515*i/18,s*.143]),dEnc));cs.push(q);const r=[];for(let i=0;i<=13;i++)r.push(naBan([-.15+.37*i/13,.34,s*.143],[0,-1,0]));cs.push(r)}{const q=[];for(let i=0;i<=8;i++)q.push(naBan(inv([.20,.585,lp(-.143,.143,i/8)]),dEnc));cs.push(q)}
 for(const z of[.37,-.37]){const P=[-.10,X0,z],pp=m=>poe(m,P);put(pp(Bm),CO);put(pp(Bl),CE);put(pp(Bc),{c:'#0b0b0d',r:.35});for(const q of cs)put(pp(tubo(q,.0019,3)),LI);
  {const f=(s,h,zz)=>{const p=naBan(inv([.20,.628+h+.10,s]),dEnc);return add(add(p,P),dEnc,-zz-.0008)};selo(.050,f,.0022)}
  put(poe(caixa([.20,.03,.17],.012,1),P),BOR);for(const s of[1,-1])put(poe(caixa([.24,.012,.014],.004,1),[-.08,.165,z+s*.15]),ESC);
  const e=Math.sign(z);put(tubo([[-.40,.30,z+e*.235],[-.43,.80,z+e*.22],[-.45,1.12,e*.66]],[.022,.0015],6),{c:'#17171a',r:.8});put(poe(caixa([.016,.030,.011],.004,1),[-.24,.44,z-e*.262],[0,0,.3]),BOR);put(poe(caixa([.010,.005,.009],.002,1),[-.248,.470,z-e*.262],[0,0,.3]),{c:'#c01526',r:.4})}
 // ---------- banco de trás
 {const tr=(x,y,z)=>{const p=[x,y,z],a=g2(p,[.06,.10,0],.10);let v=rb(a,[.25,.065,.60],.05);const e=g2(p,[-.21,.10,0],.38);v=smin(v,rb([e[0],e[1]-.31,z],[.06,.31,.60],.05),.05);for(const c of[-.40,.40])v=smin(v,rb([e[0]-.005,e[1]-.69,z-c],[.045,.075,.115],.04),.02);const u=Math.abs(Math.abs(z)-.16);v+=.014*Math.exp(-Math.pow(u/.012,2));const az=Math.abs(Math.abs(z)-.385),k=ss(.150,.130,az);if(k>0){if(e[0]>0&&e[1]>.06&&e[1]<.58)v+=k*.008*(1-flu(e[1]-.05,.06));if(a[1]>.02&&a[0]<.24)v+=k*.008*(1-flu(a[0]+.17,.06))}return v};
  const T=isca(tr,[-.56,-.02,-.66],[.36,.95,.66],.018,3800,0),[m,r]=racha(T,p=>{const e=g2(p,[-.21,.10,0],.38),a=g2(p,[.06,.10,0],.10),az=Math.abs(Math.abs(p[2])-.385);return Math.min(Math.max(az-.145,-e[0],.05-e[1],e[1]-.585),Math.max(az-.145,.02-a[1],-.17-a[0],a[0]-.238))});for(const[x,q]of[[m,CO],[r,CE]])put(poe(x,[-.98,.235,0]),q)}
 // ---------- painel em três camadas
 const cur=z=>.10*Math.pow(Math.min(1,Math.abs(z)/.66),3);
 {const topo=(x,y,z)=>{let v=rb([x+cur(z)-.03,y,z],[.185,.040,.668],.034);v=smin(v,rb(g2([x,y,z+.33],[-.105,.045,0],-.10),[.085,.018,.185],.017),.05);return v-.0};const m=poe(isca(topo,[-.34,-.08,-.70],[.26,.14,.70],.016,3600,0),[.90,.845,0]);put(m,PT);
  const meio=(x,y,z)=>rb([x+cur(z),y,z],[.13,.046,.655],.030);put(poe(isca(meio,[-.30,-.08,-.69],[.17,.08,.69],.015,2600,0),[.825,.752,0]),CO);
  const baixo=(x,y,z)=>{let v=rb([x+cur(z)*.9,y,z],[.115,.105,.640],.045);return smax(v,-rb([x+.10,y-.02,z-.37],[.02,.050,.175],.012),.008)};put(poe(isca(baixo,[-.27,-.15,-.68],[.16,.15,.68],.016,2600,0),[.860,.625,0]),PT);
  // frisos, costura e luz
  const cu=(x,y,zm=.63,n=28)=>[...Array(n+1)].map((_,i)=>{const z=lp(-zm,zm,i/n);return[x-cur(z),y,z]});
  put(tubo(cu(.690,.797),[.0045,.0026],6),ALU);put(tubo(cu(.7015,.708),[.0035,.0030],6),ALU);b('fixo','luzI',tubo(cu(.700,.7015),.0024,6),{c:'#ffffff'});
  for(const y of[.784,.7205])put(tubo(cu(.6935+(y<.75?.002:0),y),.0014,3),LI)}
 // difusores de ar
 const ar=(z,w,ya=.752)=>{const x=.694-cur(z),a=Math.atan(.30*Math.pow(Math.abs(z)/.66,2)/.66*-1)*Math.sign(z)*-1,P=m=>poe(m,[x,ya,z],[0,a,0]);const ou=[],N=28;for(let i=0;i<N;i++){const t=i/N*2*PI,f=v=>Math.sign(v)*Math.pow(Math.abs(v),.42);ou.push([0,f(sin(t))*.0235,f(cos(t))*w])}put(P(tubo(ou,[.0036,.0028],6,{f:1,up:[1,0,0]})),ALU);put(P(poe(caixa([.0015,.0225,w*.985],.001,1),[.006,0,0])),{c:'#020203',r:.95});for(const y of[-.0135,-.0045,.0045,.0135])put(P(poe(caixa([.0062,.0010,w*.95],.0008,1),[.0005,y,0],[0,0,-.35])),PIA);put(P(poe(caixa([.0065,.0165,.0011],.0008,1),[.003,0,0])),PIA);put(P(poe(caixa([.003,.0032,.0075],.0015,1),[-.0068,.0045,0])),ALU)};
 ar(.555,.062);ar(-.575,.050);ar(.045,.056);ar(-.085,.056);
 {const f=(s,h,z)=>[.6925-cur(.31+s)-z,.752+h,.31+s];put(o.texto('GROWSE',.0165,f,.17,.0016,.34),ALU)}
 // ---------- telas
 const tela=(c,w,h,e,u0,u1)=>{const m=M(),Y=[[-h,-w],[-h,w],[h,w],[h,-w]];for(const[y,z]of Y){m.p.push(add(rot([0,y,z],e),c));m.n.push(rot([-1,0,0],e))}m.i=[0,1,2,0,2,3];m.u=[[u0,0],[u1,0],[u1,1],[u0,1]];return m};
 for(const[c,w,h,e,u0,u1]of[[[.666,.916,-.36],.138,.049,[0,0,-.20],0,.5],[[.668,.912,-.045],.158,.066,[0,.15,-.20],.5,1]]){b('fixo','tela',tela(c,w,h,e,u0,u1),{});put(poe(caixa([.0065,h+.0065,w+.0065],.006,2),add(c,[.0078,.0006,0]),e),PIA);put(poe(caixa([.0030,h+.0075,w+.0075],.003,1),add(c,[.0125,.0008,0]),e),ALU)}
 // ---------- volante
 {const c=[.535,.775,-.36],e=[0,0,-.36],V=[];for(let i=0;i<56;i++){const a=i/56*2*PI;let y=sin(a)*.180,z=cos(a)*.184;if(y<-.136)y=-.136-(-.136-y)*.10;V.push([0,y,z])}const ob=m=>poe(m,c,e),un=p=>rot(sub(p,c),[0,0,.36]);
  const aro=ob(tubo(V,t=>{const a=t*2*PI,k=Math.exp(-Math.pow((Math.abs(cos(a))-.93)/.10,2));return[.0158+.0022*k,.0150+.0018*k]},12,{f:1,up:[1,0,0]})),[mk,rs]=racha(aro,p=>{const q=un(p);return Math.max(Math.abs(q[2])-.008,.15-q[1])});put(mk,LI);put(rs,{c:'#101013',r:.72});
  {const q=V.map(([x,y,z])=>{const l=Math.hypot(y,z);return[-.0145,y*(1-.006/l),z*(1-.006/l)]});put(ob(tubo(q,.0012,3,{f:1,up:[1,0,0]})),LI)}
  // cubo e símbolo
  put(ob(poe(bolha([.024,.047,.058],.62,28,14),[.006,.002,0])),{c:'#0f0f12',r:.5});{const A=[];for(let i=0;i<40;i++){const a=i/40*2*PI;A.push([-.0135,sin(a)*.0245+.002,cos(a)*.0245])}put(ob(tubo(A,.0014,6,{f:1,up:[1,0,0]})),ALU)}
  {const f=(s,h,z)=>add(rot([-.0188-z,h+.002,s],e),c);selo(.034,f,.0022)}
  // braços: alumínio escovado com comandos pretos
  for(const s of[1,-1]){const br=extr([[.046,-.024],[.118,-.016],[.168,.004],[.170,.022],[.118,.026],[.046,.030]],-.004,.004,.0025),v=m=>ob(poe(m,[-.001,0,0],[0,s>0?-PI/2:PI/2,0]));put(v(s>0?br:br),ALU);put(ob(poe(caixa([.0035,.0155,.027],.005,2),[-.0062,.006,s*.094])),PIA);for(const[y,z]of[[.013,.080],[.013,.108],[-.002,.080],[-.002,.108]])put(ob(poe(caixa([.0014,.0042,.0085],.0012,1),[-.0102,y,s*z])),{c:'#2b2d33',r:.45});
   // borboletas finas atrás do aro
   put(ob(poe(extr([[.108,-.008],[.146,-.014],[.155,.016],[.150,.058],[.136,.070],[.122,.044],[.108,.026]],-.0016,.0016,.0008),[.026,0,0],[0,s>0?-PI/2:PI/2,0])),{c:'#33353b',r:.34,m:.9})}
  {const q=[[-.026,-.040],[.026,-.040],[.017,-.132],[-.017,-.132]];put(ob(poe(extr(q,-.004,.004,.0025),[-.001,0,0],[0,-PI/2,0])),ALU);put(ob(poe(extr([[-.012,-.056],[.012,-.056],[.007,-.118],[-.007,-.118]],0,.0015,.0006),[-.0055,0,0],[0,-PI/2,0])),BOR)}
  put(poe(tubo([[.02,0,0],[.25,-.09,0]],[.040,.034],14),c),PT);for(const s of[1,-1])put(tubo([add(c,[.055,-.012,s*.03]),add(c,[.060,.004,s*.11]),add(c,[.055,.012,s*.165])],[.0062,.0045],8,{tampa:1}),BOR)}
 // ---------- console
 {const con=(x,y,z)=>{let v=rb([x,y-.10*ss(-.1,.46,x),z],[.54,.105,.118],.028);return v};const C=isca(con,[-.58,-.14,-.15],[.58,.24,.15],.015,2400,0),[tp,ld]=racha(C,p=>.085+.10*ss(-.1,.46,p[0])-p[1]);const O=[.19,.395,0];put(poe(ld,O),CO);put(poe(tp,O),{c:'#08080a',r:.30});
  const yT=x=>.395+.105+.10*ss(-.1,.46,x-.19);
  // apoio de braço acolchoado
  const ap=isca((x,y,z)=>{let v=rb([x,y,z],[.175,.036,.105],.030);if(y>0)v+=.006*(1-flu(x+.2,.058))*ss(.095,.075,Math.abs(z));return v},[-.20,-.05,-.13],[.20,.06,.13],.0125,1700,0);put(poe(ap,[-.16,.538,0]),CO);put(poe(caixa([.172,.05,.102],.02,1),[-.16,.49,0]),PT);
  for(const x of[.085,.195]){const A=[...Array(28)].map((_,i)=>[x+cos(i/28*2*PI)*.040,yT(x)+.002,sin(i/28*2*PI)*.040+.050]);put(tubo(A,[.0035,.003],6,{f:1}),ALU);put(poe(torno([[.0385,.001],[.0001,.001]],24),[x,yT(x),.050],[-PI/2,0,0]),{c:'#020203',r:.95})}
  // alavanca, seletor giratório e partida
  put(poe(caixa([.075,.003,.040],.003,1),[.14,yT(.14)+.001,-.052],[0,0,.02]),{c:'#1a1b1f',r:.3,m:.6});put(tubo([[.155,yT(.15),-.052],[.145,yT(.15)+.045,-.052]],[.010,.012],10),ESC);put(poe(bolha([.030,.017,.021],.6,18,10),[.135,yT(.15)+.060,-.052],[0,0,.18]),CO);put(poe(bolha([.018,.004,.013],.7,14,6),[.131,yT(.15)+.0765,-.052],[0,0,.18]),ALU);
  {const x=.315,y=yT(x);put(poe(torno([[.027,0],[.027,.012],[.0245,.0165],[.0001,.0175]],30),[x,y+.002,-.040],[-PI/2,0,0]),ESC);put(poe(torno([[.0295,0],[.0295,.0035],[.027,.0045]],30),[x,y+.001,-.040],[-PI/2,0,0]),ALU);put(poe(torno([[.017,0],[.017,.006],[.0145,.0075],[.0001,.0075]],24),[x+.005,y+.001,.050],[-PI/2,0,0]),{c:'#b3101c',r:.3});put(poe(torno([[.0195,0],[.0195,.0035],[.017,.004]],24),[x+.005,y+.001,.050],[-PI/2,0,0]),ALU)}
  for(let i=0;i<5;i++)put(poe(caixa([.010,.0022,.0125],.002,1),[.425,yT(.425)+.0015,(i-2)*.034],[0,0,.18]),{c:'#24262c',r:.35})}
 // ---------- pedais, piso e tapetes
 for(const[x,z,w]of[[.80,-.30,.022],[.80,-.41,.034]]){put(poe(caixa([.006,.045,w],.004,1),[x,.36,z],[0,0,-.45]),ALU);for(const k of[-.022,0,.022])put(poe(caixa([.0025,.0045,w*.8],.002,1),[x-.0075+k*.43,.36+k,z],[0,0,-.45]),BOR)}put(poe(caixa([.006,.070,.030],.004,1),[.82,.34,-.60],[0,0,-.6]),ALU);
 put(poe(caixa([1.0,.012,.66],.01,1),[-.08,.200,0]),CAR);for(const z of[.37,-.37]){put(poe(caixa([.24,.006,.19],.005,1),[.50,.216,z]),{c:'#0c0c0e',r:.9});const q=[[.27,-.185],[.73,-.185],[.73,.185],[.27,.185]].map(([x,w])=>[x,.2215,z+w]);put(tubo(q,[.0035,.0025],6,{f:1}),CO)}
 // ---------- portas
 const porta=(pn,x0,x1,frente)=>{const c=(x0+x1)/2,z=o.z(c,.62)-.050,L=(x1-x0)/2,P=[c,.625,z],q=(m,k)=>dois(pn,'misto',m,k);
  q(poe(isca((x,y,zz)=>{const t=ss(-L,L,x);return rb([x,y-.150-.010*t,zz-.014],[L*.97,.055,.030],.026)},[-L-.03,.06,-.05],[L+.03,.25,.07],.016,500,0),P),PT);
  q(poe(isca((x,y,zz)=>{let v=rb([x,y-.055,zz-.020],[L*.95,.060,.020],.016);const u=x*cos(.5)+y*sin(.5);return v+.0045*(1-flu(u+1,.052))},[-L-.03,-.03,-.03],[L+.03,.14,.06],.0125,1300,0),P),CO);
  q(poe(isca((x,y,zz)=>{let v=rb([x-.01,y+.012,zz+.004],[L*.82,.024,.044],.020);v=smin(v,rb([x,y+.145,zz-.022],[L*.93,.125,.014],.012),.02);return smax(v,-rb([x-L*.15,y-.014,zz+.004],[L*.20,.012,.022],.008),.006)},[-L-.03,-.30,-.07],[L+.03,.05,.06],.015,1100,0),P),CE);
  {const s=[];for(let i=0;i<=12;i++)s.push([lp(x0+.05,x1-.04,i/12),.7385+.006*i/12,z-.003]);q(tubo(s,[.0032,.0026],6),ALU);dois(pn,'luzI',tubo(s.map(p=>add(p,[0,-.0062,.002])),.0022,5),{c:'#ffffff'})}
  q(poe(torno([[.070,0],[.070,-.006],[.064,-.0085],[.0605,-.006]],30),[x1-.13,.435,z+.006],[0,PI,0]),ALU);q(poe(torno([[.061,-.004],[.0001,-.009]],24),[x1-.13,.435,z+.006],[0,PI,0]),{c:'#1a1b1f',r:.55});
  q(tubo([[x1-.28,.700,z-.006],[x1-.25,.703,z-.030],[x1-.14,.706,z-.030],[x1-.11,.707,z-.006]],[.0075,.0055],8),ALU);for(let i=0;i<(frente?4:1);i++)q(poe(caixa([.014,.0035,.008],.002,1),[c+.06-(i&1)*.040,.6385,z-.010-(i>>1)*.022]),{c:'#26282e',r:.35})};
 porta('pd',...o.portas.pd,1);porta('pt',...o.portas.pt,0);
 // ---------- teto: espelho, quebra-sol, luz de leitura
 put(poe(caixa([.009,.028,.112],.012,2),[.455,1.252,0],[0,.10,.1]),PIA);put(poe(caixa([.001,.0245,.107],.001,1),[.4452,1.251,0],[0,.10,.1]),{c:'#c9d2da',r:.04,m:1});put(tubo([[.462,1.275,0],[.475,1.335,0]],.009,8),PT);
 for(const z of[.36,-.36])put(poe(caixa([.075,.007,.165],.006,1),[.255,1.345,z],[0,0,-.17]),{c:'#8d8a86',r:.9});put(poe(caixa([.060,.010,.060],.008,2),[.235,1.352,0],[0,0,-.17]),PT);b('fixo','luzI',poe(caixa([.010,.0015,.022],.001,1),[.222,1.3405,0],[0,0,-.17]),{c:'#ffffff'});
 // tampão do porta-malas
 put(poe(caixa([.20,.010,.56],.008,1),[-1.60,.975,0]),CAR)}
// luz ambiente por dentro: malha de cubinhos e raios; escurece cantos e debaixo dos bancos
export function sombreia(G,sol,caixaV,h=.016){const[lo,hi]=caixaV,n=[0,1,2].map(i=>Math.ceil((hi[i]-lo[i])/h)),V=new Uint8Array(n[0]*n[1]*n[2]),id=(a,b,c)=>a+n[0]*(b+n[1]*c);for(const g of sol)for(let t=0;t<g.i.length;t+=3){const a=g.p[g.i[t]],b=g.p[g.i[t+1]],c=g.p[g.i[t+2]],e=Math.max(len(sub(b,a)),len(sub(c,a)),len(sub(c,b)));if(e>3)continue;const k=Math.max(1,Math.ceil(e/h*1.5));for(let i=0;i<=k;i++)for(let j=0;j<=k-i;j++){const u=i/k,v=j/k,x=[0,1,2].map(q=>Math.floor((a[q]*(1-u-v)+b[q]*u+c[q]*v-lo[q])/h));if(x.every((q,w)=>q>=0&&q<n[w]))V[id(...x)]=1}}
 const D=[];for(let i=0;i<64;i++){const y=1-(i+.5)/32,r=Math.sqrt(1-y*y),a=i*2.39996;D.push([cos(a)*r,y,sin(a)*r])}
 for(const g of G)for(let i=0;i<g.p.length;i++){const p=g.p[i],N=g.n[i],o=add(p,N,h*2.1);let s=0,w=0;for(const d of D){const c=dot(d,N);if(c<=.08)continue;w+=c;let l=1;for(let t=h;t<.62;t+=h){const x=[0,1,2].map(q=>Math.floor((o[q]+d[q]*t-lo[q])/h));if(x.some((q,k)=>q<0||q>=n[k]))break;if(V[id(...x)]){l=Math.min(1,t/.62)*.75;break}}s+=c*l*(d[1]>-.2?1:.75)}const k=cl(Math.pow(s/w,1.15)*1.18+.05,.10,1);g.c[i]=g.c[i].map(v=>v*k)}}
// quebra arestas longas para a sombra ter onde cair
export function pica(g,mx=.085){for(let r=0;r<4;r++){const mp=new Map(),I=[];let fez=0;const mid=(a,b)=>{const k=a<b?a*1e7+b:b*1e7+a;let q=mp.get(k);if(q==null){q=g.p.length;mp.set(k,q);const me=(x,y)=>x.map((v,i)=>(v+y[i])/2);g.p.push(me(g.p[a],g.p[b]));g.n.push(norm(add(g.n[a],g.n[b])));g.c.push(me(g.c[a],g.c[b]));g.rm.push(g.rm[a]);g.u.push(me(g.u[a],g.u[b]))}return q},L=(a,b)=>len(sub(g.p[a],g.p[b]))>mx;for(let t=0;t<g.i.length;t+=3){const[a,b,c]=[g.i[t],g.i[t+1],g.i[t+2]],s=[L(a,b),L(b,c),L(c,a)],n=s[0]+s[1]+s[2];if(!n){I.push(a,b,c);continue}fez=1;if(n==3){const x=mid(a,b),y=mid(b,c),z=mid(c,a);I.push(a,x,z,x,b,y,z,y,c,x,y,z)}else if(n==1){const k=s.indexOf(true),v=[a,b,c],A=v[k],B=v[(k+1)%3],C=v[(k+2)%3],m=mid(A,B);I.push(A,m,C,m,B,C)}else{const k=s.indexOf(false),v=[a,b,c],A=v[k],B=v[(k+1)%3],C=v[(k+2)%3],x=mid(B,C),y=mid(C,A);I.push(A,B,x,A,x,y,y,x,C)}}g.i=I;if(!fez)break}}
