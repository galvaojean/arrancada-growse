# ================= CARROS NOVOS: modelos próprios esculpidos (assets/carros.bin) =================
r("/* ================= CARROS REALISTAS =================","""/* ================= CARROS PRÓPRIOS =================
 Desenhos originais do jogo, gerados por tools/carros (nenhum segue modelo de montadora). */
const MD={};
async function loadMD(on){let b;try{const r=await fetch('assets/carros.bin');if(!r.ok||!window.DecompressionStream)throw 0;const u=await r.arrayBuffer(),h=new Uint8Array(u,0,2);b=h[0]==31?await new Response(new Blob([u]).stream().pipeThrough(new DecompressionStream('gzip'))).arrayBuffer():u}catch(e){const r=await fetch('assets/carros.raw');if(!r.ok)throw Error('carros');b=await r.arrayBuffer()}
 const n=new DataView(b).getUint32(0,true),J=JSON.parse(new TextDecoder().decode(new Uint8Array(b,4,n)));MD.b=b;MD.o=4+n;for(const k in J)MD[k]=J[k];on&&on()}
function unMD(a,sc,mir=1){const n=a.n,o=MD.o,u16=(p,l)=>{const s=new Uint8Array(MD.b,o+p,l*2),r=new Uint16Array(l);for(let i=0;i<l;i++)r[i]=s[i]|s[i+l]<<8;return r},Q=u16(a.p,n*3),D=u16(a.i,a.m),N=new Int8Array(MD.b,o+a.q,n*3),K=new Uint8Array(MD.b,o+a.c,n),U=a.u!=null?new Uint8Array(MD.b,o+a.u,n*2):null,w=mir?2:1,P=new Float32Array(n*3*w),R_=new Float32Array(n*3*w),C=new Uint8Array(n*3*w),T_=U?new Float32Array(n*2*w):null,I=new (n*w>65535?Uint32Array:Uint16Array)(a.m*w),in_=[1/sc[0],1/sc[1],1/sc[2]];
 for(let k=0;k<3;k++){let p=0;for(let i=0;i<n;i++){const d=Q[i+k*n];p=(p+((d>>1)^-(d&1)))&65535;P[i*3+k]=(a.lo[k]+p*a.s[k])*sc[k];R_[i*3+k]=N[i+k*n]*in_[k]}}
 for(let i=0;i<n;i++){const l=Math.hypot(R_[i*3],R_[i*3+1],R_[i*3+2])||1;for(let k=0;k<3;k++){R_[i*3+k]/=l;C[i*3+k]=K[i]}if(U){T_[i*2]=U[i]/255;T_[i*2+1]=U[i+n]/255}}
 {let p=0;for(let i=0;i<a.m;i++){const d=D[i];p=(p+((d>>1)^-(d&1)))&65535;I[i]=p}}
 if(mir){for(let i=0;i<n;i++){const j=i+n;for(let k=0;k<3;k++){const g=k==2?-1:1;P[j*3+k]=P[i*3+k]*g;R_[j*3+k]=R_[i*3+k]*g;C[j*3+k]=C[i*3+k]}if(U){T_[j*2]=T_[i*2];T_[j*2+1]=T_[i*2+1]}}for(let i=0;i<a.m;i+=3){I[a.m+i]=I[i]+n;I[a.m+i+1]=I[i+2]+n;I[a.m+i+2]=I[i+1]+n}}
 const g=new T.BufferGeometry();g.setAttribute('position',new T.BufferAttribute(P,3));g.setAttribute('normal',new T.BufferAttribute(R_,3));g.setAttribute('color',new T.BufferAttribute(C,3,true));if(T_)g.setAttribute('uv',new T.BufferAttribute(T_,2));g.setIndex(new T.BufferAttribute(I,1));return g}
// interior: painel, volante, dois bancos na frente, banco de trás. Medidas vêm do molde de cada carro
function interno(I,sc){const O={B:{p:[],n:[],c:[],i:[]},A:{p:[],n:[],c:[],i:[]}},f=(v,p)=>Math.sign(v)*Math.pow(Math.abs(v),p),no=v=>{const l=Math.hypot(...v)||1;return v.map(x=>x/l)},put=(o,p,n,c)=>{o.p.push(p[0]*sc[0],p[1]*sc[1],p[2]*sc[2]);o.n.push(...n);o.c.push(c,c,c);return o.c.length/3-1};
 const sup=(o,c,r,e=.35,rot=0,k=1,N=14,M=8)=>{const b=o.c.length/3,cr=Math.cos(rot),sr=Math.sin(rot);for(let j=0;j<=M;j++)for(let i=0;i<=N;i++){const a=-PI/2+PI*j/M,t=2*PI*i/N,q=[f(Math.cos(a),e)*f(Math.cos(t),e),f(Math.sin(a),e),f(Math.cos(a),e)*f(Math.sin(t),e)],g=[f(Math.cos(a),2-e)*f(Math.cos(t),2-e)/r[0],f(Math.sin(a),2-e)/r[1],f(Math.cos(a),2-e)*f(Math.sin(t),2-e)/r[2]],R1=v=>[v[0]*cr-v[1]*sr,v[0]*sr+v[1]*cr,v[2]],p=R1([q[0]*r[0],q[1]*r[1],q[2]*r[2]]);put(o,[p[0]+c[0],p[1]+c[1],p[2]+c[2]],no(R1(g)),k*lp(.6,1,(q[1]+1)/2))}for(let j=0;j<M;j++)for(let i=0;i<N;i++){const a=b+j*(N+1)+i;o.i.push(a,a+N+1,a+1,a+1,a+N+1,a+N+2)}};
 const{B,A}=O,cx=I.cowl[0],yc=I.yc,xs=I.xs,ys=I.ys,zs=I.zs;sup(B,[cx-.26,yc-.13,0],[.26,.12,I.gw1],.35,0,.9,18);sup(B,[cx-.5,yc-.075,-zs],[.09,.045,.17],.5,0,.8);sup(B,[xs+.42,ys,0],[.36,.12,.07],.4,0,.8);
 {const c=[cx-.62,yc-.10,-zs],N=24,m=6,b=B.c.length/3,R0=.175,r0=.015,tl=.40;for(let i=0;i<=N;i++)for(let j=0;j<=m;j++){const a=i/N*2*PI,q=j/m*2*PI,y=Math.sin(a)*(R0+r0*Math.cos(q)),z=Math.cos(a)*(R0+r0*Math.cos(q)),x=r0*Math.sin(q);put(B,[c[0]+x*Math.cos(tl)+y*Math.sin(tl),c[1]+y*Math.cos(tl)-x*Math.sin(tl),c[2]+z],no([Math.sin(q),Math.sin(a)*Math.cos(q),Math.cos(a)*Math.cos(q)]),1)}for(let i=0;i<N;i++)for(let j=0;j<m;j++){const a=b+i*(m+1)+j;B.i.push(a,a+m+1,a+1,a+1,a+m+1,a+m+2)}sup(B,c,[.03,.05,.05],.7);for(const s of[1,-1])sup(B,[c[0],c[1],c[2]+s*.09],[.01,.016,.08],.7,0,.8,8,4);sup(B,[c[0]+.15,c[1]-.055,c[2]],[.15,.03,.03],.6,-.38,.7,8,4)}
 for(const z of[zs,-zs]){sup(B,[xs+.12,ys,z],[.27,.085,.225],.45,.06,.9);sup(A,[xs+.13,ys+.03,z],[.22,.07,.14],.5,.06,.9);sup(B,[xs-.17,ys+.31,z],[.075,.32,.225],.45,.24,.9);sup(A,[xs-.145,ys+.3,z],[.07,.27,.135],.5,.24,.95);sup(B,[xs-.27,ys+.7,z],[.045,.085,.12],.6,.2,.9)}
 if(!I.dois){const xr=xs-I.dr;sup(B,[xr+.1,ys+.02,0],[.27,.09,.58],.35,.05,.8,18);sup(B,[xr-.2,ys+.3,0],[.075,.3,.58],.35,.3,.8,18)}
 // forro das portas e assoalho: fecham o carro por dentro
 for(const e of[1,-1]){const z=e*(I.gw1+.03),a=put(B,[cx-.1,I.ride+.12,z],[0,0,-e],.5),b=put(B,[cx-.1,I.yb+.0,z],[0,0,-e],.8),c=put(B,[I.dois?xs-.45:xs-I.dr-.35,I.yb+.0,z],[0,0,-e],.7),d=put(B,[I.dois?xs-.45:xs-I.dr-.35,I.ride+.12,z],[0,0,-e],.4);B.i.push(a,b,c,a,c,d)}{const x0=cx-.05,x1=I.dois?xs-.45:xs-I.dr-.4,y=I.ride+.10,w=I.gw1+.04,a=put(B,[x0,y,-w],[0,1,0],.3),b=put(B,[x0,y,w],[0,1,0],.3),c=put(B,[x1,y,w],[0,1,0],.3),d=put(B,[x1,y,-w],[0,1,0],.3);B.i.push(a,b,c,a,c,d)}
 const G=o=>{const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(o.p,3));g.setAttribute('normal',new T.Float32BufferAttribute(o.n,3));g.setAttribute('color',new T.Float32BufferAttribute(o.c,3));g.setIndex(o.i);return g};return{inB:G(B),inA:G(A)}}
function modGeo(c){const d=MD[c.m],sc=c.sc_||[1,1,1],o={};for(const k in d.m)o[k]=unMD(d.m[k],sc);if(o.grille){const p=o.grille.attributes.position,u=new Float32Array(p.count*2);for(let i=0;i<p.count;i++){u[i*2]=p.getZ(i)*6;u[i*2+1]=p.getY(i)*6}o.grille.setAttribute('uv',new T.BufferAttribute(u,2))}
 return Object.assign(o,interno(d.info,sc))}
// faróis, lanternas e grades: desenhados por estilo, com mapa de luz próprio
const LX={};function lampT(st,tail){const key=st+(tail?'t':'f');if(LX[key])return LX[key];const n=st=='red'?(tail?3:2):1,W_=n>1?256:512,H_=256;
 const D=e=>cv(W_*n,H_,g=>{for(let q=0;q<n;q++){g.save();g.translate(q*W_,0);g.beginPath();g.rect(0,0,W_,H_);g.clip();const w=W_,h=H_,F=(c,x,y,a,b)=>{g.fillStyle=c;g.fillRect(x*w,y*h,a*w,b*h)},cr=(x,y,r,...k)=>{const q=g.createRadialGradient(x*w,y*h,0,x*w,y*h,r*h);k.forEach((c,i)=>q.addColorStop(i/(k.length-1),c));g.fillStyle=q;g.beginPath();g.arc(x*w,y*h,r*h,0,7);g.fill()},ln=(c,l,...p)=>{g.strokeStyle=c;g.lineWidth=l;g.lineJoin='round';g.lineCap='round';g.beginPath();p.forEach((a,i)=>i?g.lineTo(a[0]*w,a[1]*h):g.moveTo(a[0]*w,a[1]*h));g.stroke()},vl=(c,s,l)=>{for(let x=0;x<w;x+=s){g.fillStyle=c;g.fillRect(x,0,l,h)}},gr=(a,b)=>{const q=g.createLinearGradient(0,0,0,h);q.addColorStop(0,a);q.addColorStop(1,b);g.fillStyle=q;g.fillRect(0,0,w,h)};
  if(e){g.fillStyle='#000';g.fillRect(0,0,w,h)}
  if(!tail){
   if(st=='oval'){if(!e){gr('#eef2f5','#8f989f');vl('#ffffff30',9,3);F('#e8912a',.80,.0,.2,1);vl('#0000000c',18,2);cr(.30,.55,.40,'#ffffff','#dfe6ea','#69727a');cr(.62,.5,.30,'#ffffff','#cfd6db','#5b636b')}else{cr(.30,.55,.36,'#fff','#ddd','#000')}}
   else if(st=='quad'||st=='quad2'){if(!e){gr('#f4f7f9','#aab2b8');vl('#8d969d55',14,3);if(st=='quad')F('#e8842a',.76,0,.24,1);else F('#e8842a',0,.78,1,.22);cr(.36,.45,.42,'#ffffffcc','#ffffff55','#ffffff00');g.strokeStyle='#2a2d31';g.lineWidth=10;g.strokeRect(0,0,w,h)}else cr(.36,.45,.42,'#fff','#888','#000')}
   else if(st=='red'){if(!e){F('#15171a',0,0,1,1);cr(.5,.5,.49,'#ffffff','#e9eef1','#b7c0c7','#6d757c');g.save();g.beginPath();g.arc(w/2,h/2,h*.47,0,7);g.clip();vl('#7d868d40',12,2);g.restore();g.strokeStyle='#f4f6f8';g.lineWidth=12;g.beginPath();g.arc(w/2,h/2,h*.475,0,7);g.stroke()}else cr(.5,.5,.40,'#fff','#ddd','#000')}
   else if(st=='mus'){if(!e){F('#0c0d10',0,0,1,1);cr(.5,.5,.44,'#ffffff','#dfe5e9','#8a939a','#3a4046');g.strokeStyle='#dfe5ea';g.lineWidth=9;g.beginPath();g.arc(w/2,h/2,h*.44,0,7);g.stroke()}else{cr(.5,.5,.30,'#fff','#bbb','#000');g.strokeStyle='#fff';g.lineWidth=12;g.beginPath();g.arc(w/2,h/2,h*.42,0,7);g.stroke()}}
   else{if(!e){gr('#1b1f24','#07080a');vl('#ffffff08',7,2);for(const x of st=='led3'?[.2,.38,.56,.74]:st=='led2'?[.42]:[.30,.60]){const R=st=='led3'?.24:.30;cr(x,.45,R,'#f4faff','#9fb4c8','#2a323b','#0a0b0d')}}else for(const x of st=='led3'?[.2,.38,.56,.74]:st=='led2'?[.42]:[.30,.60])cr(x,.45,st=='led3'?.16:.2,'#cfe2ff','#456','#000');
    const c='#fff',L=st=='led3'?20:22;if(st=='led1')ln(c,L,[.04,.90],[.90,.90],[.95,.30]);if(st=='led2')ln(c,L,[.05,.14],[.80,.14],[.94,.62]);if(st=='led3')ln(c,L,[.03,.90],[.97,.90]);if(st=='led4')ln(c,L,[.10,.12],[.92,.12],[.92,.88],[.10,.88],[.10,.12])}
  }else{const R='#b3080c',R2='#5e0306',Y='#e87a1a',Wt='#e9e6e2';
   if(st=='red'){if(!e){F('#101114',0,0,1,1);cr(.5,.5,.48,'#ff5a50','#c20d10','#7a0408');g.strokeStyle='#e4e7ea';g.lineWidth=12;g.beginPath();g.arc(w/2,h/2,h*.47,0,7);g.stroke()}else cr(.5,.5,.42,'#ff5040','#c01010','#200')}
   else if(st=='alta'){if(!e){gr(R,R);F(Y,0,.02,1,.22);F(Wt,0,.62,1,.14);vl('#00000018',10,2);g.strokeStyle='#30040699';g.lineWidth=8;g.strokeRect(0,0,w,h)}else{F('#e01010',0,.28,1,.32);F('#900808',0,.78,1,.2)}}
   else if(st=='rubi'){if(!e){gr('#c70f12',R2);F(Wt,.06,.55,.26,.34);F('#d8161a',.36,.12,.58,.76);vl('#00000018',9,2)}else{F('#f01414',.36,.14,.58,.72);F('#700606',0,0,.3,.5)}}
   else if(st=='bloco'||st=='blocov'){const v=st=='blocov';if(!e){if(v){F(Y,0,0,1,.26);F(R,0,.26,1,.5);F(Wt,0,.76,1,.24)}else{F(Wt,0,0,.26,1);F(R,.26,0,.44,1);F(Y,.70,0,.30,1)}for(let y=0;y<h;y+=14){g.fillStyle='#00000022';g.fillRect(0,y,w,3)}g.strokeStyle='#141416';g.lineWidth=10;g.strokeRect(0,0,w,h)}else v?F('#e01212',0,.28,1,.46):F('#e01212',.27,0,.42,1)}
   else if(st=='barras'){if(!e){gr('#8d070a','#420204');for(const x of[.03,.355,.68])F('#d01216',x,.12,.28,.76);vl('#00000020',9,2)}else for(const x of[.03,.355,.68])F('#ff1a14',x,.16,.28,.68)}
   else if(st=='fita'){if(!e){gr('#7a0609','#2c0203');F('#ff3a30',0,.30,1,.40)}else{F('#ff2018',0,.30,1,.40);vl('#00000055',16,3)}}
   else{if(!e){gr('#4a0406','#1c0102');ln('#ff4a3e',26,[.04,.24],[.92,.24],[.96,.76]);ln('#c01014',18,[.06,.74],[.80,.74])}else{ln('#ff2a20',26,[.04,.24],[.92,.24],[.96,.76]);ln('#b00c0c',18,[.06,.74],[.80,.74])}}}
  g.restore()}});
 return LX[key]={m:tex(D(0)),e:tex(D(1))}}
const GRX={};function gradeT(k){if(GRX[k])return GRX[k];const t=tex(cv(256,256,g=>{g.fillStyle='#050506';g.fillRect(0,0,256,256);if(k=='fio'){for(let y=0;y<256;y+=51.2){const q=g.createLinearGradient(0,y,0,y+30);q.addColorStop(0,'#5b6067');q.addColorStop(1,'#15171a');g.fillStyle=q;g.fillRect(0,y,256,26)}}else{g.strokeStyle='#3d4147';g.lineWidth=7;const a=256/6;for(let y=-1;y<8;y++)for(let x=-1;x<8;x++){const X=x*a+(y&1?a/2:0),Y=y*a*.866*1.0;g.beginPath();for(let i=0;i<6;i++){const t=PI/6+i*PI/3;g.lineTo(X+Math.cos(t)*a*.5,Y+Math.sin(t)*a*.5)}g.closePath();g.stroke()}}}));t.wrapS=t.wrapT=T.RepeatWrapping;return GRX[k]=t}
/* ================= CARROS REALISTAS =================""")
r("function realGeo(c){if(RG[c.id])return RG[c.id];","function realGeo(c){if(RG[c.id])return RG[c.id];if(c.m)return RG[c.id]=modGeo(c);")
r("function parkGeo(c){","function parkGeo(c){if(c.m){const o=new T.BufferGeometry(),p=[],n=[],a=[],ix=[];let b=0;MD[c.m].lo.forEach((d,i)=>{const g=unMD(d,c.sc_||[1,1,1]),s=ix.length,c3=g.attributes.color.array;p.push(...g.attributes.position.array);n.push(...g.attributes.normal.array);for(const v of c3)a.push(v/255);for(const q of g.index.array)ix.push(q+b);b+=g.attributes.position.count;o.addGroup(s,ix.length-s,[0,2,3][i])});o.setAttribute('position',new T.Float32BufferAttribute(p,3));o.setAttribute('normal',new T.Float32BufferAttribute(n,3));o.setAttribute('color',new T.Float32BufferAttribute(a,3));o.setIndex(ix);return o}")

# ---- montagem ----
r("if(c.pop){mt.head=pc;mt.tail=pc;mt.signal=pc}","if(c.m){const d=MD[c.m],F=lampT(c.fa||d.f),L=lampT(c.la||d.t,1);mt.head=O(new T.MeshPhysicalMaterial({map:F.m,emissive:new T.Color(k.hl||'#fff4e2'),emissiveMap:F.e,emissiveIntensity:1.7,roughness:.06,metalness:.35,clearcoat:1,clearcoatRoughness:.02,envMapIntensity:1.5,vertexColors:false,...DS}));mt.tail=O(new T.MeshPhysicalMaterial({map:L.m,emissive:new T.Color('#ff2016'),emissiveMap:L.e,emissiveIntensity:1.6,roughness:.08,metalness:.1,clearcoat:1,clearcoatRoughness:.02,envMapIntensity:1.3,...DS}));G.tl=mt.tail;mt.grille=/^(oval|quad|red)/.test(d.f)?S1.grade1:S1.grade2}else if(c.pop){mt.head=pc;mt.tail=pc;mt.signal=pc}")
r("for(const n of REAL){if(n=='head'&&c.rnd)continue;","for(const n of c.m?Object.keys(g):REAL){if(n=='head'&&c.rnd)continue;")
r("if(/paint|black/.test(n))m.castShadow=true;if(/^in|wiper|dash|mirror|signal/.test(n))m.layers.set(1);","if(/paint|black|chrome/.test(n))m.castShadow=true;if(/paint|glass/.test(n))m.receiveShadow=!!c.m;if(/^in|wiper|dash|mirror|signal|friso|grille/.test(n))m.layers.set(1);")
r("const solid=[ms.paint1,ms.paint2,ms.black];","const solid=[ms.paint1,ms.paint2,ms.black];if(c.m)for(const q of['grille','chrome','head','tail'])if(ms[q])solid.push(ms[q]);")
r("Object.assign(SM,{ok:1,","Object.assign(SM,{ok:1,grade1:new T.MeshStandardMaterial({map:gradeT('fio'),roughness:.35,metalness:.6,...v}),grade2:new T.MeshStandardMaterial({map:gradeT('colmeia'),roughness:.4,metalness:.5,...v}),chrome:new T.MeshStandardMaterial({color:'#e8ebee',roughness:.08,metalness:1,envMapIntensity:1.4,...v}),friso:new T.MeshBasicMaterial({color:'#050506',transparent:true,opacity:.82,depthWrite:false,polygonOffset:true,polygonOffsetFactor:-2,polygonOffsetUnits:-4,side:T.DoubleSide}),")
r("st.position.set(x,c.R,s*c.W/1.12*.985)","st.position.set(x,c.R,s*(c.m?c.W-.128*q-.012:c.W/1.12*.985))")
r("for(const e of[1,-1]){const y=e>0?.36:.5,","for(const e of[1,-1]){const y=e>0?(c.pf||.36):(c.pt||.5),")
r("return{x,y:y-.19,z}","if(c.m){const I=MD[c.m].info,s=c.sc_||[1,1,1],X=(I.xs-.13)*s[0],Z=-I.zs*s[2],q=hit(all,V(X,4,Z),V(0,-1,0));return{x:X,y:Math.min((q?q.point.y:1.4)-.185,(I.ys+.76)*s[1]),z:Z}}return{x,y:y-.19,z}")

# ---- lista nova ----
i=s.index("const COLORS=['#5d6b76'")
s=s[:i]+"""// A garagem de verdade começa aqui: a lista antiga fica só para reaproveitar o que o jogador já tinha salvo
const OLDID=CARS.map(c=>c.id),OLDC=Object.fromEntries(CARS.map(c=>[c.id,c]));
const DF={};{const N=(id,m,name,tag,hp,kg,red,gears,cyl,d,o={})=>{const b=OLDC.fag,q={...b,id,m,name,tag,hp,kg,red,gears,cyl,rnd:0,pop:0,two:0,scoop:0,gh:0,rl:0,nl:0,vt:0,un:0,tum:0,lift:0,ex:cyl<0?[]:[.34],...o};delete q.def;delete q.dk;delete q.decg;DF[id]=d;return q},K_=(id,o,d)=>{const q={...OLDC.fag,L:4.38,W:1.12,R:.384,wf:.784,wr:.1452,gh:0,rl:0,nl:0,vt:0,un:0,tum:0,lift:0,pop:0,id,...o};delete q.def;delete q.dk;delete q.decg;DF[id]=d;return q};
CARS.length=0;CARS.push(
N('boi','hipr','Boitatá W16 Quadriturbo','Hipercarro bicolor, o mais forte da garagem',1600,1980,7100,7,16,{col:'#1450b4',st:'#0b0b0d',wh:10,wc:6,low:1},{ex:[.12,0,-.12],pt:.60}),
N('cas','supr','Cascavel V10','Supercarro de motor central, grita até 9.000',860,1430,9000,6,10,{col:'#c4161c',st:'#0b0b0d',wh:5,wc:6,low:1},{ex:[.16,-.16],pt:.40}),
N('gt','gtm','Falena GT Turbo','Gran turismo de frente longa, V8 biturbo',640,1580,7600,7,8,{col:'#5b8fb8',wh:7,wc:0,low:1},{ex:[.5,.4,-.4,-.5]}),
N('gaviao','supr','Gavião GT Pista','Boxer aspirado, asa alta de corrida',560,1290,9200,6,6,{col:'#f26a1b',st:'#0b0b0d',wh:8,wc:3,kit:1,low:1,sp:3,nm:'8',pl:'GAV-0008'},{sc_:[.985,1.03,.985],fa:'led1',la:'fita',ex:[.12,-.12],pt:.40}),
N('lobo','sport','Lobo-guará 6 Biturbo','Sedã esportivo, 6 cilindros em linha',560,1680,7300,6,6,{col:'#17181c',wh:7,wc:0,cal:'#1d4fc0',low:1},{ex:[.52,.42,-.42,-.52]}),
N('onca','wagon','Onça Perua V8','Leva a família e o troféu',650,2040,6800,7,8,{col:'#5a5f66',wh:5,wc:0,cal:'#c4161c',low:1,tint:1},{ex:[.55,-.55]}),
N('kat','cupm','Raijin R6','Cupê turbo, 6 em linha',470,1430,7800,6,6,{col:'#7fb82a',st:'#0b0b0d',wh:8,wc:0,sp:1,low:1},{ex:[.5,-.5]}),
N('trov','cupm','Trovão V8','Cupê largo, V8, muito torque',520,1680,6800,6,8,{col:'#c4161c',wh:0,wc:0,low:1},{sc_:[1.035,1.03,1.03],fa:'led4',la:'fita',ex:[.55,.45,-.45,-.55]}),
N('uru','suvs','Urubu V8 Biturbo','SUV esportivo, alto e bruto',650,2100,6800,7,8,{col:'#d9a514',st:'#0b0b0d',wh:8,wc:0},{ex:[.58,.48,-.48,-.58],pf:.42,pt:.66}),
N('jag','suvs','Jaguatirica V12','SUV cupê de luxo, som de V12',725,2030,8200,7,6,{col:'#7a0d10',wh:3,wc:1,low:1},{sc_:[1.02,.955,1],fa:'led2',la:'led',ex:[.62,.52,-.52,-.62],pf:.42,pt:.66}),
N('vaga','eletrico','Vaga-lume E4','Elétrico silencioso, torque na hora',760,2080,6400,4,-1,{col:'#e9eef2',st:'#0b0b0d',wh:9,wc:1}),
N('saci','gtm','Saci Rotativo Turbo','Leve, ronco picotado, espirro alto',780,1170,9500,5,6,{col:'#7a3fb0',st:'#0b0b0d',wh:4,wc:3,sp:2,low:1},{sc_:[.955,1.0,.965],fa:'led3',la:'fita',ex:[.45]}),
K_('fag',{name:'Fagulha V12',tag:'Supercarro conceito, muito giro',hp:660,kg:1470,red:8600,gears:6,cyl:6,two:1,ex:[.12,-.12]},{col:'#c9d2d6',wh:0,wc:0}),
N('jstyle','jota','J Style','O carro do Jean: quadradinho, turbo e teto aberto',265,1150,7000,5,4,{col:'#f3b400',wh:8,wc:0,low:1,tr:1,pl:'JSTYLE'}),
N('formiga','hatch','Formiga 1.0','Popular do dia a dia, firma no batente',105,880,6500,5,4,{col:'#c4161c',wh:7,wc:1}),
N('caixa','caixa','Tijolinho 1.6','Quadradinho, leve e barato de preparar',140,840,6600,4,4,{col:'#e9e6df',wh:4,wc:1}),
N('marmita','seda','Marmita 1.6 Sedã','Família de dia, racha de noite',138,1040,6300,5,4,{col:'#8c9196',wh:1,wc:1}),
N('perua','perua','Perua Rodoviária 1.8','Porta-malas cheio de som',155,1080,6000,5,4,{col:'#0c5c8a',wh:4,wc:1}),
N('jipinho','suv','Jipinho 1.4 Turbo','Aventureiro de shopping',178,1240,6000,5,4,{col:'#c9571a',wh:6,wc:6}),
N('mula','picape','Mula 3.0 Turbo Diesel','Picape de trabalho que anda muito',290,1950,4800,6,4,{col:'#f2f2ee',wh:6,wc:1},{ex:[.6]}),
N('pipoca','hatch','Pipoca 1K','Popular lendário de mil cavalos',1000,900,8800,5,4,{col:'#f3b400',wh:2,wc:1,pl:'PIP-1000',nc:'#ff7a1c'},{drag:1,ex:[]}),
N('caia','caixa','Tijolinho Arrancada','Quadrado, turbo de caminhão',720,820,8200,5,4,{col:'#f2f2ee',wh:4,wc:1,st:'#c4161c',gf:3,gc:'#c4161c'},{drag:1,ex:[]}),
N('trva','cupm','Trovão Arrancada','V8 de pista, só anda em linha reta',1480,1390,7200,4,8,{col:'#17181c',wh:4,wc:1,gf:1,gc:'#f26a1b'},{drag:1,ex:[]}),
N('mulaa','picape','Mula Arrancada','Picape diesel que levanta fumaça preta',1350,1720,5600,5,4,{col:'#c4161c',wh:4,wc:1,sm:'#26282c'},{drag:1,ex:[]}));
// medidas saem do próprio molde
for(const c of CARS)if(c.m)c.med=()=>{const I=MD[c.m].info,s=c.sc_||[1,1,1];c.L=I.L*s[0];c.W=I.hw*s[2];c.R=I.R*s[1];c.wf=I.xf/I.L+.5;c.wr=I.xr/I.L+.5;c.ft=()=>I.H*s[1]-.32;c.med=0}}
const CI=id=>CARS.findIndex(c=>c.id==id),V10='formiga,caixa,marmita,perua,jipinho,mula,jstyle,vovo,trov,kat,gt,lobo,onca,vaga,uru,jag,gaviao,saci,fag,cas,boi,pipoca,caia,trva,vova,mulaa'.split(',');
"""+s[i:]
r("const defCfg=i=>","const defCfg=i=>({...def0(3),c:i,pl:'GRW-'+(1000+i*173),cal:'#f3c400',dec:1,kit:CARS[i].drag?3:0,tg:CARS[i].drag?1:0,...DF[CARS[i].id]});\nconst defOld=i=>")
r("if(o&&o.cars){for(let i=o.cars.length","""if(o&&o.cars&&String(o.ids)!=String(CARS.map(c=>c.id))){const from=o.ids||(o.v10?V10:OLDID),G=o.cars,V9=!o.ids&&!o.v10;let dev=0;const cs=(k,l)=>{let t=0;for(let i=0;i<l;i++)t+=costOf(k,i);return t};o.cars=CARS.map((c,i)=>{const g=G[from.indexOf(c.id)],d=defCfg(i);if(!g)return d;const nv=/^(boi|cas|gt|gaviao|kat|trov|saci|trva)$/.test(c.id)&&!o.ids;return nv||V9&&c.m?{...d,up:g.up||d.up,nick:g.nick||'',pl:g.pl||d.pl,...(nv?{}:{col:g.col})}:{...d,...g,c:i}});G.forEach((g,j)=>{if(g&&g.up&&CI(from[j])<0)for(const k in g.up)dev+=cs(k,g.up[k]|0)});o.cash=(o.cash|0)+Math.round(dev);const u=CI(from[o.cur|0]);o.cur=u<0?2:u}if(o&&o.cars){for(let i=o.cars.length""")
r("const save=()=>{try{","const save=()=>{S.ids=CARS.map(c=>c.id);try{")
r("let S={cash:5000,","let S={cash:5000,")
# rivais, categorias e carros parados
cut("const BOSS=[","const NAMES","const BOSS=[['Tonho Graxa','formiga','Rei da vila'],['Bia Turbina','caixa','Nunca chega atrasada'],['Seu Ademar','perua','Corre desde 1978'],['Nando 402','jstyle','Só anda de tanque cheio'],['Carol Pista','kat','Troca de olhos fechados'],['Duda Giro','lobo','Dona da avenida'],['Zé do Torque','trov','O chão treme'],['A Mariposa','gt','Ninguém viu a placa']].map(b=>[b[0],CI(b[1]),b[2]]);\n")
cut("const KIND={","const TABS=","const KIND={esp:['boi','cas','gt','gaviao','lobo','onca','kat','trov','vaga','saci','fag'],pop:['jstyle','formiga','caixa','marmita','perua','jipinho','mula'],suv:['uru','jag','jipinho','mula'],arr:['pipoca','caia','trva','mulaa']};\n")
r("['suv','SUV'],['arr','Arrancada']","['suv','SUV e picape'],['arr','Arrancada']");r("['todos','Todos'],['pop','Populares'],['esp','Esportivos']","['todos','Todos'],['esp','Esportivos'],['pop','Dia a dia']")
r("[[8,-9,'#8e0f14'],[2,-1.5,'#e8e4da'],[12,6.5,'#f3b400'],[20,14,'#1450b4'],[6,22,'#101114'],[4,30,'#0c7a5b'],[13,38,'#7a3fb0'],[7,47,'#c4571a']]","[[6,-9,'#8e0f14'],[2,-1.5,'#e8e4da'],[1,6.5,'#f3b400'],[4,14,'#1450b4'],[8,22,'#101114'],[5,30,'#0c7a5b'],[11,38,'#7a3fb0'],[19,47,'#c4571a']]")
r("CARS[21],q=new T.Group()","CARS[4],q=new T.Group()")
r("[[8,-7.9,-3.4,PI/2,'#8e0f14'],[20,7.9,-3.4,PI/2+.05,'#e9e6df'],[12,-8.6,2.6,.5,'#23262b'],[6,8.6,2.6,PI-.5,'#1b3f8a']]","[[1,-7.9,-3.4,PI/2,'#8e0f14'],[5,7.9,-3.4,PI/2+.05,'#c9cdd2'],[2,-8.6,2.6,.5,'#23262b'],[4,8.6,2.6,PI-.5,'#1b3f8a']]")
r("const A={...defCfg(8),","const A={...defCfg(8),");r("B={...defCfg(25),","B={...defCfg(CI('pipoca')),")
r("await Promise.all([new Promise(o=>new T.TextureLoader()","await Promise.all([new Promise(o=>new T.TextureLoader()")
r(",bk])",",bk,loadMD()]);for(const c of CARS)c.med&&c.med()")
r("of 1,4 MB","of 1,4 MB") if "of 1,4 MB" in s else None
# sons dos novos
r("const PROF={","const PROF={mula:{n:4,f:62,u:1.3,d:2.6,k:.8,tb:3,ht:.7},mulaa:{n:4,f:56,u:1.6,d:3,k:.75,tb:3,ht:.6,pop:1},vovo:{n:6,f:84,u:.9,d:1.9},vova:{n:6,f:78,u:1.2,d:2.7,tb:3,ht:.75,pop:1},")
r("Carros: modelo base <a","Carros: desenhos próprios do jogo; supercarros e rodas a partir do <a")
for a,b in(('20','16'),('22','14'),('9','18'),('21','15')):r("mk("+a+",'#","mk(§"+b+",'#")
s=s.replace("mk(§","mk(")

r("cash:5000,cur:0,","cash:5000,cur:2,")
r("side_('a',xm,c.R*1.42,1.15,.225)","side_('a',xm+(c.tx_?c.tx_[0]:0),c.R*1.42,1.15*(c.tx_?c.tx_[1]:1),.225*(c.tx_?c.tx_[1]:1))")
r("side_('n',xm-(k.dec?.42:0),c.R*1.42,.4,.4)","side_('n',xm-(k.dec?(c.tx_?.12:.42):0),c.R*1.42,.4*(c.tx_?.8:1),.4*(c.tx_?.8:1))")
r("side_('b',xm+.27,c.R*1.42,.86,.17)","side_('b',xm+(c.tx_?.42:.27),c.R*1.42,c.tx_?.62:.86,c.tx_?.125:.17)")
r("{ex:[.12,0,-.12],pt:.60}","{ex:[.12,0,-.12],pt:.60,pf:.22,tx_:[.30,.62]}")
r("{ex:[.16,-.16],pt:.40}","{ex:[.16,-.16],pt:.40,pf:.24,tx_:[.26,.68]}")
r("ex:[.12,-.12],pt:.40}","ex:[.12,-.12],pt:.40,pf:.24,tx_:[.26,.68]}")
