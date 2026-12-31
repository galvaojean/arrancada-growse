# ================= Crimson (carro-padrão), garagem com luz calculada, portas, modos =================
import re
# ---- leitura de malha: normal fina, cor própria e aspereza por vértice
r("N=new Int8Array(MD.b,o+a.q,n*3),K=new Uint8Array(MD.b,o+a.c,n)","N=a.N!=null?null:new Int8Array(MD.b,o+a.q,n*3),N2=a.N!=null?u16(a.N,n*3):null,K=a.c!=null?new Uint8Array(MD.b,o+a.c,n):null,K5=a.k!=null?new Uint8Array(MD.b,o+a.k,n*5):null")
r("R_=new Float32Array(n*3*w),C=new Uint8Array(n*3*w)","R_=new Float32Array(n*3*w),C=K5?new Uint16Array(n*3*w):new Uint8Array(n*3*w),RM=K5?new Uint8Array(n*2):null")
r("{let p=0;for(let i=0;i<n;i++){const d=Q[i+k*n];p=(p+((d>>1)^-(d&1)))&65535;P[i*3+k]=(a.lo[k]+p*a.s[k])*sc[k];R_[i*3+k]=N[i+k*n]*in_[k]}}","{let p=0,h=0;for(let i=0;i<n;i++){const d=Q[i+k*n];p=(p+((d>>1)^-(d&1)))&65535;P[i*3+k]=(a.lo[k]+p*a.s[k])*sc[k];if(N2){const e=N2[i+k*n];h=(h+((e>>1)^-(e&1)))<<16>>16;R_[i*3+k]=h*in_[k]}else R_[i*3+k]=N[i+k*n]*in_[k]}}")
r("R_[i*3+k]/=l;C[i*3+k]=K[i]}","R_[i*3+k]/=l;C[i*3+k]=K5?unC[K5[i+k*n]]:K?K[i]:255}if(K5){RM[i*2]=K5[i+3*n];RM[i*2+1]=K5[i+4*n]}")
r("function unMD(a,sc,mir=1){","const unC=Uint16Array.from({length:256},(_,i)=>Math.round(Math.pow(i/255,2.4)*65535));\nfunction unMD(a,sc,mir=1,src){if(src){const b=MD.b,o=MD.o;MD.b=src.b;MD.o=src.o;const g=unMD(a,sc,mir);MD.b=b;MD.o=o;return g}")
i=s.index("function unMD(");j=s.index("g.setIndex(new T.BufferAttribute(I,1));return g}",i)
s=s[:j]+"if(RM)g.setAttribute('rm',new T.BufferAttribute(RM,2,true));if(a.g)g.pain=a.g;"+s[j:]
r("function modGeo(c){const d=MD[c.m],sc=c.sc_||[1,1,1],o={};","function modGeo(c){const d=MD[c.m],sc=c.sc_||[1,1,1],o={};if(d.info.hero){for(const k in d.m)o[k]=unMD(d.m[k],sc,0);return o}")
# ---- cadastro
r("{drag:1,ex:[]}));\n// medidas","{drag:1,ex:[]}),\nN('crim','crim','Growse Crimson','Hatch esportivo 2.0 turbo, tração integral',333,1430,6900,7,4,{col:'#50060b',st:'#060607',wh:12,wc:6,cal:'#c4161c',dec:0,iv:'#ff2030',pl:'CRI-2026'},{hero:1,ex:[],pf:.548,pt:.495,tw:.235,tx_:[.30,.62],dk:{pil:{x:-.44,y:1.02,z:-.37}}}));\n// medidas")
s=s.replace("delete q.def;delete q.dk;delete q.decg;DF[id]=d;return q},K_=","delete q.def;if(!o.dk)delete q.dk;delete q.decg;DF[id]=d;return q},K_=")
r("'Perfurada','Pétala']","'Perfurada','Pétala','Crimson 19']")
r("const KIND={esp:['boi'","const KIND={esp:['crim','boi'")
# ---- roda nova
r("const[n,gs]=wheelGeo(k.wh,r),d=new T.Object3D();","if(k.wh==12){const H=RO19(),e=r/.324;for(const[a,m]of[[H.aro,rm],[H.mis,sharedM().uber]]){const q=new T.Mesh(a,m);q.scale.setScalar(e);q.scale.z=e*h/.1175;q.castShadow=true;g.add(q)}}\n const[n,gs]=k.wh==12?[0,[]]:wheelGeo(k.wh,r),d=new T.Object3D();")
r("for(let i=0;i<5;i++){const q=cy(.009,.009,.02,M.chr,h*.62+.008)","for(let i=0;i<(k.wh==12?0:5);i++){const q=cy(.009,.009,.02,M.chr,h*.62+.008)")
r(" cy(.022,.024,.05,k.wh==4?M.chr:M.blk,h*.62+.01);"," if(k.wh!=12)cy(.022,.024,.05,k.wh==4?M.chr:M.blk,h*.62+.01);")
r("const TWC={};function mkWheel(","const R19={};function RO19(){const f=GX.fino?1:0;if(R19[f])return R19[f];const s=f?GX.fino:null,q=(s?s.J:MD).crim.r;return R19[f]={aro:keepG(unMD(q.aro,[1,1,1],0,s)),mis:keepG(unMD(q.mis,[1,1,1],0,s))}}const keepG=g=>{g.keep=1;return g};\nconst TWC={};function mkWheel(")
# ---- materiais do carro-padrão
r("city(SM.glass,'g',1.5);return SM}","""{const ub=SM.uber=new T.MeshStandardMaterial({roughness:1,metalness:1,envMapIntensity:1.05,...v});ub.onBeforeCompile=s=>{s.vertexShader='attribute vec2 rm;varying vec2 vRm;\\n'+s.vertexShader.replace('#include <begin_vertex>','#include <begin_vertex>\\nvRm=rm;');s.fragmentShader='varying vec2 vRm;\\n'+s.fragmentShader.replace('#include <roughnessmap_fragment>','float roughnessFactor=vRm.x;').replace('#include <metalnessmap_fragment>','float metalnessFactor=vRm.y;')};ub.customProgramCacheKey=()=>'uber';const ui=SM.uberI=ub.clone();ui.onBeforeCompile=ub.onBeforeCompile;ui.customProgramCacheKey=ub.customProgramCacheKey;ui.color=new T.Color(1.9,1.9,1.9);ui.envMapIntensity=1.25;SM.disco=new T.MeshStandardMaterial({color:'#64666a',roughness:.34,metalness:1,envMapIntensity:.5,...DS});
 SM.lente=new T.MeshPhysicalMaterial({color:'#dfe7ee',roughness:.02,metalness:0,transparent:true,opacity:.10,clearcoat:1,clearcoatRoughness:0,envMapIntensity:1.2,depthWrite:false});SM.lant=new T.MeshPhysicalMaterial({color:'#8c0206',roughness:.03,metalness:0,transparent:true,opacity:.30,clearcoat:1,clearcoatRoughness:0,envMapIntensity:1.2,depthWrite:false});city(SM.lente,'l',1.1);city(SM.lant,'m',1.1);SM.pisca=new T.MeshStandardMaterial({color:'#2a1002',emissive:'#ff6a08',emissiveIntensity:.12,roughness:.3})}
 city(SM.glass,'g',1.5);return SM}""")
# ---- montagem: usa a malha completa na garagem
r("function mkCar(k,pi){const c=CARS[k.c],G=new T.Group(),B=new T.Group(),S1=sharedM(),g=realGeo(c),own=[];","function mkCar(k,pi,fino){const c=CARS[k.c],G=new T.Group(),B=new T.Group(),S1=sharedM(),hero=c.hero&&MD[c.m].info.hero,fi=hero&&fino&&GX.fino?finoGeo(c):null,g=fi||realGeo(c),own=[];G.fino=!!fi;")
r("if(c.m){const d=MD[c.m],F=lampT(","if(hero){Object.assign(p2,{roughness:.55,metalness:0,clearcoat:1,clearcoatRoughness:.02,specularIntensity:.25,envMapIntensity:.8});pc.envMapIntensity=.85;mt.black=S1.uber;mt.mistoI=mt.mistoM=S1.uberI;mt.head=S1.lente;mt.tail=S1.lant;mt.luzB=O(new T.MeshBasicMaterial({color:new T.Color(k.hl||'#eef4ff').multiplyScalar(6.5)}));tl.color.set('#140101');mt.luzT=tl;mt.luzA=S1.pisca;mt.luzI=O(new T.MeshBasicMaterial({color:new T.Color(k.iv||'#ff2030').multiplyScalar(1.7)}));const pn=G.pnl=painelT();own.push(pn.t);mt.tela=O(new T.MeshBasicMaterial({map:pn.t,color:new T.Color(1.35,1.35,1.35)}))}else if(c.m){const d=MD[c.m],F=lampT(")
r("if(n=='glass')m.renderOrder=2;if(/paint|black|chrome/.test(n))","if(n=='glass'||hero&&/head|tail/.test(n))m.renderOrder=2;if(hero&&/^luz|tela|mistoM/.test(n))m.layers.set(1);if(/paint|black|chrome/.test(n))")
r("const solid=[ms.paint1,ms.paint2,ms.black];if(c.m)for","if(hero)ms.inB=ms.black;if(fi)G.portas=portas(G,B,ms,c);const solid=[ms.paint1,ms.paint2,ms.black];if(c.m)for")
r("const keep=new Set([...Object.values(AS),...Object.values(g)]);","const keep=new Set([...Object.values(AS),...Object.values(g)]);if(G.portas)G.portas.guarda(keep);")
r("showCar=mkCar(cfg(),mePi());showCar.beam.visible=false;","showCar=mkCar(cfg(),mePi(),S.qy==2?0:1);showCar.beam.visible=false;abreUI();")
r("showCar=mkCar(k,p?{n:p.name.slice(0,12),h:p.hm}:und","showCar=mkCar(k,p?{n:p.name.slice(0,12),h:p.hm}:und")
i=s.index("function mkCar(k,pi,fino)")
s=s[:i]+r"""// ---------- carro-padrão: malha completa, tela do painel e peças que abrem
const FG={};function finoGeo(c){if(FG[c.id])return FG[c.id];const s=GX.fino,o={},sc=[1,1,1];for(const k in s.J.crim.m)o[k]=unMD(s.J.crim.m[k],sc,0,s);return FG[c.id]=o}
function painelT(){const w=1024,h=296,cn=document.createElement('canvas');cn.width=w;cn.height=h;const g=cn.getContext('2d'),t=tex(cn);const o={t,des:(rp,v,m,red)=>{g.fillStyle='#050608';g.fillRect(0,0,w,h);const x0=256,y0=158,R0=118;g.lineCap='butt';for(let i=0;i<=40;i++){const a=PI*(.8+1.4*i/40),on=i/40<=rp,z=i/40>.88;g.strokeStyle=on?(z?'#ff3020':'#f4f6fa'):(z?'#4a1410':'#2a2e36');g.lineWidth=5;g.beginPath();g.moveTo(x0+Math.cos(a)*(R0-20),y0+Math.sin(a)*(R0-20));g.lineTo(x0+Math.cos(a)*R0,y0+Math.sin(a)*R0);g.stroke()}g.fillStyle='#fff';g.textAlign='center';g.textBaseline='middle';g.font='900 92px '+FNT;g.fillText(m,x0,y0-6);g.font='800 30px '+FNT;g.fillStyle='#aab2bf';g.fillText(Math.round(v)+' km/h',x0,y0+58);g.font='800 24px '+FNT;g.textAlign='left';g.fillStyle='#ff3a2a';g.fillText('GROWSE',26,36);g.fillStyle='#8790a0';g.fillText('24 °C',430,36);
  g.fillStyle='#0a0c10';g.fillRect(520,0,504,h);g.fillStyle='#141821';for(let i=0;i<3;i++)g.fillRect(540+i*156,196,144,80);g.fillStyle='#dfe4ec';g.font='800 27px '+FNT;g.textAlign='center';['Mapa','Som','Modo'].forEach((q,i)=>g.fillText(q,612+i*156,237));g.fillStyle='#10151f';g.fillRect(540,20,456,160);g.strokeStyle='#2c3a52';g.lineWidth=9;g.beginPath();g.moveTo(560,170);g.lineTo(660,90);g.lineTo(780,110);g.lineTo(990,30);g.moveTo(700,30);g.lineTo(760,176);g.stroke();g.strokeStyle='#ff3a2a';g.lineWidth=7;g.beginPath();g.moveTo(612,128);g.lineTo(660,90);g.lineTo(780,110);g.lineTo(900,65);g.stroke();g.fillStyle='#fff';g.beginPath();g.arc(612,128,10,0,7);g.fill();t.needsUpdate=true}};o.des(.12,0,'P');return o}
function portas(G,B,ms,c){const I=GX.fino.J.crim.info.giro,NM=['pd','pe','pt','pf','capo','tampa'];let P=null,F=null;const o={v:0,alvo:0,
 monta(){P={};F=[];for(const n of NM){const[x,y,z,ax,gr]=I[n],g=new T.Group();g.position.set(x,y,z);g.ax=ax;g.gr=gr*PI/180;B.add(g);P[n]=g}
  for(const n in ms){const m=ms[n],pa=m.geometry.pain;if(!pa||n=='inB')continue;for(const[pn,s,q]of pa){const e=new T.BufferGeometry();for(const a in m.geometry.attributes)e.setAttribute(a,m.geometry.attributes[a]);e.setIndex(m.geometry.index);e.setDrawRange(s,q);e.keep=1;const w=new T.Mesh(e,m.material);w.layers.mask=m.layers.mask;w.renderOrder=m.renderOrder;w.frustumCulled=false;w.castShadow=m.castShadow;w.raycast=()=>{};if(pn=='fixo'){B.add(w);F.push(w)}else{w.position.copy(P[pn].position).negate();P[pn].add(w)}}}},
 mostra(on){if(on&&!P)o.monta();if(!P)return;for(const n in ms)if(n!='inB')ms[n].visible=!on;for(const n in P)P[n].visible=on;F.forEach(m=>m.visible=on);for(const q of B.children)if(q.adesivo)q.visible=!on},
 tick(dt){if(o.v==o.alvo)return;const e=o.v;o.v+=Math.sign(o.alvo-o.v)*Math.min(Math.abs(o.alvo-o.v),dt*.9);if(!e&&o.v)o.mostra(1);if(!P)return;NM.forEach((n,i)=>{const a=cl(o.v*1.75-i*.15,0,1),t=a*a*(3-2*a),g=P[n];if(g.ax==1)g.rotation.y=-g.gr*t;else g.rotation.z=g.gr*t});if(!o.v)o.mostra(0)},
 guarda(k){}};return o}
"""+s[i:]
# adesivos somem quando as portas abrem
r("const put=(gs,m)=>{for(const o of gs){const q=new T.Mesh(o,m);q.renderOrder=1;B.add(q)}}","const put=(gs,m)=>{for(const o of gs){const q=new T.Mesh(o,m);q.renderOrder=1;q.adesivo=1;B.add(q)}}")
# ---- reflexo da sala na lataria e nos vidros
r("const GF=['Sem','Degradê'","const PN={t:{value:null},k:{value:0}};\nconst GF=['Sem','Degradê'")
r("Object.assign(s.uniforms,{cOn:CU.on});s.vertexShader='varyin","Object.assign(s.uniforms,{cOn:CU.on,uPn:PN.t,uPk:PN.k});s.vertexShader='varyin")
r("s.fragmentShader='varying vec3 vCw,vCl;uniform float cOn;","s.fragmentShader='varying vec3 vCw,vCl;uniform float cOn,uPk;uniform sampler2D uPn;")
i=s.index(" if(cOn<-.5){vec3 wn=inverseTransformDirection(geometryNormal");j=s.index(" #include <output_fragment>`)};const pk",i)
s=s[:i]+""" if(cOn<-.5){vec3 wn=inverseTransformDirection(geometryNormal,viewMatrix),wv=normalize(vCw-cameraPosition),rr=normalize(reflect(wv,wn));float fr=.045+.955*pow(1.-clamp(dot(-wv,wn),0.,1.),5.);
  vec3 iv=1./(abs(rr)+1e-4)*sign(rr+1e-5),ta=(vec3(-8.,0.,-5.6)-vCw)*iv,tb=(vec3(8.,4.7,8.5)-vCw)*iv,tm=max(ta,tb);float tt=min(tm.x,min(tm.y,tm.z));vec3 h=vCw+rr*max(tt,0.)-vec3(0.,.95,0.),d=normalize(h);vec2 pu=vec2(.5+atan(d.x,-d.z)*.15915494,.5+asin(clamp(d.y,-1.,1.))*.31830989);float lw=clamp(.5*log2(max(dot(dFdx(d),dFdx(d)),dot(dFdy(d),dFdy(d)))*106000.+1e-6),0.,7.);
  vec3 cl_=textureLod(uPn,pu,lw).rgb*uPk;if(rr.y>.02){float te=(4.225-vCw.y)/rr.y;vec2 hp=vCw.xz+rr.xz*te;float z=hp.y-.2,q=abs(mod(z+.95,1.9)-.95),fw=.012+fwidth(hp.y)*.8,fx=.03+fwidth(hp.x);float ln=(1.-smoothstep(.08-fw*.5,.08+fw,q))*step(abs(z),4.4)*(1.-smoothstep(4.-fx,4.+fx,abs(hp.x)))*(.08/(.08+fw*.55));cl_=mix(cl_,vec3(17.,16.4,15.5)*uPk*.2,ln);}
  outgoingLight+=cl_*fr*${k.toFixed(2)};}
"""+s[j:]
# na garagem o verniz usa só esse reflexo nítido
r("s.fragmentShader='varying vec3 vCw,vCl;uniform float cOn,uPk;","s.fragmentShader=s.fragmentShader.replace('#include <lights_fragment_maps>','#include <lights_fragment_maps>\\n#if defined(USE_CLEARCOAT)&&defined(RE_IndirectSpecular)\\nif(cOn<-.5)clearcoatRadiance=vec3(0.);\\n#endif');s.fragmentShader='varying vec3 vCw,vCl;uniform float cOn,uPk;")
# ---- garagem nova
i=s.index("function buildGarage(){");s=s[:i]+open('/home/claude/m/gar_js.js').read()+s[i:]
i=s.index(" GS.background=new T.Color('#0b0c0f');GS.fog=new T.Fog('#0b0c0f',18,40);");j=s.index("/* ================= SOM")
s=s[:i]+""" GS.background=new T.Color('#050506');GS.fog=new T.Fog('#0b0c0f',18,40);
 // letreiro de neon
 GS.sign=A(new T.PlaneGeometry(5.0,1.09),new T.MeshBasicMaterial({transparent:true,depthWrite:false,fog:false,color:new T.Color(1.55,1.55,1.55),map:tex(cv(1400,306,(g,w,h)=>{g.font='900 250px '+FNT;g.textAlign='center';g.textBaseline='middle';g.lineJoin='round';g.shadowColor='#ff2a10';for(const b of[60,24]){g.shadowBlur=b;g.fillStyle='#ff3a1c';g.fillText('GROWSE MKT',w/2,h/2+10,w-150)}g.shadowBlur=0;g.fillStyle='#ffe9df';g.font='900 244px '+FNT;g.fillText('GROWSE MKT',w/2,h/2+10,w-158)}))}),0,3.30,-5.44);
 // piso e disco só do estúdio de foto
 const fl=A(new T.PlaneGeometry(40,40),mirrorMat(std('#8d8f95',.2,0,{color:'#2a2b2f',envMapIntensity:.6})),0,0,0);fl.isFloor=1;fl.rotation.x=-PI/2;fl.layers.set(1);
 const p=A(new T.CylinderGeometry(2.85,2.85,.03,80),mirrorMat(std('#26272b',.16,.4,{envMapIntensity:.5})),0,-.009,0);p.layers.set(1);p.isFloor=1;const rg=A(new T.TorusGeometry(2.88,.018,6,110),emi('#ffffff',2.2),0,.008,0);rg.rotation.x=PI/2;rg.layers.set(1);rg.isRing=1;for(const o of[fl,p,rg]){o.estudio=1;o.visible=false}
 turn=new T.Group();GS.add(turn);GX.key=new T.DirectionalLight('#fff6ea',.22);GX.key.position.set(1.5,8,2.5);GS.add(GX.key);
 if(!montaGar()){fl.visible=p.visible=true}}

"""+s[j:]
r("function studio(on){const hide=GS.children.filter(o=>!o.isLight&&!o.isFloor&&o!==turn);","function studio(on){for(const o of GS.children)if(o.estudio)o.visible=!!on;const hide=GS.children.filter(o=>!o.isLight&&!o.isFloor&&!o.estudio&&o!==turn);")
# câmera em volta do carro parado, com corte do que fica na frente
r("GS.sign.visible=g||!port;cam.position.set(0,g?1.55:1.7","GS.sign.visible=true;cam.position.set(0,g?1.55:1.7")
r(" cam.updateProjectionMatrix();mFi.uniforms.sp.value=0;mFi.uniforms.nz.value=0;for(const f of showCar.fl)f.visible=ph&&f.nz<0;draw(GS)}"," cam.updateProjectionMatrix();if(!ph)orbita(ry);else GX.cut.value=-1;mFi.uniforms.sp.value=0;mFi.uniforms.nz.value=0;for(const f of showCar.fl)f.visible=ph&&f.nz<0;if(showCar.portas)showCar.portas.tick(dt);draw(GS)}")
r("const fT={p:new T.Vector3(),z:1};function frame(dt){","const EY=new T.Vector3(0,1,0),QY=new T.Quaternion();function orbita(a){turn.rotation.y=0;cam.position.applyAxisAngle(EY,-a);QY.setFromAxisAngle(EY,-a);cam.quaternion.premultiply(QY);const d=Math.hypot(cam.position.x,cam.position.z);GX.cut.value=d>4?d-3.35:-1;if(showCar){const c=showCar.c;GX.car.value.set(c.L/2,c.W,1,0)}}\nconst fT={p:new T.Vector3(),z:1};function frame(dt){")
r("cam.fov=30;cam.position.set(0,1.35,8.2);cam.lookAt(0,.62,0);cam.updateProjectionMatrix();mFi.uniforms.sp.value=0;for(const f of showCar.fl)f.visible=false;draw(GS)}","cam.fov=30;cam.position.set(0,1.45,8.2);cam.lookAt(0,.72,0);cam.updateProjectionMatrix();orbita(ry);mFi.uniforms.sp.value=0;for(const f of showCar.fl)f.visible=false;draw(GS)}")
# sombra própria do piso novo
r("sh.rotation.x=-PI/2;sh.renderOrder=-1;sh.layers.set(1);","sh.rotation.x=-PI/2;sh.renderOrder=-1;sh.layers.set(1);G.sombra=sh;")
r("showCar.beam.visible=false;abreUI();","showCar.beam.visible=false;showCar.sombra.visible=!GX.on;abreUI();")
# ---- carga
r("bk,loadMD()]);","bk,loadMD(),loadGar().catch(e=>console.warn('garagem',e))]);")
r("setQ();setShow();window.__tb=","pegaBin('crimson').then(d=>{GX.fino=d;if(showCar&&showCar.c.hero&&(mode=='gar'||mode=='home'))setShow()}).catch(()=>{});setQ();setShow();window.__tb=")
# ---- portas e vista por dentro
r("""<div class="row" id="gGo">""","""<div class="row" id="gHr" hidden><button id="gAb">Abrir portas</button><button id="gIn">Ver por dentro</button></div><div class="row" id="gGo">""")
r("#gGo button{flex:0 0 auto;","#gHr button{background:#1a1b20e6;min-height:48px;padding:6px 10px}#gHr[hidden]{display:none}#gHr .on{background:#f1ede6;color:#15161a}#gGo button{flex:0 0 auto;")
r("function pickCar(i){","""let aberto=0,cab=0,cA=0,cB=0;function abreUI(){const h=showCar&&showCar.c.hero&&mode!='tvl';$('gHr').hidden=!h;if(!h){aberto=0;cab=0}if(h&&showCar.portas&&aberto){showCar.portas.alvo=1;showCar.portas.v=.999}if(h&&showCar.G9)showCar.G9.visible=!cab;if(showCar&&showCar.D)showCar.D.visible=!cab;if(showCar&&showCar.gls){const q=showCar.gls.material;if(q.op0==null)q.op0=q.opacity;q.opacity=cab?.16:q.op0}$('gAb').textContent=aberto?'Fechar portas':'Abrir portas';$('gAb').classList.toggle('on',!!aberto);$('gIn').textContent=cab?'Ver por fora':'Ver por dentro';$('gIn').classList.toggle('on',!!cab)}
$('gAb').onclick=()=>{if(!showCar||!showCar.portas)return toast('Ainda baixando os detalhes do carro');aberto=aberto?0:1;showCar.portas.alvo=aberto;audio();burst(aberto?420:240,.07,.18);abreUI()};
$('gIn').onclick=()=>{cab=cab?0:1;cA=0;cB=0;abreUI();clack()};
function cabine(){cam.fov=cam.aspect<.9?78:58;cam.near=.05;cam.position.set(-.33,1.09,-.365);const a=cA,b=cB-.16;cam.lookAt(-.33+Math.cos(a)*Math.cos(b),1.09+Math.sin(b),-.365+Math.sin(a)*Math.cos(b));cam.updateProjectionMatrix();cam.updateMatrixWorld();turn.rotation.y=0;GX.cut.value=-1;if(showCar){const c=showCar.c;GX.car.value.set(c.L/2,c.W,1,0)}}
function pickCar(i){cab=0;""")
r("if(!ph)orbita(ry);else GX.cut.value=-1;","if(cab&&mode=='gar'&&hub)cabine();else{if(cam.near<.2){cam.near=.25;cam.updateProjectionMatrix()}if(!ph)orbita(ry);else GX.cut.value=-1}")
r("addEventListener('pointermove',e=>{if(drag!=null&&mode!='race'){const d=e.clientX-drag;drag=e.clientX;","let dgY=0;addEventListener('pointerdown',e=>dgY=e.clientY);addEventListener('pointermove',e=>{if(drag!=null&&mode!='race'){const d=e.clientX-drag;drag=e.clientX;if(cab&&mode=='gar'&&hub){cA=cl(cA-d*.005,-2.4,2.4);cB=cl(cB+(e.clientY-dgY)*.004,-.55,.5);dgY=e.clientY;return}")
r("G.adesivo","G.adesivo",0) if 0 else None
# ---- modos de condução: mudam tração, troca de marcha e temperatura
r("return build(hp,kg,k,u,D,1+.03*(c.gr||0),c.gr||0)}","const b=build(hp,kg,k,u,D,1+.03*(c.gr||0),c.gr||0),m=MODO[c.mo|0];b.mu+=m[2];b.shift+=m[3];b.cool*=m[4];return b}\nconst MODO=[['Esportivo','Equilibrado',0,0,1],['Conforto','Agarra mais, troca devagar',.05,.10,.82],['Corrida','Troca rápida, esquenta mais',0,-.12,1.25],['Solto','Traseira solta, mais fumaça',-.2,-.04,1]];")
r("['Motor',[['pot','Potência'],","['Motor',[['mo','Modo'],['pot','Potência'],")
r(" low:c=>cards('low',"," mo:c=>cards('mo',MODO.map(m=>m[0]+'<small>'+m[1]+'</small>'),c.mo|0),low:c=>cards('low',")
r("nit:[.95],pot:null,","nit:[.95],mo:null,pot:null,")
r("'hl','sm','tw','tr'];\n","'hl','sm','tw','tr','mo'];\n")
r("k.sc=o.sc?1:0;k.tr=o.tr?1:0;","k.sc=o.sc?1:0;k.mo=cl(o.mo|0,0,3);k.tr=o.tr?1:0;")
# quem já jogava vê o carro novo primeiro, uma vez
r("$('load').textContent='Preparando as cenas…';","if(!S.crv){S.crv=1;S.cur=CI('crim');save();setShow()}$('load').textContent='Preparando as cenas…';")
r("window.__g={","window.__g={GX,PN,U,get showCar(){return showCar},abre:v=>{aberto=v;showCar.portas.alvo=v;showCar.portas.v=v?.999:0.001;showCar.portas.mostra(v);showCar.portas.tick(1)},cab:(v,a,b)=>{cab=v;cA=a||0;cB=b||0;abreUI()},ry:v=>{ry=v;rv=0;foc=null},")
# ---- arquivos com nome por conteúdo: página nova nunca pega arquivo velho guardado no celular
r("load('assets/tread.png'","load(AU('tread.png')")
r("fetch('assets/carros.bin')","fetch(AU('carros.bin'))");r("fetch('assets/carros.raw')","fetch(AU('carros.raw'))");r("fetch('assets/pessoas.bin')","fetch(AU('pessoas.bin'))")
r("fetch('assets/'+nm+'.bin')","fetch(AU(nm+'.bin'))");r("fetch('assets/'+nm+'.raw')","fetch(AU(nm+'.raw'))");r("load('assets/'+nm+'.jpg'","load(AU(nm+'.jpg')")
s=s.replace("'assets/car.glb'","AU('car.glb')")
r("const GX={k:","const AU=n=>'assets/'+((window.AH||{})[n]||n);\nconst GX={k:")

# roda escura é tinta preta brilhante, não metal
r("const rm=std(WCOL[k.wc],k.wc==1?.2:.32,k.wc==2?.1:.85,DS);","const rm=k.wh==12&&(k.wc==6||k.wc==0)?std(WCOL[k.wc],.16,.12,DS):std(WCOL[k.wc],k.wc==1?.2:.32,k.wc==2?.1:.85,DS);")

r("w.add(new T.Mesh(AS.w_disc,S1.disc2))","w.add(new T.Mesh(AS.w_disc,hero?S1.disco:S1.disc2))")
r("#tvl[hidden]","#tvl::before{content:'';position:absolute;inset:0;z-index:-1;background:linear-gradient(#040405e6,#04040500 42%,#04040500 60%,#040405cc)}#tvl[hidden]") if s.count("#tvl[hidden]")==1 else print('sem tvl hidden',s.count("#tvl[hidden]"))
r('</style>\n<section id="hud"',"""@media(orientation:landscape){#hud{--lh:min(40vh,150px);--lw:min(24vw,260px);--lg:min(40vh,19vw,220px);--ln:min(33vh,118px)}
#hud.scr #tach,#hud.scr.pad #tach{left:auto!important;right:calc(var(--r) + var(--lw) + 10px);transform:none;bottom:var(--b);width:var(--lg)!important;height:var(--lg)!important}
#hud #bGas{width:var(--lw)!important;height:var(--lh)!important}
#hud.scr .pd,#hud.scr #bDn,#hud #bShift{width:min(17vw,170px)!important;height:min(29vh,120px)!important;bottom:calc(var(--b) + var(--lh) + 10px)!important}
#hud .pd{background:linear-gradient(100deg,#3a3c43d9,#17181cd9 60%)}
#hud.scr #bNos,#hud.scr.pad #bNos{width:var(--ln)!important;height:var(--ln)!important;border-radius:50%!important;bottom:var(--b)!important;font-size:min(8vh,29px)!important}
#hud.scr #oil{left:calc(var(--l) + var(--ln) + 10px)!important;bottom:var(--b)!important}
#hud #bQuit{left:calc(var(--l) + 92px);top:calc(34px + var(--st))}#hud #bCam{right:calc(var(--r) + 92px);top:calc(34px + var(--st))}}
</style>\n<section id="hud\"""")
