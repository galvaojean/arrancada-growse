import subprocess
subprocess.run(['python3','/home/claude/m/up4.py'],check=True)
s=open('/home/claude/g/index.html').read()
def r(a,b):
    global s
    assert a in s,a[:100]
    s=s.replace(a,b)
# ---------- tempo real: física acompanha o relógio mesmo com queda de quadros ----------
r("frame(Math.min(d/1000,.05));","frame(Math.min(d/1000,race&&race.o.duo&&mode=='race'?.4:.12));")
r("const was=p.dead;for(let i=0;i<2;i++)step(p,dt/2,gas&&(r.ph!='stage'||r.t>=w1||p.g));","const was=p.dead;{const n=Math.max(2,Math.ceil(dt/.009));for(let i=0;i<n;i++)step(p,dt/n,gas&&(r.ph!='stage'||r.t>=w1||p.g))}")
r("for(let i=0;i<2;i++)step(q,dt/2,1);","{const n=Math.max(2,Math.ceil(dt/.009));for(let i=0;i<n;i++)step(q,dt/n,1)}")
r("if(p.g&&!p.fin&&!p.dead)p.et+=dt;","if(p.g&&!p.fin&&!p.dead){if(r.o.t0){if(r.l0==null)r.l0=r.t-dt;p.et=r.t-r.l0}else p.et+=dt}")
# rival: a mesma física roda aqui a partir do último dado recebido
i=s.index(" else{const o=net.op||{};const age=o.ts");j=s.index("carFx(opCar,q,-LZ,dt,1)}",i)+len("carFx(opCar,q,-LZ,dt,1)}")
s=s[:i]+""" else{const o=net.op||{},ok=o.n==net.n,sh=r.sh=r.sh||mkSim(spec(r.rk,LEN));
  if(ok&&o.ts&&o.ts!=r.sts){r.sts=o.ts;r.st0=clock;Object.assign(sh,{x:o.x,v:o.v,g:o.g,r:o.r||.14,cut:o.ct||0,ct:o.ct||0,clu:0,heat:0,nosOn:o.no?1:0,nos:o.no?1:0,dead:o.d?1:0});let a=net.off!=null?cl((Date.now()+net.off-o.ts)/1000,0,1.2):0;while(a>.001){const h=Math.min(a,.015);step(sh,h,!!o.gs);sh.heat=0;a-=h}}
  else if(r.st0!=null&&clock-r.st0<1.3){step(sh,dt,!!o.gs);sh.heat=0}else sh.v=Math.max(0,sh.v-dt*12);
  if(Math.abs(sh.x-(r.sx||0))>.4){r.sx=sh.x;r.sm=r.t}r.ov=sh.v;const df=sh.x-r.ox;r.ox=Math.abs(df)>30?sh.x:r.ox+sh.v*dt+(df-sh.v*dt)*(1-Math.exp(-dt*9));
  const q={x:r.ox,v:sh.v,g:sh.g,cut:sh.cut,dead:o.d&&ok?1:0,spin:o.sp&&ok?1:0};if(o.d&&ok&&!r.blown){r.blown=1;boom(opCar,q,-LZ,0)}carFx(opCar,q,-LZ,dt,o.gs)}"""+s[j:]
r("b:r.bo,","b:r.bo,gs:gas?1:0,ct:+Math.max(0,p.cut).toFixed(2),no:p.nosOn&&p.nos>0?1:0,");r("b:!!d.b,ts:","b:!!d.b,gs:!!d.gs,ct:cl(N(d.ct),0,2),no:!!d.no,ts:")
r("t-net.tx<50","t-net.tx<33")
r("(net.op&&net.op.r||.2)*opCar.c.red","(r.sh?r.sh.r:.2)*opCar.c.red")
# ---------- depois da chegada ----------
r("if(p.fin&&p.x>LEN+60)p.v=Math.max(18,p.v-10*dt);","if(p.fin&&p.x>LEN+40){p.v=Math.max(0,p.v-11*dt);gas=false}")
r("else if(q.x>LEN+60)q.v=Math.max(18,q.v-9*dt)}","else if(q.x>LEN+40)q.v=Math.max(0,q.v-11*dt)}")
r("if(!o)r.left=1}","if(!o)r.left=1;else if(!opDone&&r.t>r.green+7&&r.t-(r.sm||0)>7){opDone=1;r.left=2}else if(!opDone&&r.wt>25){opDone=1;r.left=2}}")
r("if(meDone&&opDone)r.end+=dt;","if(meDone&&!opDone){r.wt=(r.wt||0)+dt;if(r.op&&r.wt>5)opDone=1;else if(!r.op&&r.wt>1.5)$('hint').textContent='Esperando '+r.on+' terminar a corrida'}if(meDone&&opDone)r.end+=dt;")
r("if(!q.fin&&p.dead){let n=0;","if(!q.fin){let n=0;")
r("(r.left?'O outro piloto saiu da sala. ':'')","(r.left==2?r.on+' parou no meio da pista. ':r.left?r.on+' saiu da sala. ':'')")
r("if(document.hidden){gas=false;","if(document.hidden){gas=false;if(mode=='race'&&race&&race.o.duo)netSend(1);")
# ---------- carros novos (desenhos originais) ----------
r(""",scoop:1,ex:[.42],spoil:1,wheel:1}];""",""",scoop:1,ex:[.42],spoil:1,wheel:1},
{id:'fag',two:1,gh:-.03,nl:-.02,name:'Fagulha V12',tag:'Supercarro de pista, muito giro',hp:640,kg:1480,red:8600,gears:5,cyl:6,L:4.5,W:1.12,R:.385,tw:.3,wf:.8,wr:.18,sm:3,
 belt:[[0,.8],[.2,.92],[.62,.84],[.9,.68],[1,.5]],top:[[0,.84],[.16,.95],[.33,1.1],[.5,1.12],[.65,.98],[.78,.8],[1,.52]],w:[[0,.9],[.5,1],[1,.8]],rw:.6,ws:[.55,.74],rg:[.16,.36],sg:[.25,.7],pil:[.4],door:[.4,.68],hl:{z:.6,y:.6,w:.2,h:.05,n:3},tl:{z:.58,y:.78,w:.2,h:.05,n:4},ex:[.12,-.12],spoil:1,wheel:0},
{id:'uru',two:1,gh:.34,rl:.13,nl:.13,lift:.07,tum:.05,name:'Urubu V8 Biturbo',tag:'SUV esportivo, alto e bruto',hp:600,kg:2050,red:6800,gears:5,cyl:8,L:4.75,W:1.12,R:.43,tw:.3,wf:.8,wr:.18,sm:3,
 belt:[[0,.95],[.2,1.08],[.62,1.02],[.9,.92],[1,.8]],top:[[0,1.1],[.12,1.45],[.33,1.62],[.5,1.63],[.65,1.4],[.78,1.1],[1,.82]],w:[[0,.9],[.5,1],[1,.88]],rw:.65,ws:[.55,.74],rg:[.1,.25],sg:[.2,.7],pil:[.4],door:[.4,.68],hl:{z:.6,y:.8,w:.2,h:.05,n:3},tl:{z:.58,y:.95,w:.2,h:.05,n:4},ex:[.5,-.5],spoil:1,wheel:0}];""")
r("o[0]=mx(x);o[1]=Y;","Y+=c.lift||0;o[0]=mx(x);o[1]=Y;")
r("[0,3,1,4,9,11,7,5][i]","[0,3,1,4,9,11,7,5,1,3][i]")
r("wh:[0,0,1,0,1,0,0,0][i],wc:[1,0,1,2,1,1,3,0][i]","wh:[0,0,1,0,1,0,0,0,0,0][i],wc:[1,0,1,2,1,1,3,0,1,3][i]")

# ---------- nitro ----------
r("nos:u.nitro?.7+.5*u.nitro:0}}","nos:1.5+.32*u.nitro}}")
r("if(p.nosOn&&p.nos>0){P*=1.4;p.nos-=dt}","if(p.nosOn&&p.nos>0)P*=p.nk||1.4;")
r("function step(p,dt,gas){const s=p.s;","function step(p,dt,gas){const s=p.s;if(p.nosOn&&p.nos>0){p.nos-=dt;if(p.nb)p.heat+=dt*.55}")
r("const SC=['home'","""// Nitro: uma carga por corrida. Rende mais da 2a marcha em diante, com o giro na faixa roxa; na 1a patina, perto do vermelho aquece o motor.
const N0=.58,N1=.77;
function nitro(p){if(!p.g||p.nosOn||p.dead||p.fin||p.nos<=0)return 0;let q=p.r<N0?100-(N0-p.r)*330:p.r>N1?100-(p.r-N1)*430:100;if(p.cut>.05)q=Math.min(q,25);if(p.g==1){q=Math.min(q,20);p.grip=.7;p.gripT=.9}q=Math.round(cl(q,5,100));p.nosOn=1;p.nq=q;p.nk=1.14+.46*q/100;p.nb=p.r>.9;return q}
const SC=['home'""")
i=s.index("hold($('bNos'),()=>{");j=s.index("});",i)+3
s=s[:i]+"hold($('bNos'),()=>useNos());"+s[j:]
r("addEventListener('keydown',e=>{if(mode!='race'","""function useNos(){if(mode!='race'||!race)return;const p=race.me,q=nitro(p);if(!q)return;$('bNos').disabled=true;burst(5200,1.6,.42,'highpass');burst(420,1.1,.5);buzz([25,15,120]);say(q>=92?'Nitro perfeito':p.g==1?'Nitro cedo, patinou':p.nb?'Nitro no vermelho':q>=60?'Nitro bom, '+q+'%':'Nitro fora da hora',q>=92?'#c79bff':q>=60?'#fff':'#ffc05c')}
addEventListener('keydown',e=>{if(mode!='race'""")
r("if(e.code=='KeyN'&&!$('bNos').hidden&&race.me.g)race.me.nosOn=1","if(e.code=='KeyN')useNos()")
r("$('bNos').hidden=!ms.nos;","$('bNos').hidden=false;")
r(" const gb=$('bShift'),"," {const b=$('bNos'),ok=p.g>1&&!p.nosOn&&p.r>=N0&&p.r<=N1&&!(p.cut>.05);b.classList.toggle('hot',!!ok);b.style.setProperty('--n',cl(p.nos/p.s.nos,0,1))}\n for(const[c,on,z]of[[meCar,p.nosOn&&p.nos>0&&!p.dead,LZ],[opCar,r.op?r.op.nosOn&&r.op.nos>0:net.op&&net.op.no&&net.op.n==net.n,-LZ]])if(on)for(const e of c.c.ex){const X=c.position.x-c.c.L/2,v=r.op&&c==opCar?r.op.v:c==opCar?r.ov:p.v;puff(X-.15,.29,z+e,v-3,rnd(-.1,.2),0,.07,.34,.2,'#9fd0ff',1,.95);puff(X-.5,.3,z+e,v-6,rnd(-.1,.3),rnd(-.2,.2),.12,.3,.55,'#3f6bff',1,.8)}\n const gb=$('bShift'),")
r("if(q.r>(q.nx||r.osh)){","if(!q.nosOn&&(r.o.diff||0)>0&&q.g>=3&&q.r>.62+(r.o.diff==1?.14:0))nitro(q);if(q.r>(q.nx||r.osh)){")
r(" if(S.cl&&p.g&&p.g<p.s.n)"," if(p.g>1&&!p.nosOn){const on=p.r>=N0&&p.r<=N1;arc(N0,N1,on?'#c79bff':'#7a4fc0',on?.05:.03)}\n if(S.cl&&p.g&&p.g<p.s.n)")
r("cam.fov+=(fov-cam.fov)*(intro?1:.12);","if(p.nosOn&&p.nos>0&&!r.cine&&!calm)fov+=9+5*(p.nq/100);cam.fov+=(fov-cam.fov)*(intro?1:.12);mFi.uniforms.nz.value+=((p.nosOn&&p.nos>0&&!calm?1:0)-mFi.uniforms.nz.value)*.15;")
r("(p.nosOn&&p.nos>0?1.6:1)","(p.nosOn&&p.nos>0?2.3:1)")
r("ex:{value:1},ce:","ex:{value:1},nz:{value:0},ce:");r("uniform float sp,ti,ex;","uniform float sp,ti,ex,nz;")
r(" c+=texture2D(b1,v).rgb*.34","if(nz>.01){vec2 e=d*nz*.018*smoothstep(.1,.8,r);c.r=mix(c.r,texture2D(t,v+e).r,.8);c.b=mix(c.b,texture2D(t,v-e).b,.8);float a=atan(d.y,d.x);float k=fract(sin(floor(a*46.)*91.7+floor(ti*22.)*3.1)*4375.5);c+=vec3(.32,.5,1.)*nz*step(.9,k)*smoothstep(.34,.85,r)*.55;}\n c+=texture2D(b1,v).rgb*.34")
r("cam.updateProjectionMatrix();mFi.uniforms.sp.value=0;","cam.updateProjectionMatrix();mFi.uniforms.sp.value=0;mFi.uniforms.nz.value=0;")
r("const score=(rt,foul,dead,ls,qs,hm)=>{","const score=(rt,foul,dead,ls,qs,hm,nq=0)=>{");r("a*.25+ls*.2+b*.45+m*.1","a*.25+ls*.18+b*.37+m*.08+nq*.12")
s=s.replace("p.qs,p.hm)","p.qs,p.hm,p.nq)").replace("q.qs,q.hm)","q.qs,q.hm,q.nq)")
r("row(['Nota do piloto',a.nt,o.nt]);","row(['Nitro',p.nq?p.nq+'%':'não usou',r.op?(r.op.nq?r.op.nq+'%':'não usou'):(net.op&&net.op.nq?net.op.nq+'%':'não usou')]);row(['Nota do piloto',a.nt,o.nt]);")
r("no:p.nosOn&&p.nos>0?1:0,","no:p.nosOn&&p.nos>0?1:0,nk:+(p.nk||0).toFixed(2),nq:p.nq||0,");r("no:!!d.no,","no:!!d.no,nk:cl(N(d.nk),0,1.6),nq:cl(N(d.nq),0,100),")
r("nos:o.no?1:0,dead","nos:o.no?1:0,nk:o.nk||1.4,dead")
r("$('hint').textContent=S.runs<3&&p.g==1?","$('hint').textContent=S.runs<4&&p.g==2&&!p.nosOn?'Nitro: aperte quando o ponteiro estiver na faixa roxa. Só tem uma carga.':S.runs<3&&p.g==1?")
i=s.index("#bNos{position:absolute");j=s.index("#bNos:disabled{opacity:.3}")+len("#bNos:disabled{opacity:.3}")
s=s[:i]+"#bNos{position:absolute;right:calc(12px + var(--sr));bottom:calc(136px + var(--sb));height:74px!important;width:74px;border-radius:50%!important;font-size:21px!important;padding:0;background:radial-gradient(circle at 50% 35%,#5a3aa0,#2a1a52)!important;border:3px solid #a970ff!important}#bNos.hot{background:radial-gradient(circle at 50% 35%,#d9baff,#7a35f0)!important;box-shadow:0 0 26px #a970ff;transform:scale(1.12)}#bNos:disabled{opacity:.35;transform:none;box-shadow:none}"+s[j:]
# ---------- lataria viva: postes e vitrines correndo no reflexo, gotas, roda borrada ----------
r("function flake(m,a){","""const CU={x:{value:0},on:{value:0},t:{value:0}};
function city(m,key,k=1){const prev=m.onBeforeCompile;m.onBeforeCompile=(s,g)=>{prev&&prev(s,g);Object.assign(s.uniforms,{cOn:CU.on});s.vertexShader='varying vec3 vCw,vCl;\\n'+s.vertexShader.replace('#include <project_vertex>','vCl=position;vCw=(modelMatrix*vec4(transformed,1.)).xyz;\\n#include <project_vertex>');
 s.fragmentShader='varying vec3 vCw,vCl;uniform float cOn;\\nfloat ch(float n){return fract(sin(n*91.345)*47453.5);}\\n'+s.fragmentShader.replace('#include <normal_fragment_maps>',`#include <normal_fragment_maps>
 if(cOn>.5){vec3 dp=vCl*46.,dc=floor(dp);float h=ch(dc.x+dc.y*57.+dc.z*113.);if(h>.74){vec3 df=fract(dp)-.5;float dl=length(df);float ds=1.-smoothstep(.12,.12+h*.26,dl);normal=normalize(normal+(viewMatrix*vec4(df,0.)).xyz*ds*.62*clamp(1.7-length(vViewPosition)*.16,0.,1.));}}`).replace('#include <output_fragment>',`
 if(cOn>.5){vec3 wn=inverseTransformDirection(normal,viewMatrix),wv=normalize(vCw-cameraPosition),rr=reflect(wv,wn);float fr=.16+.84*pow(1.-clamp(dot(-wv,wn),0.,1.),4.);vec3 cl_=vec3(0.);
  if(rr.y>.02){float tt=(8.2-vCw.y)/rr.y;vec2 hp=vCw.xz+rr.xz*tt;float dx=mod(hp.x+13.,26.)-13.,dz=abs(hp.y)-5.6;cl_+=vec3(1.,.76,.48)*5.5*exp(-(dx*dx*.55+dz*dz*.42))*exp(-tt*.018);}
  float sz=rr.z>0.?1.:-1.;float ts=(sz*15.9-vCw.z)/rr.z;if(ts>0.&&ts<90.){vec3 hq=vCw+rr*ts;float id=floor(hq.x/6.);float band=smoothstep(.2,.9,hq.y)*(1.-smoothstep(3.2,4.4,hq.y));vec3 sc=mix(vec3(1.,.66,.34),vec3(ch(id),ch(id+7.),ch(id+13.)),.45);cl_+=sc*band*(.35+1.1*step(.25,ch(id+3.)))*1.15*exp(-ts*.016);float wy=floor(hq.y/3.2),wx=floor(hq.x/3.);cl_+=vec3(1.,.72,.42)*step(4.4,hq.y)*step(hq.y,26.)*step(.66,ch(wx+wy*31.+sz))*.5*smoothstep(.1,.25,fract(hq.x/3.))*smoothstep(.15,.3,fract(hq.y/3.2))*exp(-ts*.02);}
  outgoingLight+=cl_*fr*${k.toFixed(2)};}
 #include <output_fragment>`)};const pk=m.customProgramCacheKey?m.customProgramCacheKey():'';m.customProgramCacheKey=()=>'city'+key+pk;return m}
function flake(m,a){""")
r("const acc=O(new T.MeshStandardMaterial({color:k.cal","city(pc,'p'+(pc.iridescence?1:0),1);city(p2,'q',.9);\n const acc=O(new T.MeshStandardMaterial({color:k.cal")
r("depthWrite:false}),black:new T.MeshStandardMaterial","depthWrite:false}),black:new T.MeshStandardMaterial")
r("return SM}\nfunction city" if 0 else "disc2:new T.MeshStandardMaterial({color:'#a7a9ad',roughness:.28,metalness:1,...DS})});return SM}","disc2:new T.MeshStandardMaterial({color:'#a7a9ad',roughness:.28,metalness:1,...DS})});city(SM.glass,'g',1.5);return SM}")
r("draw(W);return}","CU.on.value=1;draw(W);CU.on.value=0;return}")
r("w.sg=s;G.wh.push(w);st.add(w);","w.sg=s;G.wh.push(w);st.add(w);{const b=mesh(new T.CircleGeometry(.272,40),O(new T.MeshStandardMaterial({map:blurT,color:new T.Color(WCOL[k.wc]).lerp(new T.Color('#8a8d92'),.3),metalness:.85,roughness:.35,transparent:true,opacity:0,depthWrite:false,...DS})),0,0,.125,st);b.renderOrder=1;(G.bl=G.bl||[]).push(b)}")
r("const smokeT" if 0 else "let girls=[];","const blurT=tex(cv(256,256,g=>{for(let r=127;r>8;r--){const a=.5+.32*Math.sin(r*.21)+.12*Math.sin(r*.9);g.strokeStyle=`rgba(255,255,255,${cl(a*(r>118?1:.8),0,1)})`;g.lineWidth=1.6;g.beginPath();g.arc(128,128,r,0,7);g.stroke()}g.fillStyle='#fff';g.beginPath();g.arc(128,128,16,0,7);g.fill()}));\nlet girls=[];")
r("const pi=p.g&&g&&!(p.cut>0)&&!p.dead?1:0;","{const o=cl((p.v-9)/16,0,.8);for(const b of car.bl||[])b.material.opacity=o}const pi=p.g&&g&&!(p.cut>0)&&!p.dead?(p.nosOn&&p.nos>0?1.7:1):0;")
r("car.B.rotation.z=car.ac*.022","car.B.rotation.z=car.ac*.027")
r("eng:()=>eng,","eng:()=>eng,nitro,useNos,on:v=>CU.on.value=v,")

# ================= VERSÃO 6 =================
# ---------- garagem e saída a qualquer hora ----------
r('<button id="dBack">Voltar</button>','<div class="row"><button id="dGar">Garagem</button><button id="dBack">Voltar</button></div>')
r('<button id="bCam">Câmera</button>','<button id="bCam">Câmera</button><button id="bQuit">Sair</button>')
r("#gate{position:absolute","#bQuit{position:absolute;left:calc(12px + var(--sl));top:calc(84px + var(--st));background:#120d0fc0;font-size:15px;padding:6px 12px}#gate{position:absolute")
r("$('bDuo').onclick=duo;","""$('dGar').onclick=()=>{if(net.rm&&net.st=='ready'){net.st='lobby';duoPub()}garage()};let qT=0;
$('bQuit').onclick=()=>{if(mode!='race'||!race)return;const n=performance.now();if(n-qT>2600){qT=n;toast('Toque em Sair de novo para abandonar');return}qT=0;const r=race;if(r.o.duo&&!r.shown){r.shown=1;r.me.dead=1;net.st='lobby';netSend(1);series(false)}garage();toast(r.o.duo?'Você abandonou a corrida':'Corrida encerrada')};
$('bDuo').onclick=duo;""")
r("$('gRace').onclick=","$('gRace').onclick=") if False else None
r("function garage(){mode='gar';","function garage(){mode='gar';$('gRace').textContent=net.rm?'Voltar para a sala':'Ir para a pista';")
# ---------- sala: ajustes valem para os dois ----------
r('<div class="row" id="dSer"></div>','<div class="row" id="dSer"></div><label>Carros</label><div class="row" id="dEq"></div><p id="eqT" style="font-size:15px"></p>')
r('<label for="dCode">','<div id="dForm"><label for="dCode">')
r('<label for="dNick">','</div><label for="dNick">')
r("function distUI(){","""const eqOn=()=>S.eq==null?1:S.eq;
function distUI(){$('dEq').innerHTML=['Força igual','Com preparação'].map((t,i)=>`<button data-q="${1-i}" style="${eqOn()==1-i?'box-shadow:inset 0 0 0 2px #fff':''}">${t}</button>`).join('');$('eqT').textContent=eqOn()?'Mesma potência, peso e câmbio para os dois. Só o piloto decide.':'Vale o motor, o câmbio e os pneus que cada um comprou.';""")
r("$('dSer').onclick=v=>{","$('dEq').onclick=v=>{const b=v.target.closest('[data-q]');if(b){S.eq=+b.dataset.q;net.sT=Math.max(Date.now(),(net.sT||0)+1);net.sr=null;save();distUI();if(net.rm)duoPub()}};\n$('dSer').onclick=v=>{net.sT=Math.max(Date.now(),(net.sT||0)+1);")
r("if(b){S.dist=+b.dataset.m;","if(b){net.sT=Math.max(Date.now(),(net.sT||0)+1);S.dist=+b.dataset.m;")
r("bo:S.bo==null?1:S.bo})","bo:S.bo==null?1:S.bo,eq:eqOn(),sT:net.sT||0})")
r("net.pr={name:String(q.name","if(net.st!='race'&&((+q.sT||0)>(net.sT||0)||(!q.sT&&!net.sT&&(q.j||0)<net.joined&&!net.ad))){net.ad=1;net.sT=+q.sT||0;S.dist=q.m?1:0;S.bo=cl(q.bo|0,0,2);S.eq=q.eq?1:0;save();distUI();setTimeout(duoPub,0)}net.pr={name:String(q.name")
r("net.st='lobby';net.op=null;net.lastG=0;","net.st='lobby';net.op=null;net.lastG=0;net.sT=0;net.ad=0;")
r("function duoStart(n,m,t0){","function duoStart(n,m,t0,eq=eqOn()){");r("startRace({duo:1,t0,d:m,","startRace({duo:1,eq,t0,d:m,")
r("N(q.go)+1100-net.off)","N(q.go)+1100-net.off,q.eq?1:0)")
r("$('dWho').hidden=$('emoD').hidden=!i;","$('dWho').hidden=$('emoD').hidden=!i;$('dForm').hidden=i&&!!net.pr;")
r("function build(hp,kg,k,u,D){","const eqSpec=(c,D)=>build(500,1400,{gears:5,red:CARS[c.c].red,hp:500},{pneu:2,cambio:2,nitro:0},D);\nfunction build(hp,kg,k,u,D){")
r("ms=spec(mk,LEN),","ms=o.eq?eqSpec(mk,LEN):spec(mk,LEN),");r("mkSim(spec(r.rk,LEN))","mkSim(r.o.eq?eqSpec(r.rk,LEN):spec(r.rk,LEN))")
# ---------- vácuo ----------
r("if(p.nosOn&&p.nos>0)P*=p.nk||1.4;","if(p.nosOn&&p.nos>0)P*=p.nk||1.4;if(p.dr)P*=1+.035*p.dr;")
r("F-=.36*p.v*p.v","F-=.36*p.v*p.v*(1-.25*(p.dr||0))")
r(" const was=p.dead;{const n="," {const ox=r.op?r.op.x:r.ox,dr=(g,v)=>go>1&&v>16&&g>2?cl(g/9,0,1)*cl((46-g)/22,0,1):0;p.dr=dr(ox-p.x,p.v);if(r.op)r.op.dr=dr(p.x-ox,r.op.v);else if(r.sh)r.sh.dr=dr(p.x-ox,r.sh.v)}\n const was=p.dead;{const n=")
r("(g>=0?'na frente ':'atrás ')+fx(Math.abs(g))","(g>=0?'na frente ':'atrás ')+fx(Math.abs(g))")
r("e.style.background=g>=0?'#1f9d4dcc':'#c42a12cc'","e.style.background=g>=0?'#1f9d4dcc':p.dr>.35?'#1d5fd0dd':'#c42a12cc'")
# ---------- largada com emoção ----------
r('<div id="toast" role="status"></div>','<div id="vs" aria-hidden="true"><div class="a"><b></b><span></span></div><i>X</i><div class="b"><b></b><span></span></div><p></p></div><div id="toast" role="status"></div>')
r("#toast{position:fixed;","""#vs{position:fixed;left:0;right:0;top:27%;display:none;pointer-events:none;overflow:hidden;padding:6px 0 10px}#vs.on{display:block}#vs div{width:86%;padding:10px 18px;background:#c42a12f0;font-size:17px;line-height:1.1}#vs b{display:block;font:900 clamp(34px,11vw,56px)/1 'Saira Extra Condensed',sans-serif;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}#vs .b{margin-left:14%;text-align:right;background:#2b3a86f0;margin-top:8px}#vs i{position:absolute;left:50%;top:50%;z-index:1;font:900 54px/1 'Saira Extra Condensed',sans-serif;transform:translate(-50%,-62%) rotate(-8deg);text-shadow:0 3px 14px #000}#vs p{margin:8px 18px 0;text-align:center;font-weight:700;text-shadow:0 1px 8px #000}#vs.on .a{animation:sl .5s cubic-bezier(.2,1.3,.4,1) both,ou .3s 2.55s ease-in both}#vs.on .b{animation:sr .5s .16s cubic-bezier(.2,1.3,.4,1) both,ov .3s 2.55s ease-in both}#vs.on i{animation:zo .4s .5s both,fd .2s 2.5s forwards}#vs.on p{animation:zo .4s .8s both,fd .2s 2.5s forwards}@keyframes sl{from{transform:translateX(-110%)}}@keyframes sr{from{transform:translateX(120%)}}@keyframes ou{to{transform:translateX(-110%)}}@keyframes ov{to{transform:translateX(120%)}}@keyframes zo{from{opacity:0;scale:3}}@keyframes fd{to{opacity:0}}
#msg.pop{animation:pop .5s cubic-bezier(.2,1.6,.4,1)}#msg.big{font-size:min(25vw,130px);white-space:nowrap;line-height:.9}@keyframes pop{from{transform:scale(2.6);opacity:0}}
#toast{position:fixed;""")
r("function say(t,c='#fff'){$('msg').textContent=t;","function say(t,c='#fff',big){const m=$('msg');m.classList.toggle('big',!!big);m.classList.remove('pop');void m.offsetWidth;m.classList.add('pop');m.textContent=t;")
r("#hint:not(:empty)+#msg{","#msg.big{font-size:90px}#hint:not(:empty)+#msg{")
r("$('hint').textContent='';$('msg').textContent='';","""$('hint').textContent='';$('msg').textContent='';{const v=$('vs'),q=v.querySelectorAll('b,span,p'),h=o.duo&&S.riv&&S.riv[race.on];q[0].textContent=o.duo?(S.name||'Você'):'Você';q[1].textContent=carName(mk);q[2].textContent=race.on;q[3].textContent=o.duo?CARS[ok.c].name:carName(ok);q[4].textContent=net.sr&&o.duo&&(net.sr.a||net.sr.b)?'Série: '+net.sr.a+' x '+net.sr.b:h?'Séries vencidas: '+h.w+' x '+h.l:o.boss!=null?BOSS[o.boss][2]:'';v.classList.remove('on');void v.offsetWidth;if(!calm)v.classList.add('on');clearTimeout(v.t);v.t=setTimeout(()=>v.classList.remove('on'),3000)}burst(300,.7,.7);""")
r("else if(k)beep(520)","else if(k){beep(520);say(4-k,'#ffcf5c',1);r.mt=.5;thump(1);burst(160,.3,.8);buzz(45);r.pu=.45}")
r("if(k==4){beep(980,.4);r.ph='run';say('Vai!','#6dff9c')}","if(k==4){beep(980,.4);r.ph='run';say('VAI!','#6dff9c',1);r.mt=.8;r.pu=1;r.jet=1.1;burst(900,2.4,.6,'bandpass');burst(220,.9,1);buzz([60,30,140]);if(!calm){const f=$('flash');f.style.transition='none';f.style.opacity=.3;requestAnimationFrame(()=>requestAnimationFrame(()=>{f.style.transition='opacity .45s';f.style.opacity=0}))}}")
r(" if(r.ph=='stage'&&r.t>r.green-3.4&&!calm){"," if(r.jet>0&&!calm){r.jet-=dt;for(const z of[-6.2,6.2])for(let i=0;i<2;i++)puff(13+rnd(-.2,.2),.5,z+rnd(-.2,.2),rnd(-.6,.6),rnd(8,13),rnd(-.7,.7),rnd(.3,.55),.7,rnd(1.2,2.2),['#ff8a1c','#ffc04a','#ff4a0c'][Math.random()*3|0],1,.7)}\n if(r.pu>0)r.pu=Math.max(0,r.pu-dt*1.9);if(r.ph=='stage'&&r.t>r.green-2.6&&!r.ri&&AC){r.ri=1;riser(r.green-r.t)}\n if(r.ph=='stage'&&r.t>r.green-3.4&&!calm){")
r("function thump(v){","""function riser(len){const t=AC.currentTime,n=AC.createBufferSource(),f=AC.createBiquadFilter(),g=AC.createGain(),o=AC.createOscillator(),h=AC.createGain();n.buffer=eng.nb;n.loop=true;f.type='bandpass';f.Q.value=2.5;f.frequency.setValueAtTime(180,t);f.frequency.exponentialRampToValueAtTime(3200,t+len);g.gain.setValueAtTime(.001,t);g.gain.exponentialRampToValueAtTime(.3,t+len);g.gain.linearRampToValueAtTime(0,t+len+.05);o.type='sawtooth';o.frequency.setValueAtTime(48,t);o.frequency.exponentialRampToValueAtTime(130,t+len);h.gain.setValueAtTime(.001,t);h.gain.exponentialRampToValueAtTime(.12,t+len);h.gain.linearRampToValueAtTime(0,t+len+.05);n.connect(f);f.connect(g);g.connect(eng.out);o.connect(h);h.connect(eng.out);n.start(t);o.start(t);n.stop(t+len+.1);o.stop(t+len+.1)}
function thump(v){""")
r("cam.fov+=(fov-cam.fov)*(intro?1:.12);","if(r.pu>0&&!calm&&!intro)fov-=r.pu*13;if(go<0&&r.t>r.green-2.4&&!calm)fov-=5*cl((r.t-r.green+2.4)/2.4,0,1);cam.fov+=(fov-cam.fov)*(intro?1:r.pu>.2?.4:.12);")
r("const sk=calm?0:(p.dead?.02:","const sk=calm?0:(r.pu>0?.05*r.pu:0)+(p.dead?.02:")
# ---------- carros novos (originais) ----------
r("""ex:[.5,-.5],spoil:1,wheel:0}];""","""ex:[.5,-.5],spoil:1,wheel:0},
{id:'tatu',gh:.42,rl:.2,nl:.2,lift:.12,tum:.1,rack:1,name:'Tatu E3 Elétrico',tag:'Utilitário blindado, torque na hora',hp:680,kg:2600,red:6400,gears:4,cyl:-1,L:4.9,W:1.16,R:.46,tw:.3,wf:.8,wr:.18,sm:3,
 belt:[[0,1.05],[.2,1.2],[.62,1.15],[.9,1.05],[1,.9]],top:[[0,1.3],[.12,1.65],[.33,1.8],[.5,1.8],[.65,1.55],[.78,1.25],[1,.95]],w:[[0,.95],[.5,1],[1,.92]],rw:.7,ws:[.55,.74],rg:[.1,.25],sg:[.2,.7],pil:[.4],door:[.4,.68],hl:{z:.6,y:.9,w:.2,h:.05,n:3},tl:{z:.58,y:1.05,w:.2,h:.05,n:4},ex:[],wheel:3},
{id:'jag',gh:.19,rl:.09,nl:.05,lift:.03,name:'Jaguatirica V12',tag:'SUV cupê de luxo, som de V12',hp:710,kg:2030,red:8200,gears:5,cyl:6,L:4.85,W:1.12,R:.41,tw:.3,wf:.8,wr:.18,sm:3,
 belt:[[0,.95],[.2,1.02],[.62,.96],[.9,.85],[1,.7]],top:[[0,1.02],[.12,1.28],[.33,1.42],[.5,1.43],[.65,1.22],[.78,.98],[1,.74]],w:[[0,.9],[.5,1],[1,.86]],rw:.62,ws:[.55,.74],rg:[.1,.25],sg:[.2,.7],pil:[.4],door:[.4,.68],hl:{z:.6,y:.72,w:.2,h:.05,n:3},tl:{z:.58,y:.88,w:.2,h:.05,n:4},ex:[.5,.36,-.36,-.5],spoil:1,wheel:1}];""")
r("[0,3,1,4,9,11,7,5,1,3][i]","[0,3,1,4,9,11,7,5,1,3,6,8][i]")
r("wh:[0,0,1,0,1,0,0,0,0,0][i],wc:[1,0,1,2,1,1,3,0,1,3][i]","wh:[0,0,1,0,1,0,0,0,0,0,3,1][i],wc:[1,0,1,2,1,1,3,0,1,3,0,1][i]")
r("const COLORS=[","const COLORS=[") ; r("fin:0,wh:","fin:i==10?2:0,wh:")
r(" // escapamentos",""" // bagageiro, barra de luz e estribos do utilitário
 if(c.rack){const top=x=>{const h=hit([...solid,ms.glass],V(x,4,.25),V(0,-1,0));return h?h.point.y:c.ft(.5)},x0=-1.05,x1=.15,ya=Math.max(top(x0),top(x1),top(-.45))+.075,bar=(g,x,y,z,m=S1.wiper)=>mesh(g,m,x,y,z,B);for(const z of[.56,-.56]){const q=bar(new T.CapsuleGeometry(.022,x1-x0,6,10),(x0+x1)/2,ya,z);q.rotation.z=PI/2;for(const x of[x0+.06,(x0+x1)/2,x1-.06])bar(box(.05,.12,.03),x,ya-.06,z)}for(let i=0;i<5;i++){const q=bar(new T.CapsuleGeometry(.014,1.08,4,8),x0+.1+i*(x1-x0-.2)/4,ya,0);q.rotation.x=PI/2}
  bar(box(.07,.075,1.0),x1+.05,ya+.03,0);const lb=mesh(box(.02,.04,.92),S1.head,x1+.09,ya+.03,0,B);const w=mkWheel(c,k);w.scale.setScalar(.72);w.rotation.x=PI/2;w.position.set(x0+.42,ya+.12,0);B.add(w);
  for(const s of[1,-1]){const q=bar(new T.CapsuleGeometry(.045,1.35,6,10),.05,.33,s*(c.W*.98));q.rotation.z=PI/2}const f=hit(solid,V(3.4,.62,0),V(-1,0,0)),fx_=f?f.point.x:c.L/2;for(const y of[.52,.74]){const q=bar(new T.CapsuleGeometry(.03,.95,6,10),fx_+.09,y,0);q.rotation.x=PI/2}for(const z of[.34,-.34])bar(box(.05,.4,.05),fx_+.08,.6,z)}
 // escapamentos""")
r("const f1=cyl==8?72","if(cyl<0){for(let q=0;q<N;q++){const a=2*PI*q/N*14;d[q]=.5*Math.sin(a*6)+.3*Math.sin(a*11+.5)+.16*Math.sin(a*24)+.05*(Math.random()*2-1)}return EB[k]=b}\n const f1=cyl==8?72")
r("per=N/14/cyl,","per=N/14/Math.abs(cyl),");r("off=Array.from({length:cyl}","off=Array.from({length:Math.max(0,cyl)}")
r("for(const e of c.c.ex){const X=","for(const e of c.c.ex.length?c.c.ex:[.4,-.4]){const X=")
r("if(p.g>1&&p.r>.9)race.flame","if(p.g>1&&p.r>.9&&meCar.c.ex.length)race.flame");r("if(q=='Perfeita')race.flame=.32;","if(q=='Perfeita'&&meCar.c.ex.length)race.flame=.32;")

# ================= OFICINA =================
r("function build(hp,kg,k,u,D){","function build(hp,kg,k,u,D,gr=1,gt=0){")
r("vg.push(v1*Math.pow(vt/v1,Math.pow(q,.82)))","vg.push(gr*v1*Math.pow(vt/v1,Math.pow(q,.82)))")
r("hp=k.hp*(1+.09*u.motor+.08*u.turbo),kg=k.kg*(1-.03*u.peso);return build(hp,kg,k,u,D)}","hp=k.hp*(1+.09*u.motor+.08*u.turbo+.04*(u.ecu||0)+.03*(u.esc||0)),kg=k.kg*(1-.03*u.peso);return build(hp,kg,k,u,D,1+.03*(c.gr||0),c.gr||0)}")
r("{pneu:2,cambio:2,nitro:0},D);","{pneu:2,cambio:2,nitro:0,cil:1},D);")
r("mu:.98+.08*u.pneu+","gt,nch:1+(u.cil||0),cool:1-.09*(u.inter||0),mu:.98+.08*u.pneu+.035*(u.susp||0)+")
r("nos:s.nos,nosOn:0,","nos:s.nos,ch:(s.nch||1)-1,nqs:[],nosOn:0,")
r("p.nos-=dt;if(p.nb)p.heat+=dt*.55}","p.nos-=dt;if(p.nb)p.heat+=dt*.55*(s.cool||1);if(p.nos<=0&&p.ch>0){p.ch--;p.nos=s.nos;p.nosOn=0;p.nb=0}}")
r("p.heat+=dt*(.62+(p.r-1)*3)","p.heat+=dt*(.62+(p.r-1)*3)*(s.cool||1)")
r("p.nosOn=1;p.nq=q;","p.nosOn=1;p.nqs.push(q);p.nq=Math.round(p.nqs.reduce((a,b)=>a+b,0)/p.nqs.length);")
r("nosOn:o.no?1:0,nos:o.no?1:0,","nosOn:o.no?1:0,nos:o.no?1:0,ch:0,")
r("cambio:o.diff*2,nitro:0},LEN)","cambio:o.diff*2,nitro:0,cil:Math.min(mk.up.cil||0,o.diff)},LEN)")
r("b.classList.toggle('hot',!!ok);","b.classList.toggle('hot',!!ok);const nl=p.ch+(p.nosOn?0:1);b.disabled=!!p.nosOn;if(b.nl!==nl){b.nl=nl;b.innerHTML='Nitro<small>'+(nl>1?nl+' cargas':nl?'1 carga':'vazio')+'</small>'}")
r("#bNos:disabled{","#bNos small{display:block;font-size:13px;line-height:1}#bNos:disabled{")
r("Só tem uma carga.","Cada aperto gasta uma carga.")
r("Só o piloto decide.'","Dois nitros para cada. Só o piloto decide.'")
r("const UPS=[['motor','Motor'],['turbo','Turbo'],['cambio','Câmbio'],['pneu','Pneus'],['peso','Alívio de peso'],['nitro','Nitro']],COST=[1000,2000,3500,6000,9000];",
"""const UPS=[['motor','Motor','+9% de potência'],['turbo','Turbo','+8% de potência'],['ecu','Injeção e chip','+4% de potência'],['esc','Escapamento esportivo','+3% de potência'],['inter','Radiador e intercooler','Aguenta mais tempo no vermelho'],['cambio','Câmbio','Troca mais rápida'],['pneu','Pneus','Patina menos na largada'],['susp','Suspensão de arrancada','Mais tração'],['peso','Alívio de peso','3% mais leve'],['nitro','Duração do nitro','Cada carga dura mais 0,3 s'],['cil','Reserva de nitro','Mais uma carga por corrida']],COST=[1000,2000,3500,6000,9000],CCIL=[3000,7000,12000],costOf=(k,l)=>k=='cil'?CCIL[l]:COST[l]*(k=='ecu'||k=='esc'||k=='inter'||k=='susp'?.6:1),upMax=k=>k=='cil'?3:5,UP0=()=>Object.fromEntries(UPS.map(q=>[q[0],0]));""")
r("up:{motor:0,turbo:0,cambio:0,pneu:0,peso:0,nitro:0}","up:UP0(),kit:0,low:0,tint:0,sc:0,gr:0,wl:0,nc:''")
r("S=Object.assign(S,o);","S=Object.assign(S,o);S.cars=S.cars.map((k,i)=>{const d=defCfg(i);return{...d,...k,up:{...d.up,...k.up}}});")
r("()=>UPS.map(([k,n])=>{const l=c.up[k];return`<div class=\"up\"><span>${n}</span><button data-up=\"${k}\" ${l>=5||S.cash<COST[l]?'disabled':''}>${l>=5?'Máximo':COST[l].toLocaleString('pt-BR')}</button><div class=\"pips\">${[0,1,2,3,4].map(i=>","()=>'<p class=\"lab\">Relação do câmbio, grátis</p>'+cards('gr',['Curta<small>Até 500 cv</small>','Original','Longa<small>Acima de 800 cv</small>'],c.gr+1)+UPS.map(([k,n,t])=>{const l=c.up[k],mx=upMax(k);if(k=='esc'&&!CARS[c.c].ex.length)n='Bateria de alta descarga';return`<div class=\"up\"><span>${n}<small style=\"display:block;font-weight:400;opacity:.75\">${t}</small></span><button data-up=\"${k}\" ${l>=mx||S.cash<costOf(k,l)?'disabled':''}>${l>=mx?'Máximo':costOf(k,l).toLocaleString('pt-BR')}</button><div class=\"pips\">${[...Array(mx).keys()].map(i=>")
r("if(l<5&&S.cash>=COST[l]){S.cash-=COST[l];c.up[d.up]++;","if(l<upMax(d.up)&&S.cash>=costOf(d.up,l)){S.cash-=costOf(d.up,l);c.up[d.up]++;")
r("['col','st','cal','ne'].includes(k)?d[k]:+d[k];","['col','st','cal','ne','nc'].includes(k)?d[k]:k=='gr'?+d[k]-1:+d[k];")
r("const TABS=['Carro','Cor','Rodas','Potência','Detalhes'];","const TABS=['Carro','Cor','Rodas','Turbinar','Detalhes','Visual'];")
r("placeholder=\"${CARS[S.cur].name}\"><p class=\"lab\"><label for=\"pl\">Placa</label></p><input class=\"txt\" id=\"pl\" maxlength=\"8\" autocomplete=\"off\">`]","placeholder=\"${CARS[S.cur].name}\"><p class=\"lab\"><label for=\"pl\">Placa</label></p><input class=\"txt\" id=\"pl\" maxlength=\"8\" autocomplete=\"off\">`,\n ()=>'<p class=\"lab\">Kit de carroceria</p>'+cards('kit',['Original','Pista','Competição'],c.kit)+'<p class=\"lab\">Altura</p>'+cards('low',['Original','Rebaixado','No chão'],c.low)+'<p class=\"lab\">Entrada de ar no capô</p>'+cards('sc',['Sem','Com'],c.sc)+'<p class=\"lab\">Vidros</p>'+cards('tint',['Original','Fumê','Preto'],c.tint)+'<p class=\"lab\">Cor do fogo do nitro</p>'+sw('nc',['#3f6bff','#a24bff','#2fe07a','#ff7a1c','#ff3f8e'],c.nc||'#3f6bff')]")
# rodas
r("'Clássica','Malha'],WCOL=['#34363a','#b9bdc2','#f1f1ef','#b08a3c','#c4161c','#5b4636'];","'Clássica','Malha','Estrela dupla','Raio em Y','Lâmina','Aero fechada','Perfurada','Pétala'],WCOL=['#34363a','#b9bdc2','#f1f1ef','#b08a3c','#c4161c','#5b4636','#0f1012','#1d4fc0','#6d3bb8','#2a9d58'];")
r("shp([[.012,.03],[-.05,r],[-.07,r],[-.01,.03]])]]][kind]}","""shp([[.012,.03],[-.05,r],[-.07,r],[-.01,.03]])]],
 [5,[shp([[-.004,.05],[-.088,r],[-.056,r],[.012,.05]]),shp([[.004,.05],[.088,r],[.056,r],[-.012,.05]])]],
 [7,[shp([[-.012,.03],[-.013,r*.55],[-.075,r],[-.05,r],[0,r*.68],[.05,r],[.075,r],[.013,r*.55],[.012,.03]])]],
 [9,[shp([[-.02,.03],[.012,r*.4],[.075,r*.8],[.15,r*.985],[.2,r*.96],[.11,r*.7],[.045,r*.38],[.02,.03]])]],
 [6,[shp([[-.022,.05],[-.115,r*.86],[-.06,r*.985],[.06,r*.985],[.115,r*.86],[.022,.05]])]],
 [1,[(()=>{const s=new T.Shape();s.absarc(0,0,r,0,PI*2);const H=(n,q,a,o)=>{for(let i=0;i<n;i++){const t=(i+o)/n*PI*2,h=new T.Path();h.absarc(Math.cos(t)*q,Math.sin(t)*q,a,0,PI*2,true);s.holes.push(h)}};H(14,r*.83,r*.12,0);H(14,r*.57,r*.075,.5);H(7,r*.35,r*.055,0);return new T.ExtrudeGeometry(s,{depth:.018,bevelEnabled:true,bevelSize:.004,bevelThickness:.006,bevelSegments:2,curveSegments:20})})()]],
 [5,[(()=>{const s=new T.Shape();s.moveTo(-.03,.03);s.bezierCurveTo(-.05,r*.4,-.125,r*.55,-.1,r*.96);s.quadraticCurveTo(0,r*1.02,.1,r*.96);s.bezierCurveTo(.125,r*.55,.05,r*.4,.03,.03);const h=new T.Path();h.absellipse(0,r*.72,.034,r*.16,0,PI*2,true);s.holes.push(h);return new T.ExtrudeGeometry(s,{depth:.026,bevelEnabled:true,bevelSize:.007,bevelThickness:.011,bevelSegments:3,curveSegments:14})})()]]][kind]}""")
r("if(k.wh==4)cy(.1,.115,.02,rm,h*.6);","if(k.wh==4)cy(.1,.115,.02,rm,h*.6);if(k.wl){mesh(new T.TorusGeometry(ri+.004,.013,12,56),k.wl==1?M.chr:std(k.cal,.3,.2),0,0,h*.92,g)}")
r("aria-label=\"Cor ${i+1}\"></button>`).join('')+'</div><p class=\"lab\">Pinça","aria-label=\"Cor ${i+1}\"></button>`).join('')+'</div>'+(c.wh?'<p class=\"lab\">Borda da roda</p>'+cards('wl',['Igual','Cromada','Cor da pinça'],c.wl):'')+'<p class=\"lab\">Pinça")
r("k.wh=Math.random()*6|0;k.wc=Math.random()*5|0;","k.wh=Math.random()*WHEELS.length|0;k.wc=Math.random()*WCOL.length|0;k.kit=Math.random()*3|0;k.low=Math.random()*2|0;")
r("k.wh=[4,2,4,1,0,5,3,1][i]","k.kit=i>2?1+(i>5):0;k.low=i%3;k.wh=[4,2,8,1,7,6,9,11][i]")
r("'dec','nick','pl','up'];","'dec','nick','pl','up','kit','low','tint','sc','gr','wl','nc'];")
r("k.wh=cl(o.wh|0,0,5);k.wc=cl(o.wc|0,0,5);","k.wh=cl(o.wh|0,0,WHEELS.length-1);k.wc=cl(o.wc|0,0,WCOL.length-1);for(const q of['kit','low','tint','wl'])k[q]=cl(o[q]|0,0,2);k.sc=o.sc?1:0;k.gr=cl(o.gr|0,-1,1);k.nc=hex(o.nc,'');if(o.up)for(const q in k.up)k.up[q]=cl(o.up[q]|0,0,upMax(q));")
# peças na carroceria
r("ms.body=","ms.body=") if False else None
r(" // aerofólio\n",""" // kit: lâmina dianteira, saias e difusor seguindo o contorno do carro
 const gy=x=>{const h=hit(solid,V(x,-1,0),V(0,1,0));return h?cl(h.point.y,.1,.45):.16+(c.lift||0)};
 if(k.kit){const e=k.kit==2?.1:.05,slab=(pts,y,t,m)=>{const s=new T.Shape();pts.forEach((p,i)=>i?s.lineTo(p[0],-p[1]):s.moveTo(p[0],-p[1]));const q=new T.ExtrudeGeometry(s,{depth:t,bevelEnabled:true,bevelSize:.004,bevelThickness:.004,bevelSegments:1});q.rotateX(-PI/2);const o=mesh(q,m,0,y,0,B);o.castShadow=true;return o};
  const yf=gy(FX-.45),yh=yf+.13,f=[],zs=[-.84,-.72,-.55,-.35,-.15,0,.15,.35,.55,.72,.84];for(const z of zs){const h=hit(solid,V(4,yh,z*c.W),V(-1,0,0));f.push([(h?h.point.x:FX-.3)+e,z*c.W*(1+e*.5)])}slab([[FX-.75,-.8*c.W],...f,[FX-.75,.8*c.W]],yf-.012,.014,S1.wiper);
  if(k.kit==2)for(const s of[1,-1]){const z=s*.8*c.W,h=hit(solid,V(4,yh+.1,z),V(-1,0,0));if(h){const w=mesh(box(.22,.012,.12),S1.wiper,h.point.x-.06,yh+.12,z+s*.05,B);w.rotation.set(s*.12,0,.2)}}
  const xa=uv2x(c,c.wr)+c.R*1.2,xb=uv2x(c,c.wf)-c.R*1.2,ys=gy((xa+xb)/2);for(const s of[1,-1]){const o=[],n=8;for(let i=0;i<=n;i++){const x=lp(xa,xb,i/n),h=hit(solid,V(x,ys+.09,s*3),V(0,0,-s));o.push([x,(h?h.point.z:s*c.W*.9)+s*(.03+e*.45*(1-i/n*.5))])}slab([[xa,s*c.W*.6],...o,[xb,s*c.W*.6]],ys+.0,.02,S1.wiper);if(k.kit==2)slab([o[0],...o.slice(1),...o.slice().reverse().map(p=>[p[0],p[1]-s*.012])],ys+.021,.006,calM)}
  const yr=gy(RX+.4),hr=hit(solid,V(-4,yr+.1,0),V(1,0,0)),xr=hr?hr.point.x:RX;mesh(box(.42,.014,c.W*1.35),S1.wiper,xr+.19,yr+.0,0,B);for(let i=-3;i<=3;i++)mesh(box(.3,.1+.03*k.kit,.012),S1.wiper,xr+.14,yr+.05,i*c.W*.19,B)}
 if(k.sc){const x=FX-1.0,al=Object.values(ms),h=k.kit==3?null:hit(al,V(x,3,.05),V(0,-1,0)),h2=hit(al,V(x-.34,3,.05),V(0,-1,0));if(h){const y0=h.point.y,a=h2?Math.atan2(h2.point.y-y0,-.34):PI,s=new T.Shape();s.moveTo(.06,-.02);s.lineTo(.085,.075);s.quadraticCurveTo(-.08,.105,-.4,-.0);s.lineTo(-.4,-.03);const q=new T.ExtrudeGeometry(s,{depth:.36,bevelEnabled:true,bevelSize:.012,bevelThickness:.014,bevelSegments:3,curveSegments:14});q.translate(0,0,-.18);const o=new T.Group();o.position.set(x,y0,0);o.rotation.z=a-(a>0?PI:-PI);B.add(o);mesh(q,O(new T.MeshPhysicalMaterial({color:k.col,clearcoat:1,envMapIntensity:1.2,...fin})),0,0,0,o).castShadow=true;const m=mesh(box(.012,.06,.31),M.blk,.083,.037,0,o);m.rotation.z=-.25}}
 if(k.tint){const g2=O(S1.glass.clone());g2.opacity=k.tint==2?.94:.8;ms.glass.material=g2}
 G.lo=[0,.03,.055][k.low||0];
 // aerofólio
""")
r("G.fl=[];for(const[l,e,cc","B.position.y=-[0,.03,.055][k.low||0];G.fl=[];for(const[l,e,cc")
r("car.B.position.y=car.ac*.012+","car.B.position.y=-(car.lo||0)+car.ac*.012+")
r("'#3f6bff',1,.8)}","c.k.nc||'#3f6bff',1,.8)}")
r("window.__g={","window.__g={cfg,CARS_:CARS,cleanCfg,setTab:i=>{tab=i;opts()},")

r("(g>=0?'na frente ':'atrás ')+fx(Math.abs(g))","(g>=0?'na frente ':p.dr>.35?'vácuo ':'atrás ')+fx(Math.abs(g))")
r("if(p.dr)P*=1+.035*p.dr;","if(p.dr)P*=1+.035*p.dr;if(s.gt)P*=1-s.gt*.2*(1-cl(p.v/52,0,2));if(p.g==s.n&&p.r>1.01)P*=.12;")
r("p.hm=Math.max(p.hm,p.heat);","if(p.g==s.n)p.heat=Math.min(p.heat,.85);p.hm=Math.max(p.hm,p.heat);")
r("opts()}};\n$('opts').onclick","opts();const q=$('tabs').querySelector('.on');q&&q.scrollIntoView({block:'nearest',inline:'center'})}};\n$('opts').onclick")
s=s.replace('</style>','#tabs button{padding-left:8px!important;padding-right:8px!important;font-size:15px!important}</style>',1)

# ================= MOTORES =================
r("const COLORS=[","""CARS.push({...CARS[8],id:'cas',two:1,gh:-.02,rl:.03,nl:-.03,name:'Cascavel V10',tag:'Aspirado, grita até 9.000 giros',hp:860,kg:1430,red:9000,gears:6,cyl:10,L:4.58,W:1.15,ex:[.2,.08,-.08,-.2]},
{...CARS[8],id:'saci',two:0,gh:.05,rl:.03,nl:0,name:'Saci Rotativo Turbo',tag:'Leve, ronco picotado, espirro alto',hp:780,kg:1170,red:9500,gears:5,cyl:6,L:4.3,W:1.09,R:.37,ex:[.42]},
{...CARS[8],id:'cur',two:0,gh:.1,rl:.02,nl:.1,lift:.02,name:'Curupira V8 Compressor',tag:'Bruto de arrancada, assobio de compressor',hp:1250,kg:1720,red:6800,gears:5,cyl:8,L:4.95,W:1.14,R:.42,ex:[.46,.36,-.36,-.46]},
{...CARS[8],id:'boi',two:1,gh:.0,rl:.02,nl:-.01,name:'Boitatá W16 Quadriturbo',tag:'O mais forte da garagem',hp:1600,kg:1980,red:7100,gears:7,cyl:16,L:4.8,W:1.18,R:.42,ex:[.1,0,-.1]});
const COLORS=[""")
r("7,5,1,3,6,8][i]","7,5,1,3,6,8,4,7,3,5][i]");r("0,3,1][i],wc:[1,0,1,2,1,1,3,0,1,3,0,1][i]","0,3,1,8,7,6,10][i],wc:[1,0,1,2,1,1,3,0,1,3,0,1,6,2,1,3][i]")
r("st:'',ne:'',dec:1","st:i==14?'#c4161c':'',ne:'',dec:1");r("kit:0,low:0,tint:0,sc:0,","kit:i>11?1+(i==13||i==14):0,low:i>11?1:0,tint:0,sc:i==14?1:0,bv:0,")
r("pl:'GRW-0'+(911-i*77)","pl:i<12?'GRW-0'+(911-i*77):'GRW-'+(1000+i*173)")
r("'gr','wl','nc'];","'gr','wl','nc','bv'];");r("['kit','low','tint','wl']","['kit','low','tint','wl','bv']")
r("k.name+`<small>${k.tag}</small>`","k.name+`<small>${k.hp.toLocaleString('pt-BR')} cv. ${k.tag}</small>`")
# perfil de som por carro: n cilindros, f ressonância, u irregularidade, d distorção, k decaimento, tb turbo, wh compressor, pop estouros
r("function engBuf(cyl,rpm){const k=cyl+'_'+rpm;","""const PROF={gt:{n:6,f:118,u:.6,tb:1},trio:{n:4,f:98,u:.8,tb:2},caixa:{n:4,f:112,u:1.2,d:2.1},pulga:{n:3,f:84,u:.6,tb:1,ht:1.35},bola:{n:4,f:138,u:.5,d:1.9},joana:{n:4,f:86,u:2.6,k:1.3},trov:{n:8,f:70,u:1,pop:1},kat:{n:6,f:104,u:.2,d:1.8,tb:2,ht:.85},fag:{n:12,f:152,u:.3,k:1.2,pop:1},uru:{n:8,f:80,u:.8,tb:1},tatu:{n:-1},jag:{n:12,f:122,u:.5},cas:{n:10,f:176,u:.7,d:2.2,pop:1},saci:{n:6,f:205,u:3.4,d:3,k:1.5,tb:2,ht:1.1,pop:1},cur:{n:8,f:58,u:1.5,d:2.6,k:.8,wh:1,pop:1},boi:{n:16,f:90,u:.9,d:1.7,k:.8,tb:3,ht:.8}};
const prof=c=>{if(typeof c=='number')return{id:c,n:c,u:1,f:c==8?72:c==6?118:c==3?82:96};const p=PROF[c.c.id],t=c.k.up.turbo;return{id:c.c.id,u:1,...p,tb:p.n<0?0:c.k.bv&&(p.tb||t)?c.k.bv:p.tb||(t?1:0),tv:.75+.07*t}};
function bov(P,vol,pan){if(!AC||!eng)return;const t=AC.currentTime,out=AC.createGain(),ps=AC.createStereoPanner?AC.createStereoPanner():null,h=P.ht||1;out.gain.value=vol*(P.tv||.8);if(ps){ps.pan.value=pan||0;out.connect(ps);ps.connect(eng.out)}else out.connect(eng.out);
 const nz=(f0,f1,a,len,q,v)=>{const n=AC.createBufferSource(),f=AC.createBiquadFilter(),g=AC.createGain();n.buffer=eng.nb;f.type='bandpass';f.Q.value=q;f.frequency.setValueAtTime(f0*h,a);f.frequency.exponentialRampToValueAtTime(f1*h,a+len);g.gain.setValueAtTime(.001,a);g.gain.exponentialRampToValueAtTime(v,a+.006);g.gain.setTargetAtTime(.0001,a+len*.3,len*.24);n.connect(f);f.connect(g);g.connect(out);n.start(a,Math.random());n.stop(a+len+.02)};
 const tn=(f0,f1,a,len,v)=>{const o=AC.createOscillator(),g=AC.createGain();o.type='triangle';o.frequency.setValueAtTime(f0*h,a);o.frequency.exponentialRampToValueAtTime(f1*h,a+len);g.gain.setValueAtTime(v,a);g.gain.exponentialRampToValueAtTime(.001,a+len);o.connect(g);g.connect(out);o.start(a);o.stop(a+len+.02)};
 if(P.tb==2){let a=t;for(let i=0;i<8;i++){const v=Math.pow(.86,i);nz(2500-i*110,1300,a,.055,1.3,5.5*v);tn(1050-i*50,480,a,.045,.4*v);a+=.036+i*.0052}}
 else{const b=P.tb==3;nz(5200,b?1300:1900,t,b?.75:.48,.9,3.4);nz(9000,4200,t,.24,.7,1.5);tn(2600,b?520:900,t,b?.45:.28,.24);if(b)nz(800,300,t,.55,.8,2.4)}}
function pops(vol){if(!AC||!eng)return;for(let i=0,a=60;i<4;i++){a+=rnd(35,95);setTimeout(()=>burst(rnd(900,2200),rnd(.05,.09),vol*rnd(.5,1),'bandpass'),a)}}
let rvT=0;function revv(){audio();if(!AC)return;clearInterval(rvT);const k=cfg(),G={c:CARS[k.c],k},t0=performance.now(),red=G.c.red;rvT=setInterval(()=>{const t=(performance.now()-t0)/1000,on=t<.75||t>1.15&&t<2.1,r=t<.75?.18+.7*t/.75:t<1.15?.88-.9*(t-.75):t<2.1?.52+.5*Math.min(1,(t-1.15)/.7):Math.max(.15,1.02-.8*(t-2.1));if(t>3.1||mode=='race'){clearInterval(rvT);if(mode!='race')eng.me.g.gain.setTargetAtTime(0,AC.currentTime,.08);return}eng.me.set(red*r,on,G,.4,0)},30)}
function engBuf(P,rpm){const cyl=P.n,k=P.id+'_'+rpm;""")
r("(cyl==8?[0,.22,-.1,.15,0,-.2,.12,-.08][i]:((i*37)%7-3)*.018)*per,a:1-((i*53)%9)*.028","(P.u||1)*(cyl==8?[0,.22,-.1,.15,0,-.2,.12,-.08][i]:((i*37)%7-3)*.018)*per,a:1-((i*53)%9)*.028*Math.min(3,P.u||1)")
r("const f1=cyl==8?72:cyl==6?118:cyl==3?82:96,","const f1=P.f||96,dk=P.k||1,")
r("a*(Math.exp(-t*(hi?120:62))","a*(Math.exp(-t*dk*(hi?120:62))");r(".62*Math.exp(-t*(hi?190:120))",".62*Math.exp(-t*dk*(hi?190:120))")
r("Math.tanh((d[q]-av)*1.5)","Math.tanh((d[q]-av)*(P.d||1.5))")
r("if(cyl!=o.cyl){o.cyl=cyl;","const P=o.P&&o.src===cyl?o.P:(o.src=cyl,o.P=prof(cyl));if(P.id!=o.cyl){o.cyl=P.id;o.sp=0;")
r("q.buffer=engBuf(cyl,R0)","q.buffer=engBuf(P,R0)")
r("w.frequency.setTargetAtTime(1500+rpm*1.05,t,.12);wg.gain.setTargetAtTime(gas?cl((rpm-3200)/9e4,0,.045):0,t,.15);","""{const dt=Math.min(.1,t-(o.lt||t));o.lt=t;const was=o.sp||0;if(gas)o.sp=was+(cl((rpm-1800)/3600,0,1)-was)*(1-Math.exp(-dt*3.2));else{if(o.pg&&vol>.02){if(P.tb&&was>.3)bov(P,vol*1.15*was,pan);if(P.pop&&rpm>3500&&o==eng.me)pops(vol*.9)}o.sp=was*Math.exp(-dt*9)}o.pg=gas;
  if(P.wh){w.type='sawtooth';w.frequency.setTargetAtTime(rpm*.36,t,.03);wg.gain.setTargetAtTime((gas?.075:.03)*cl(rpm/6000,.15,1),t,.05)}else{w.type='sine';w.frequency.setTargetAtTime((1500+rpm*1.05)*(P.ht||1),t,.12);wg.gain.setTargetAtTime(P.tb?o.sp*.085*(P.tv||.8):0,t,.08)}}""")
r("eng.op.set(Math.max(700,o.op.rpm),true,","eng.op.set(Math.max(700,o.op.rpm),o.op.gas!==false,")
r("meCar.c.cyl,cl(p.v/60","meCar,cl(p.v/60");r("cyl:opCar.c.cyl}})","cyl:opCar,gas:!((r.op||r.sh||{}).cut>0)}})")
r("else if('up'in d){","else if('rev'in d){revv();return}else if('up'in d){")
r("()=>cards('car',","()=>'<button class=\"txt\" data-rev=\"1\" style=\"width:100%;margin-bottom:10px\">Ouvir o motor</button>'+cards('car',")
r("c.gr+1)+UPS.map(","c.gr+1)+(PROF[CARS[c.c].id].tb||c.up.turbo?'<p class=\"lab\">Descarga do turbo, toque para ouvir</p>'+cards('bv',['Original','Espirro','Metralhada'],c.bv||0):'')+UPS.map(")
r("save();opts(1);if(('col'","save();if('bv'in d){audio();AC&&bov(prof({c:CARS[c.c],k:c}),.5,0);opts(1);return}opts(1);if(('col'")
r("window.__g={cfg,","window.__g={cfg,bov,prof,revv,burst,")
r('g.gain.setTargetAtTime(vol*(gas?1:.5),t,.035)','g.gain.setTargetAtTime(vol*(gas?1:P.tb?.36:.5),t,.035)')

# ================= MEXIDOS DE ARRANCADA =================
r("const COLORS=[","""for(const[b,id,name,tag,hp,kg,red,gears,cyl]of[[9,'urua','Urubu Arrancada','SUV cupê aliviado, compressor no capô',1350,1720,7000,5,8],[2,'caia','Tijolinho Arrancada','Hatch quadrado, turbo de caminhão',720,820,8200,5,4],[5,'joaa','Joaninha Arrancada','Clássica, motor boxer bravo',640,740,7400,4,4],[6,'trva','Trovão Arrancada','V8 de pista, só anda em linha reta',1480,1390,7200,4,8]]){const q={...CARS[b],id,name,tag,hp,kg,red,gears,cyl,ex:[],drag:1};delete q.def;delete q.decg;CARS.push(q)}
const COLORS=[""")
r("boi:{n:16,","urua:{n:8,f:64,u:1.1,d:2.4,k:.85,wh:1,pop:1},caia:{n:4,f:92,u:1.4,d:2.6,tb:3,ht:.75,pop:1},joaa:{n:4,f:80,u:3,d:2.4,k:1.2,tb:2,ht:.9,pop:1},trva:{n:8,f:54,u:1.9,d:3,k:.75,wh:1,pop:1},boi:{n:16,")
r("const defCfg=i=>({","const defCfg=i=>({...def0(i),...(CARS[i].drag?{kit:3,sp:i==19?2:0,low:0,wh:[4,1,4,3][i-16],wc:[1,6,1,3][i-16],col:['#17181c','#1450b4','#f2f2ee','#c4161c'][i-16],st:['#f26a1b','','#c4161c',''][i-16],nc:'#ff7a1c'}:{})});\nconst def0=i=>({")
r("['Original','Pista','Competição'],c.kit)","['Original','Pista','Competição','Arrancada'],c.kit)")
r("k.sc=o.sc?1:0;","k.sc=o.sc?1:0;k.kit=cl(o.kit|0,0,3);")
r("G.lo=[0,.03,.055]",""" if(k.kit==3){ // montagem de arrancada
  G.wl=2.1;G.wh.forEach((w,i)=>{const st=w.parent;if(i<2)st.scale.z*=.62;else{st.scale.z*=1.6;st.scale.x*=1.03;st.scale.y*=1.03;st.position.y*=1.03;st.position.z+=Math.sign(st.position.z)*.035}});
  const alu=O(std('#c9ccd1',.28,.95)),tb=(a,b,r,m)=>{const A=V(...a),D=V(...b).sub(A),q=mesh(new T.CylinderGeometry(r,r,D.length(),10),m,0,0,0,B);q.position.copy(A).addScaledVector(D,.5);q.quaternion.setFromUnitVectors(V(0,1,0),D.normalize());q.castShadow=true;return q};
  const hb=hit(solid,V(-4,.55,0),V(1,0,0)),xb=hb?hb.point.x:RX;
  for(const s of[1,-1]){tb([xb+.25,.3,s*.26],[xb-.72,.13,s*.17],.019,alu);tb([xb+.12,.52,s*.26],[xb-.45,.2,s*.2],.014,alu);const w=mesh(new T.CylinderGeometry(.075,.075,.045,20),M.blk,xb-.74,.095,s*.17,B);w.rotation.x=PI/2}tb([xb-.72,.13,-.17],[xb-.72,.13,.17],.015,alu);
  const pk=mesh(new T.CapsuleGeometry(.095,.2,6,16),O(std(k.cal,.7,0)),xb-.1,.66,.0,B);pk.rotation.x=PI/2;tb([xb+.06,.66,0],[xb-.06,.66,0],.03,alu);
  const ch=G.ch=new T.Group();ch.position.set(xb-.15,.66,0);ch.visible=false;B.add(ch);const cn=cv(256,64,g=>{for(let i=0;i<8;i++){g.fillStyle=i%2?'#f5f1ea':k.cal;g.fillRect(i*32,0,33,64)}}),cg=new T.SphereGeometry(1.15,32,12,0,PI*2,0,PI*.48);cg.rotateZ(PI/2);const cm=mesh(cg,O(new T.MeshStandardMaterial({map:tex(cn),roughness:.8,...DS})),-3.7,.35,0,ch);cm.castShadow=true;const lp_=[];for(let i=0;i<10;i++){const a=i/10*2*PI;lp_.push(0,0,0,-3.7,.35+Math.cos(a)*1.14,Math.sin(a)*1.14)}const lg=new T.BufferGeometry();lg.setAttribute('position',new T.Float32BufferAttribute(lp_,3));const ll=new T.LineSegments(lg,O(new T.LineBasicMaterial({color:'#ddd'})));ch.add(ll);
  const x=FX-1.0,h=hit(Object.values(ms),V(x,3,.05),V(0,-1,0)),y=h?h.point.y:.9;{const g2=(w,hh,d,X,Y,m)=>{const q=mesh(box(w,hh,d),m,X,Y,0,B);q.castShadow=true;return q};g2(.5,.05,.4,x,y+.0,S1.wiper);g2(.4,.13,.27,x,y+.075,alu);for(let i=0;i<7;i++)g2(.012,.15,.285,x-.17+i*.057,y+.075,alu);g2(.3,.03,.23,x,y+.155,S1.wiper);const s=new T.Shape();s.moveTo(-.19,0);s.lineTo(.15,0);s.lineTo(.2,.13);s.quadraticCurveTo(0,.16,-.19,.06);const q=new T.ExtrudeGeometry(s,{depth:.26,bevelEnabled:true,bevelSize:.01,bevelThickness:.012,bevelSegments:3});q.translate(0,0,-.13);mesh(q,O(std(k.cal,.35,.3)),x,y+.17,0,B).castShadow=true;for(const z of[-.085,0,.085]){const f=mesh(new T.CircleGeometry(.036,20),M.blk,x+.19,y+.235,z,B);f.rotation.y=PI/2}const pu=mesh(new T.CylinderGeometry(.075,.075,.05,24),S1.wiper,x+.24,y+.07,0,B);pu.rotation.z=PI/2}
  for(const s of[1,-1])for(let i=0;i<4;i++){const X=uv2x(c,c.wf)-c.R*1.3-i*.1,Y=c.R*.95,hh=hit(Object.values(ms),V(X,Y,s*3),V(0,0,-s)),z=hh?hh.point.z:s*c.W*.9;tb([X,Y,z-s*.06],[X-.11,Y-.03,z+s*.085],.031,M.chr)}}
 G.lo=[0,.03,.055]""")
r("car.B.rotation.z=car.ac*.027;","car.B.rotation.z=car.ac*.027*(car.wl||1);if(car.ch){const on=p.x>LEN+4&&p.v>7;car.cx=lp(car.cx||0,on?1:0,1-Math.exp(-dt*7));car.ch.visible=car.cx>.03;car.ch.scale.set(.3+.7*car.cx,car.cx,car.cx);car.ch.rotation.y=Math.sin(clock*7)*.06;car.ch.rotation.z=Math.sin(clock*9)*.04}")
r("const X=c.position.x-c.c.L/2,v=r.op","const X=c.position.x-(c.k.kit==3?-c.c.L*.12:c.c.L/2),v=r.op")
open('/home/claude/g/index.html','w').write(s)
