# ===== 31/12 noite: largada sem sair de 2a, corrida mais longa, vácuo forte, volante leve, chegada com torcida, imagem limpa =====
import re as _re
# --- largada e trocas: marcha só sobe quando a roda já acompanha
r("function shift(p){if(p.dead||p.g>=p.s.n||p.cut>.02)return null;let q;","function shift(p){if(p.dead||p.g>=p.s.n||p.cut>.02)return null;let q;if(p.g&&p.v/p.s.vg[p.g-1]<.7)return'Segure a '+p.g+'ª';")
r("function clutchIn(p){if(p.dead||p.g>=p.s.n||p.cut>.03||p.clu)return;","function clutchIn(p){if(p.dead||p.g>=p.s.n||p.cut>.03||p.clu||p.g&&p.v/p.s.vg[p.g-1]<.7)return;")
r("else if(p.r>.8){q='Patinou';p.grip=.55;p.gripT=1.3}else{q=p.r<.42?'Giro baixo':'Boa largada';p.grip=p.r<.42?.6:.88;p.gripT=.9}","else if(p.r>.8){q='Patinou';p.grip=.76;p.gripT=.8}else{q=p.r<.42?'Giro baixo':'Boa largada';p.grip=p.r<.42?.82:.95;p.gripT=.6}")
r("cl(r<.9?1-1.55*(r-.9)**2","cl(r<.9?1-1.2*(r-.9)**2")
r("if(p.r>=ZG){p.boost=p.r>ZR?1.2:p.r>=ZO?1:.8;p.perf++;","if(p.r>=ZG){p.boost=p.r>ZR?1.2:p.r>=ZO?1:.8;p.perf++;if((p.sq=(p.sq||0)+1)>=3){p.sq=0;p.gn=1;if(p.nosOn&&p.nos<=0){p.nos=p.s.nos;p.nosOn=0}else p.ch=Math.min(2,p.ch+1)}")
r("if(race.t<race.green){if(race.green-race.t>2.4)return;","if(race.t<race.green){if(race.green-race.t>1.2){say('Espere o verde','#ffcf5c');return}")
r(" const q=shift(p);if(q)shiftFx(p,q)}\nfunction doDown"," const q=shift(p);if(q&&q[0]=='S'){say(q,'#ffcf5c');buzz(12);return}if(q)shiftFx(p,q);if(p.gn){p.gn=0;$('hint').textContent='3 trocas no ponto: +1 carga de nitro';setTimeout(()=>{if(race&&race.me==p)$('hint').textContent=''},1900)}}\nfunction doDown")
r("if(!p.g){if(r.t<r.green){if(r.green-r.t>2.4)return;P.foul=1;","if(!p.g){if(r.t<r.green){if(r.green-r.t>1.2){mrSay(P,'Espere o verde','#ffcf5c');return}P.foul=1;")
r("const q=shift(p);if(!q)return;P.pk=1;","let q=shift(p);if(!q)return;if(q[0]=='S'){mrSay(P,q,'#ffcf5c');return}if(p.gn){p.gn=0;P.ng=1}P.pk=1;")
r("q=='No limite'?'#ff5a3c':'#fff');P.vy+=rnd(-.5,.5)}","q=='No limite'?'#ff5a3c':'#fff');if(P.ng){P.ng=0;mrSay(P,q+' · +1 nitro','#c79bff')}}")
# --- corrida mais longa: a placa marca a mesma distância, o percurso é 1,6 vez maior
r("const LENS=[402,804,1050],LZ=2.35;","const MARC=[402,804,1050],ESTI=1.6,LENS=MARC.map(m=>Math.round(m*ESTI)),LZ=2.35,VER=9;const mar=x=>Math.round(x/ESTI);")
r("const XM=1180;let finG;","const XM=2080;let finG;")
s=s.replace("LENS[S.dist]+' m · '","MARC[S.dist]+' m · '");s=s.replace("LEN+' METROS'","mar(LEN)+' METROS'");s=s.replace("=LEN+' m'","=mar(LEN)+' m'")
r("$('hD').textContent=Math.max(0,LEN-p.x|0)+' m';$('hD')" if False else "$('hD').textContent=Math.max(0,LEN-p.x|0)+' m'","$('hD').textContent=mar(Math.max(0,LEN-p.x))+' m'",2)
r("Math.min(k.gears,5)),vg=[]","Math.min(k.gears,D>900?6:5)),vg=[]")
r("{gears:D>500?5:4,","{gears:D>900?6:5,")
r("bk=LEN>900?'b3':LEN>500?'b2':'best'","bk=LEN>1500?'b3':LEN>900?'b2':'best'")
r("if(!S.crv){","if(!S.lx){S.lx=1;S.best=S.b2=S.b3=0;save()}if(!S.crv){")
s=s.replace("Math.max(90,XM-LEN+20)","150");s=s.replace("W.pol.position.x=LEN+95","W.pol.position.x=LEN+205")
# --- vácuo: alcança de mais longe, empurra mais e demora a sumir, então dá para virar no fim
r("cl(g/9,0,1)*cl((46-g)/22,0,1):0;p.dr=dr(ox-p.x,p.v);if(r.op)r.op.dr=dr(p.x-ox,r.op.v)","cl(g/5,0,1)*cl((95-g)/45,0,1):0,sg=(q,n)=>Math.max(n,(q||0)-dt*.6);p.dr=sg(p.dr,dr(ox-p.x,p.v));if(r.op)r.op.dr=sg(r.op.dr,dr(p.x-ox,r.op.v))")
r("p.dr=0;if(go>1&&p.v>16&&p.g>2)","p.dr=Math.max(0,(p.dr||0)-dt*.6);if(go>1&&p.v>16&&p.g>2)")
r("p.dr=Math.max(p.dr,cl(g/9,0,1)*cl((46-g)/22,0,1))","p.dr=Math.max(p.dr,cl(g/5,0,1)*cl((95-g)/45,0,1))")
r("if(p.dr)P*=1+.035*p.dr","if(p.dr)P*=1+.06*p.dr");r("(1-.25*(p.dr||0))","(1-.34*(p.dr||0))")
# --- volante: inclina ou arrasta; anda só dentro da faixa e não tira velocidade
r("function shift(p){","""let volD=null;const GY={ok:0,v:0},volV=()=>volD!=null?volD:S.dirOff?0:GY.ok?GY.v:null;
const IOS=/iP(hone|ad|od)/.test(navigator.userAgent)||/Mac/.test(navigator.platform||'')&&navigator.maxTouchPoints>1;function giro(){if(!window.DeviceMotionEvent)return;const pd=DeviceMotionEvent.requestPermission,on=()=>{if(GY.on)return;GY.on=1;addEventListener('devicemotion',e=>{const a=e.accelerationIncludingGravity;if(!a||a.x==null)return;const k=IOS?-1:1,x=a.x*k,y=a.y*k;if(Math.hypot(x,y)<2.6){GY.v*=.9;return}const A=(screen.orientation&&screen.orientation.angle)||window.orientation||0;let w=Math.atan2(-x,y)*180/PI+A;w=((w+540)%360+360)%360-180;GY.ok=1;GY.v+=(cl((Math.abs(w)-4)/34,0,1)*Math.sign(w)-GY.v)*.22})};if(pd&&IOS)pd.call(DeviceMotionEvent).then(q=>q=='granted'&&on()).catch(()=>{});else on()}
if(!IOS)giro();
function dirige(P,st,p,dt,n){const lim=[.6,.6,.6,.45,.28,.16,.1][n]||.1,a=(st||0)*lim+Math.sin(clock*.8+(P.z||0)*3)*.04*cl(p.v/30,0,1),y0=P.y||0;P.y=lp(y0,p.dead?y0:a,1-Math.exp(-dt*3*cl(p.v/14,0,1)));P.vy=lp(P.vy||0,(P.y-y0)/Math.max(dt,.001),.3)}
function volArr(e,k){let x0=0;e.addEventListener('pointerdown',v=>{v.preventDefault();x0=v.clientX;volD=0;try{e.setPointerCapture(v.pointerId)}catch(_){}});e.addEventListener('pointermove',v=>{if(volD!=null)volD=cl((v.clientX-x0)/k,-1,1)});for(const n of['pointerup','pointercancel','lostpointercapture'])e.addEventListener(n,()=>volD=null)}
function shift(p){""")
i=s.index("  if(P.st!=null&&p.g&&!p.dead){P.vy+=");j=s.index("else{P.y=lp(P.y,0,1-Math.exp(-dt*2));P.vy=0}",i)+len("else{P.y=lp(P.y,0,1-Math.exp(-dt*2));P.vy=0}");s=s[:i]+"  if(P.loc)P.st=volV();dirige(P,P.st,p,dt,r.n);"+s[j:]
r("  // direção: o carro puxa de lado; quem inclina o celular segura reto. Sem sensor, fica automático\n","")
r(" carFx(meCar,p,LZ,dt,gas);"," r.z=LZ;dirige(r,volV(),p,dt,2);carFx(meCar,p,LZ+r.y,dt,gas);meCar.position.z=LZ+r.y;meCar.rotation.y=-cl(r.vy*.045,-.06,.06);")
r("et:+p.et.toFixed(3),rt:+P.rt.toFixed(3)","y:+P.y.toFixed(2),et:+p.et.toFixed(3),rt:+P.rt.toFixed(3)")
r("const X=sh.x;sh.x=P.ox;mrFx(P,dt);sh.x=X}","const X=sh.x;sh.x=P.ox;if(ok){const y0=P.y;P.y=lp(P.y,cl(+o.y||0,-.6,.6),1-Math.exp(-dt*8));P.vy=lp(P.vy||0,(P.y-y0)/Math.max(dt,.001),.2)}mrFx(P,dt);sh.x=X}")
i=s.index(" if(!ctG&&window.DeviceOrientationEvent){");j=s.index("function ctrOn()",i);s=s[:i]+" giro()}\n"+s[j:]
r("if($('dirS').dataset.o!='0'&&!S.dirOff&&ctG&&ctG.ok)$('dirS').textContent='Direção: incline o celular'}","$('dirS').textContent=S.dirOff?'Volante automático':'Volante: incline ou arraste'}")
r("$('dirS').textContent=S.dirOff?'Direção automática':'Direção: incline o celular'","$('dirS').textContent=S.dirOff?'Volante automático':'Volante: incline ou arraste'")
r('<button id="dirS">Direção: incline o celular</button>','<button id="dirS">Volante: incline ou arraste</button>')
r("const s=ctG&&ctG.ok&&!S.dirOff?+ctG.v.toFixed(2):null;","const vv=volV(),s=vv==null?null:+vv.toFixed(2);")
r("$('dirS').onclick=","volArr($('cW'),110);volArr($('cT'),110);$('dirS').onclick=")
VOL='<div id="vol" aria-hidden="true"><svg viewBox="0 0 200 200"><path d="M100 7c55 0 93 40 93 94 0 34-12 62-34 82-7 7-13 9-21 9H62c-8 0-14-2-21-9C19 163 7 135 7 101 7 47 45 7 100 7Z" fill="none" stroke="#0c0d10" stroke-width="13"/><path d="M100 7c55 0 93 40 93 94 0 34-12 62-34 82-7 7-13 9-21 9H62c-8 0-14-2-21-9C19 163 7 135 7 101 7 47 45 7 100 7Z" fill="none" stroke="#3b3e46" stroke-width="9.5"/><path d="M12 74c-4 14-6 36 0 56M188 74c4 14 6 36 0 56" fill="none" stroke="#17181c" stroke-width="12" stroke-linecap="round"/><path d="M92 7h16" stroke="#f23a1d" stroke-width="11"/><path d="M45 23C22 41 13 66 13 100M155 23c23 18 32 43 32 77" fill="none" stroke="#c4161c" stroke-width="1" stroke-dasharray="3 2.4"/></svg></div>'
r('<div id="ctl"><canvas id="tach"></canvas>',VOL+'<div id="ctl"><canvas id="tach"></canvas>')
r("function tach(){","volArr($('vol'),95);volArr($('tach'),95);const volE=$('vol').firstChild;function tach(){volE.style.transform='rotate('+((volV()||0)*62).toFixed(1)+'deg)';")
r("""#hud #bQuit{left:calc(var(--l) + 92px)""","""#hud.scr #vol{left:auto;right:calc(var(--r) + var(--lw) + 10px - var(--lg)*.09);transform:none;bottom:calc(var(--b) - var(--lg)*.1);width:calc(var(--lg)*1.18);height:calc(var(--lg)*1.18)}#hud #bQuit{left:calc(var(--l) + 92px)""")
r("#tvx{display:none;position:fixed;","""#vol{position:absolute;left:50%;transform:translateX(-50%);bottom:calc(var(--b) + 134px - var(--g)*.09);width:calc(var(--g)*1.18);height:calc(var(--g)*1.18);touch-action:none}#vol svg{display:block;width:100%;height:100%}#tach,#cW,#cT{touch-action:none}#cW,#cT{pointer-events:auto}
@media(orientation:portrait){#hud .pd,#hud #bDn,#hud #bShift{width:calc((100vw - var(--g)*1.18)/2 - 14px)!important}}
#hud .pd,#hud #ctl,#hud #bNos,#hud #oil,#hud #bDn,#hud #vol,#hud #bCam{transition:opacity .35s}#hud.fim .pd,#hud.fim #ctl,#hud.fim #bNos,#hud.fim #oil,#hud.fim #bDn,#hud.fim #vol,#hud.fim #bCam{opacity:0!important;pointer-events:none}
#tvx{display:none;position:fixed;""")
# --- chegada: câmera de lado e depois de frente, com a torcida e o pórtico atrás do carro
r("/* ---------- conta-giros ---------- */","""// devolve posição, alvo e abertura da câmera t segundos depois da linha
function chegCam(x,t,zc,asp){const pt=asp<.9,sd=zc>2.6?-1:1,cz=q=>cl(q,-6,6);if(t<1.05){const X=LEN+13,d=Math.hypot(x-X,3.6);return[[X,1.05,cz(zc+sd*3.6)],[x+.4,pt?.5:.72,zc],cl(Math.atan((pt?2.1:2.7)/d)*115,pt?24:15,pt?84:64)]}
 const k=cl((t-1.05)/3.6,0,1),e=k*k*(3-2*k),a=lp(.30,.86,e),D=lp(6.1,pt?8.6:7.2,e);return[[x+Math.cos(a)*D,lp(.85,1.7,e),cz(zc+sd*Math.sin(a)*D)],[x-.3,pt?.35:.68,zc],pt?66:44]}
// fogos de palco, flashes dos fotógrafos e papel picado de verdade na pista
function festa(r,dt,x){if(calm)return;const t=r.ft=(r.ft||0)+dt;if(t<1.5)for(const z of[-6.1,6.1])for(let i=0;i<2;i++)puff(LEN+3+rnd(-.2,.2),.4,z+rnd(-.2,.2),rnd(-.5,.5),rnd(8,14),rnd(-.6,.6),rnd(.35,.65),.6,rnd(1.2,2.4),['#ffe9b0','#ffc04a','#ffffff'][Math.random()*3|0],1,.7);
 if(Math.random()<dt*16)puff(LEN+rnd(-12,72),rnd(1.6,4.4),(Math.random()<.5&&TRK!=2?-1:1)*rnd(8.4,12),0,0,0,.09,1.1,.2,'#ffffff',1,1);
 if(t<5&&Math.random()<dt*26)puff(LEN+rnd(-4,60),rnd(4,7),rnd(-6,6),rnd(-1,1),rnd(-1.6,-.8),rnd(-.8,.8),rnd(1.6,2.8),.09,0,['#c4161c','#f3b400','#f4f2ec','#2f6fd8'][Math.random()*4|0],0,1)}

/* ---------- conta-giros ---------- */""")
r(" const sk=calm?0:(r.pu>0?"," if(p.fin&&!p.dead){r.tf=(r.tf||0)+dt;const q=chegCam(p.x,r.tf,LZ+(r.y||0),cam.aspect);cp.set(...q[0]);ct.set(...q[1]);fov=q[2];cam.fov=fov;r.cine=1}else if(!r.cine&&p.g){cp.z+=(r.y||0)*.5;ct.z+=(r.y||0)*.3}\n const sk=calm?0:(r.pu>0?")
r("function camFor(P,asp,dt){const p=P.s,x=P.rem?P.ox:p.x,z=P.z+P.y*.6,","function camFor(P,asp,dt){const p=P.s,x=P.rem?P.ox:p.x;if(p.fin&&!p.dead){P.tf=(P.tf||0)+dt;const q=chegCam(x,P.tf,P.z+P.y,asp);cam.position.set(...q[0]);cam.fov=q[2];cam.aspect=asp;cam.updateProjectionMatrix();cam.lookAt(...q[1]);viewFix(x,P);return}const z=P.z+P.y*.6,")
r(" if(r.o.duo)netSend();finish(dt);"," $('hud').classList.toggle('fim',!!p.fin);if(p.fin||r.op&&r.op.fin)festa(r,dt);if(r.o.duo)netSend();finish(dt);")
r("function mrHud(){const r=mr,P=r.me,p=P.s,","function mrHud(){const r=mr,P=r.me,p=P.s;$('hud').classList.toggle('fim',!!p.fin);const ")
r(" for(const P of r.pl)if(P.mt>0)P.mt-=dt;"," if(r.f1)festa(r,dt);for(const P of r.pl)if(P.mt>0)P.mt-=dt;")
r("r.end<(p.dead?2.4:1.5)","r.end<(p.dead?2.4:calm?1.2:Math.max(.9,3.4-(r.tf||0)))")
r("if(r.end>1.6&&!r.pd)podio()","if(r.end>2.6&&!r.pd)podio()")
# --- cenário até o fim do percurso maior
r("for(let i=0;i<16;i++){const x=72+i*67+ci*9.5+rnd(0,5),s=(i+ci)%2?1:-1;if(x>XM-20)break;","for(let i=0;i<29;i++){const x=72+i*67+ci*9.5+rnd(0,5),s=(i+ci)%2?1:-1;if(x>XM-20)break;if(FZ(x))continue;")
r("if(Math.random()<.25)continue;const X=x+rnd(-3,3)","if(Math.random()<.25||FZ(x))continue;const X=x+rnd(-3,3)")
r("for(let x=38;x<XM-30;x+=58){const s=n%2?1:-1,","for(let x=38;x<XM-30;x+=58){if(FZ(x)){n++;continue}const s=n%2?1:-1,")
r("['POSTO','#3dff9a',820,-1,6,6]].forEach(a=>neon(...a));","['POSTO','#3dff9a',820,-1,6,6]].flatMap(a=>[a,[a[0],a[1],a[2]+830,-a[3],a[4],a[5]]]).forEach(a=>neon(...a));")
r("for(let i=0;i<70;i++){const x=rnd(52,XM-60);seats.push","for(let i=0;i<110;i++){const x=rnd(52,XM-60);seats.push")
r("for(let i=0;i<46;i++){const s=i%2?1:-1;fb[i%5].box(i*34-160","for(let i=0;i<74;i++){const s=i%2?1:-1;fb[i%5].box(i*34-160")
r("gt.repeat.set(210,60)","gt.repeat.set(294,60)");r("new T.PlaneGeometry(3000,900),std('#fff',1,0,{map:gt,envMapIntensity:.4}),560,","new T.PlaneGeometry(4200,900),std('#fff',1,0,{map:gt,envMapIntensity:.4}),1000,")
r("[380,46,1,7],[380,46,-1,7],[782,46,1,7],[782,46,-1,7]]","[330,46,1,7],[330,46,-1,7],[930,46,1,7],[930,46,-1,7],[1480,46,1,7],[1480,46,-1,7]]")
r("fansM(cg,parts3),bd,1,420)","(W.fm=fansM(cg,parts3)),bd,1,420)")
r("for(let d=100;d<=700;d+=100)","for(let d=100;d<=1000;d+=100)");r("g.fillText(d+' m',w/2,h/2+6)}))}),d,1.7,","g.fillText(d+' m',w/2,h/2+6)}))}),d*ESTI,1.7,")
r("for(let i=0;i<190;i++){const s=i%2?1:-1,X=-110+i*7","for(let i=0;i<310;i++){const s=i%2?1:-1,X=-110+i*7.4")
r("p.push(450+Math.cos(a)*Rr,-4,Math.sin(a)*Rr,450+Math.cos(a)*Rr,h,","p.push(Math.cos(a)*Rr,-4,Math.sin(a)*Rr,Math.cos(a)*Rr,h,")
r("const m=mesh(g,new T.MeshBasicMaterial({color:c,fog:false,...DS}),0,0,0,W);m.frustumCulled=false}}","const m=mesh(g,new T.MeshBasicMaterial({color:c,fog:false,...DS}),0,0,0,W.sky);m.frustumCulled=false;(W.mor=W.mor||[]).push(m)}}")
r("W.sun.visible=t==1;","W.sun.visible=t==1;for(const m of W.mor)m.visible=t==1;if(W.ar){W.ar.e.visible=t!=2;W.ar.d.visible=t==2;W.ar.f.color.setScalar([.5,1,.42][t]);W.ar.p.emissiveIntensity=[.5,.12,.5][t]}")
r("const TU=[430,556]","const TU=[860,1040]");r("new T.PlaneGeometry(3200,1400),std('#141a12',1,0,{envMapIntensity:.5}),500,","new T.PlaneGeometry(4400,1400),std('#141a12',1,0,{envMapIntensity:.5}),1000,")
r("[[214,0],[332,2],[700,1],[868,3],[1096,0]]","[[214,0],[395,2],[800,1],[1130,3],[1500,0]]")
r("[610,'BAIRRO','SAÍDA 7'],[980,'FIM DA PISTA','200 m']]","[1210,'BAIRRO','SAÍDA 7'],[1590,'FIM DA PISTA','200 m']]")
r("for(let i=0;i<70;i++){const s=i%3?-1:1,x=i*21-160","for(let i=0;i<112;i++){const s=i%3?-1:1,x=i*21-160")
r("/* ---------- cidade ---------- */","const FZ=x=>LENS.some(l=>x>l-34&&x<l+84);\n/* ---------- cidade ---------- */")
# --- praça de chegada: arquibancadas, bandeiras, telões e pórtico de saída, em qualquer pista
s=s.replace("22,5.6,s*10.6,G)","22,7.7,s*10.2,G)").replace("22.3,5.6,s*10.7,G)","22.3,7.7,s*10.3,G)").replace("new T.CylinderGeometry(.13,.13,4,8),st_(),22.4,2,","new T.CylinderGeometry(.13,.13,6.2,8),st_(),22.4,3.1,")
r("q.rotation.y=-PI/2+s*.32;const b=","q.rotation.y=-PI/2+s*.32;const q2=mesh(new T.PlaneGeometry(6.4,3.2),m,22.62,7.7,s*10.36,G);q2.rotation.y=PI/2+s*.32;const b=")
r("const G=W.sf=new T.Group();W.add(G);","""const G=W.sf=new T.Group();W.add(G);
 {const A=W.ar={},D=new T.Object3D(),E=A.e=new T.Group(),Dr=A.d=new T.Group();G.add(E,Dr);const im=(g,m,a,p)=>{const q=new T.InstancedMesh(g,m,a.length);a.forEach((b,i)=>{D.position.set(b[0],b[1],b[2]);D.scale.set(...(b[3]||[1,1,1]));D.rotation.set(0,b[4]||0,0);D.updateMatrix();q.setMatrixAt(i,D.matrix);if(b[5])q.setColorAt(i,new T.Color(b[5]))});q.frustumCulled=false;q.layers.set(1);p.add(q);return q};
  const fa=A.f=W.fm.clone();fa.onBeforeCompile=W.fm.onBeforeCompile;fa.customProgramCacheKey=W.fm.customProgramCacheKey;const fg_=new T.PlaneGeometry(1.1,2.2);fg_.translate(0,1.02,0);const cz=std('#55525a',.9),st=std('#d9d6cf',.45,.5),X0=-30,LN=108,mt=ADS.map(a=>new T.MeshStandardMaterial({map:tex(cv(256,1024,(g,w,h)=>{g.fillStyle=a.fundo;g.fillRect(0,0,w,h);g.save();g.translate(w/2,h/2);g.rotate(-PI/2);g.fillStyle=a.texto;g.font='900 190px '+FNT;g.textAlign='center';g.textBaseline='middle';g.fillText(a.nome,0,10,h-120);g.restore()})),roughness:.7,emissive:'#fff',emissiveIntensity:.0,...DS}));
  const pm_f=A.p=new T.MeshStandardMaterial({roughness:.6,emissive:'#ffffff',emissiveIntensity:.12});{const t=mu.clone();t.needsUpdate=true;t.repeat.set(LN/(5*WN),1);pm_f.map=pm_f.emissiveMap=t}
  for(const s of[1,-1]){const P=s>0?G:E,bx=[],ft=[],rl=[];for(let r=0;r<5;r++){const y=.75+r*.55,z=s*(8.7+r*.86);bx.push([X0+LN/2,y/2,z,[LN,y,.86]]);for(let i=0;i<LN/.6;i++)if(Math.random()<.8){const n=ft.length;ft.push([X0+.3+i*.6+rnd(-.12,.12),y+.1,z,[.94+(n*37%16)/110,.94+(n*37%16)/110,1],0,new T.Color((n*7+(n>>4))%16/16+.01,.78+(n*13%10)/28,(n*29%64)/64)])}}im(box(1,1,1),cz,bx,P);im(fg_,fa,ft,P);
   const pn=mesh(new T.PlaneGeometry(LN,1.05),pm_f,X0+LN/2,.62,s*8.24,P);if(s>0)pn.rotation.y=PI;pn.layers.set(1);const tz=s*13.2;mesh(box(LN,1.5,.16),std('#1b1c21',.7),X0+LN/2,4.1,tz,P);for(let x=X0+4;x<X0+LN;x+=20)rl.push([x,4.2,tz,[1,1.35,1]]);im(new T.CylinderGeometry(.09,.09,6.2,8),st,rl,P);
   ADS.forEach((a,k)=>{const F=[],M=[];for(let x=-52+k*9;x<150;x+=9*ADS.length){F.push([x,2.75,s*7.75,[1,1,1],-PI/2+s*.5]);M.push([x,2.1,s*7.75+0])}im(new T.PlaneGeometry(.82,3.3),mt[k],F,P);im(new T.CylinderGeometry(.028,.034,4.4,6),st,M,P)})}
  // na rodovia o outro lado tem trânsito: entra um muro de telões
  {const n=9;for(let i=0;i<n;i++){const q=mesh(new T.PlaneGeometry(11.6,2.7),new T.MeshBasicMaterial({map:adTex(ad(i),1024,238,0),color:new T.Color(.95,.95,.95)}),-24+i*12,2.6,-7.3,Dr);mesh(box(11.9,3,.18),std('#15161a',.6),-24+i*12,2.6,-7.42,Dr)}}
  const g2=gan('VALEU, TURMA   GROWSE MKT','#fff','#0d3b5e');G.add(g2);g2.position.x=88}""")
r("W.sf.trk=1;","W.sf.trk=-1;")
r("function chunkVis(){","function chunkVis(){if(W.sf)W.sf.visible=cam.position.x>LEN-440;")
# --- imagem limpa: sem granulado (que o vídeo do YouTube borra) e borrão de velocidade sem ruído
r("+(fract(sin(dot(gl_FragCoord.xy+ti*61.,vec2(12.98,78.23)))*43758.5)-.5)*.012;" if False else "c+=(fract(sin(dot(gl_FragCoord.xy+ti*61.,vec2(12.98,78.23)))*43758.5)-.5)*.012;","c+=(fract(52.98*fract(dot(gl_FragCoord.xy,vec2(.0671,.00584))))-.5)*.004;")
r("float n=fract(sin(dot(gl_FragCoord.xy,vec2(12.98,78.23)))*43758.5);float s=sp*smoothstep(.3,.95,r)*.1;for(int i=0;i<6;i++)c+=min(texture2D(t,v-d*s*(float(i)+n)/6.).rgb,vec3(10.));c/=6.;","float n=.5+.45*(fract(52.98*fract(dot(gl_FragCoord.xy,vec2(.0671,.00584))))-.5);float s=sp*smoothstep(.34,.98,r)*.075;for(int i=0;i<8;i++)c+=min(texture2D(t,v-d*s*(float(i)+n)/8.).rgb,vec3(10.));c/=8.;")
# --- fluidez: a mesma escada de qualidade também no celular
r("const grande=()=>!S.qy&&(innerWidth>1000&&innerHeight>560||document.body.classList.contains('tv'));","const grande=()=>!S.qy;")
r(":k=='l'?(b?lv:1):Math.max(lv,k=='r1'?1:3);",":k=='l'?(b?lv:innerWidth>1000?1:2):Math.max(lv,k=='r1'?1:3);")
r("addEventListener('resize',()=>{tw=0;size()});","addEventListener('resize',()=>{tw=0;!S.qy&&lv>=0?nivel(lv):size()});")
r("antialias:!(innerWidth>1000&&innerHeight>560&&!S.qy),","antialias:!!S.qy,")
# --- turma: avisa quem está com a página antiga
r("Object.assign(o,{c:1,name:S.name||'Piloto',","Object.assign(o,{c:1,vr:VER,name:S.name||'Piloto',")
r("function tmPeers(ps){","let vrA=0;function tmPeers(ps){if(!tm.tv&&Date.now()-vrA>9000){const v=ps.find(p=>!p.sameTab&&p.presence&&p.presence.c&&(p.presence.vr|0)!=VER);if(v){vrA=Date.now();toast(String(v.presence.name||'Um piloto').slice(0,12)+((v.presence.vr|0)>VER?' tem uma versão mais nova: recarregue sua página':' precisa recarregar a página'))}}")
r("window.__g={get lv()","window.__g={get LEN(){return LEN},volV,get vol(){return volD},set vol(v){volD=v},get lv()")
r("row([LEN+' m',","row([mar(LEN)+' m',")
r("const G=W.sf=new T.Group();W.add(G);","const G=W.sf=new T.Group();G.inst=1;W.add(G);")
