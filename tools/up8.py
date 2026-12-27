import subprocess,re
subprocess.run(['python3','/home/claude/m/up7.py'],check=True)
P='/home/claude/g/index.html';s=open(P).read()
def r(a,b,n=1):
    global s
    c=s.count(a)
    assert c==n,(c,a[:140]);s=s.replace(a,b)
# ================= 1. CÂMBIO E CONTA-GIROS =================
i=s.index("function build(hp,kg,k,u,D");j=s.index("/* ================= RENDER",i)
s=s[:i]+r"""// Câmbio calculado pelo tempo: simula a puxada e reparte para nenhuma marcha durar pouco
function build(hp,kg,k,u,D,gr=1,gt=0){const mu=.98+.08*u.pneu+.035*(u.susp||0)+(k.hp>400?.2:0),Pw=hp*735.5*.8*.96,mx=kg*9.81*mu*.86,V_=[];let v=0,x=0,t=0;const h=.03;while(x<D&&t<45){const F=Math.min(mx,Pw/Math.max(v,6))-.36*v*v-kg*.13;v+=F/kg*h;x+=v*h;t+=h;V_.push(v)}
 const T_=t,n=cl(Math.floor(T_/2.4),Math.min(4,k.gears),Math.min(k.gears,5)),vg=[];let a=0,sm=0;for(let i=0;i<n;i++)sm+=1+.16*i;
 for(let i=0;i<n;i++){a+=(1+.16*i)/sm;vg.push(gr*(i==n-1?v*1.1:V_[Math.min(V_.length-1,Math.round(a*T_/h))]/.95))}
 return{hp,kg,red:k.red,n,vg,et:T_+.45+.14*(n-1),trap:v,gt,t100:(V_.findIndex(q=>q>27.8)+1||V_.length)*h+.2,nch:1+(u.cil||0),cool:1-.09*(u.inter||0),mu,shift:.62-.06*u.cambio,nos:1.5+.32*u.nitro}}

"""+s[j:]
r("const pw=r=>cl(r<.93?1-2.1*(r-.93)**2:1-6*(r-.93)**2,.1,1);","""// verde: troca segura. laranja: estica e rende mais. vermelho: rende muito e esquenta até quebrar
const ZG=.86,ZO=.94,ZR=1;
const pw=r=>cl(r<.9?1-1.55*(r-.9)**2:r<1.1?1:1-9*(r-1.1)**2,.1,1);""")
r("if(p.g==s.n&&p.r>1.01)P*=.12;","if(p.g==s.n){if(p.r>1.01)P*=.12}else P*=p.r>ZR?1.13:p.r>ZO?1.06:1;")
r("if(p.r>1.005)p.heat+=dt*(.62+(p.r-1)*3)*(s.cool||1);else p.heat=Math.max(0,p.heat-dt*.35);","if(p.r>ZR&&p.g)p.heat+=dt*(.5+(p.r-1)*5)*(s.cool||1);else if(p.r>ZO&&p.g&&p.g<s.n&&p.heat<.5)p.heat+=dt*.09;else if(p.g)p.heat=Math.max(0,p.heat-dt*.1);else p.heat=p.r>1.005?p.heat+dt*(.62+(p.r-1)*3):Math.max(0,p.heat-dt*.35);")
r("q=pr>=95?'Perfeita':p.r>1.005?'No limite':pr>=72?'Boa':p.r<.9?'Cedo demais':'Tarde';if(pr>=95){p.boost=.8;p.perf++}","q=p.r>ZR?'No limite':p.r>=ZO?'Esticada':p.r>=ZG?'Perfeita':pr>=72?'Boa':'Cedo demais';if(p.r>=ZG){p.boost=p.r>ZR?1.2:p.r>=ZO?1:.8;p.perf++;if(p.r>=ZO)p.st=(p.st||0)+1}")
r("const prec=r=>Math.round(cl(r<.945?100-(.945-r)*430:r>.99?100-(r-.99)*900:100,0,100));","const prec=r=>Math.round(cl(r<ZG?100-(ZG-r)*330:r>1.04?100-(r-1.04)*250:100,0,100));")
r("m=dead?0:cl(100-hm*90,0,100)","m=dead?0:100")
r("p.nb=p.r>.9;return q}","p.nb=p.r>ZR;return q}")
r("if(p.cut>.05)q=Math.min(q,25);","if(p.cut>.05)q=Math.min(q,70);")
# rival usa o nitro fora da troca e estica conforme o nível
r("q.r>.62+(r.o.diff==1?.14:0))nitro(q);","q.cut<=0&&q.r>.6&&q.r<(r.o.diff==1?.95:.78))nitro(q);")
r("osh:[.86,.92,.955][o.diff||0]","osh:[.84,.91,.985][o.diff||0]")
r("q.nx=r.osh+rnd(-.05,.03)*(3-(r.o.diff||0))/2","q.nx=Math.min(1.03,r.osh+rnd(-.05,.03)*(3-(r.o.diff||0))/2)")
r("if(p.dead&&!was)boom(meCar,p,LZ,1);if(p.dead&&!was)boom(meCar,p,LZ,1);","if(p.dead&&!was)boom(meCar,p,LZ,1);hot(p,dt);")
r("const eqSpec=(c,D)=>build(500,1400,{gears:5,","const eqSpec=(c,D)=>build(500,1400,{gears:D>500?5:4,")
# avisos no vermelho
r("function boom(car,p,z,mine){","""function hot(p,dt){const r=race;if(p.dead||p.fin||p.g==p.s.n){r.al=0;$('hud').classList.remove('red');return}const on=p.g>0&&p.r>ZR&&!(p.cut>0);$('hud').classList.toggle('red',on);$('hud').style.setProperty('--h',on?cl(.25+p.heat*.75,0,1):0);
 if(on){r.al=(r.al||0)-dt;if(r.al<=0){r.al=lp(.2,.07,p.heat);beep(lp(1500,2300,p.heat),.045);buzz(p.heat>.6?40:14)}if(Math.random()<dt*(6+p.heat*30))puff(p.x+meCar.c.L*.32,.85,LZ+rnd(-.35,.35),p.v*.93,rnd(1,2),rnd(-.4,.4),rnd(.5,.9),.35,1.7,p.heat>.65?'#2a2427':'#b9bcc2',0,.35)}else r.al=0}
function boom(car,p,z,mine){""")
r("/erfeita/.test(q)?'#6dff9c':/Boa/.test(q)?'#fff':'#ffc05c')","/erfeita/.test(q)?'#6dff9c':q=='Esticada'?'#ffa630':q=='No limite'?'#ff5a3c':/Boa/.test(q)?'#fff':'#ffc05c')")
r("say(q+(p.g>1?' '+p.lp+'%':''),","say(q+(p.g>1&&!/erfeita|Estic|limite/.test(q)?' '+p.lp+'%':''),")
r("if(q=='Perfeita'&&meCar.c.ex.length)race.flame=.32;","if(/Perfeita|Esticada|No limite/.test(q)&&meCar.c.ex.length)race.flame=q=='Perfeita'?.32:.5;")
r("'Continue acelerando e troque no verde. No vermelho, o motor explode.'","'Verde: troca segura. Laranja: estica e ganha tempo. Vermelho: ganha mais, mas o motor pode explodir.'")
r("gb.classList.toggle('now',p.g==0?(go>=0&&p.r>.58):p.g<p.s.n&&p.r>.91);","{const z=p.g==0?(go>=0&&p.r>.58?'now':''):p.g<p.s.n?(p.r>ZR?'rd':p.r>=ZO?'or':p.r>=ZG?'now':''):'';if(gb.z!==z){gb.z=z;gb.classList.remove('now','or','rd');z&&gb.classList.add(z)}}")
r("#bShift.now{background:#1f9d4d}","#bShift.now{background:#1f9d4d}#bShift.or{background:#d97b08}#bShift.rd{background:#e01b0c;animation:bl .16s infinite alternate}@keyframes bl{to{filter:brightness(1.7)}}#hud::after{content:'';position:fixed;inset:0;pointer-events:none;opacity:0;box-shadow:inset 0 0 90px 20px #ff1a08}#hud.red::after{opacity:var(--h,0)}")
r("""arc(0,mx,'#40343a',.03);const z=p.g==0?[.6,.8]:[.92,1];arc(...z,'#35d873',.045);arc(1.005,mx,'#ff2a1a',.045);""","""arc(0,mx,'#40343a',.03);if(p.g==0){arc(.6,.8,'#35d873',.045);arc(1.005,mx,'#ff2a1a',.045)}else if(p.g<p.s.n){const Zs=[[ZG,ZO,'#35d873'],[ZO,ZR,'#ff9d1c'],[ZR,mx,'#ff2414']];for(const[a,b,c]of Zs){const on=p.r>=a&&p.r<b;if(on){g.save();g.shadowColor=c;g.shadowBlur=w*.07}arc(a+.004,b-.004,c,on?.085:.05);if(on)g.restore()}}else arc(1,mx,'#7a2a22',.03);""")
r("row(['Trocas perfeitas',a.perf,o.perf]);","row(['Trocas boas',a.perf,o.perf]);")

r("(p.gripT>0?p.grip:1);p.spin=","(p.gripT>0?p.grip:1)*(p.nosOn&&p.nos>0&&p.g>1?1.1:1);p.spin=")
# ================= 2. CARROS POPULARES =================
# hb: traseira alta de hatch, vt: tampa mais em pé, un: frente mais reta, hd: capô mais alto
r("Y+=c.lift||0;o[0]=mx(x);","""if(c.pop){const a=c.pop,rf=ss(y0+.1,1.02,y),t=x>-.1?0:ss(-.1,-1.5,x);// teto reto até a traseira
 Y+=a.back*rf*Math.max(0,1.22-lp(1.17,1.17-.5*ss(-.35,-1.9,x),1))*1.0;{const az=Math.abs(z),fw=ss(.62,.8,az)*(1-ss(.5,.72,Math.abs(x-BF)));Y+=(a.hood||0)*ss(.55,1.2,x)*ss(.5,.76,y)*(1-fw*.75);Y+=(a.nose||0)*ss(1.45,2.3,x)*ss(.3,.62,y)}Y+=(a.belt||0)*(1-Math.min(1,Math.abs(x+.1)/1.6))*ss(.5,.72,y)*(1-ss(.78,.95,y))}
 Y+=c.lift||0;o[0]=mx(x)-(c.vt||0)*ss(.6,1.75,-x)*ss(.6,1.02,y)+(c.un||0)*ss(1.3,2.15,x)*ss(.34,.62,y);""")
r("const COLORS=[","""const PB={b:3,rl:0,nl:.05,two:0,tum:.06,ex:[.34],gears:5};
Object.assign(CARS[2],{gh:.31,rl:0,vt:.3,un:.2,L:3.8,W:.91,R:.325,pop:{back:.62,hood:.11,nose:.12,hy:.69,face:1,bk:1}});
for(const q of[
{id:'formiga',name:'Formiga 1.0',tag:'Hatch popular, firma no batente',hp:105,kg:870,red:6400,cyl:3,L:3.7,W:.9,R:.31,gh:.33,vt:.3,un:.2,pop:{back:.62,hood:.12,nose:.13,hy:.69,face:1,bk:1}},
{id:'marmita',name:'Marmita 1.6 Sedã',tag:'Família de dia, racha de noite',hp:138,kg:1040,red:6300,cyl:4,L:4.2,W:.93,R:.32,gh:.31,rl:.1,vt:0,un:.2,ex:[.36],pop:{back:.0,hood:.12,nose:.12,hy:.695,face:2,bk:0}},
{id:'perua',name:'Perua Rodoviária 1.8',tag:'Porta-malas cheio de som',hp:155,kg:1090,red:6000,cyl:4,L:4.25,W:.93,R:.32,gh:.31,vt:.36,un:.2,ex:[.36],pop:{back:.72,hood:.11,nose:.12,hy:.695,face:2,bk:1,rail:1}},
{id:'jipinho',name:'Jipinho 1.4 Turbo',tag:'Aventureiro de shopping',hp:178,kg:1190,red:6000,cyl:4,L:3.95,W:.98,R:.355,gh:.36,vt:.24,un:.2,lift:.09,ex:[.36],pop:{back:.55,hood:.17,nose:.16,hy:.74,face:1,bk:2,rail:1}},
{id:'formt',name:'Formiga Turbo Forjada',tag:'Popular mexido, 480 cavalos',hp:480,kg:860,red:7600,cyl:3,L:3.7,W:.93,R:.32,gh:.31,vt:.3,un:.2,lift:-.02,two:0,ex:[.34],drag:1,pop:{back:.62,hood:.12,nose:.13,hy:.69,face:1,bk:0}}]){const o={...CARS[3],...PB,...q};delete o.def;delete o.dk;CARS.push(o)}
const COLORS=[""")

r("const defCfg=i=>({...def0(i),...(CARS[i].drag?","""const DEF2=[{col:'#e9e6df',wh:7,wc:1,cal:'#d4141a'},{col:'#8c9196',wh:1,wc:1,cal:'#1a1a1c'},{col:'#0c5c8a',wh:4,wc:2,cal:'#1a1a1c'},{col:'#c9571a',wh:6,wc:6,cal:'#1a1a1c'},{col:'#101114',wh:4,wc:3,cal:'#d4141a',st:'#c4161c',kit:1,low:1,sp:1,sc:1,nm:'82'}];
const defCfg=i=>i>19?{...def0(3),c:i,pl:'POP-'+(1000+i*137),...DEF2[i-20]}:({...def0(i),...(CARS[i].drag?""")

# frente, traseira e plásticos dos populares, colados no contorno da carroceria
r(" // adesivos projetados: texto da porta,",""" if(c.pop)popFace(c,k,B,ms,solid,O,own);
 // adesivos projetados: texto da porta,""")
r("function mkCar(k){","""function patch(ms,dir,cy,cz,w,h,off,nx=12,ny=6,flat){const p=[],u=[],ix=[];for(let j=0;j<=ny;j++)for(let i=0;i<=nx;i++){const z=cz+(i/nx-.5)*w,y=cy+(j/ny-.5)*h,q=hit(ms,V(dir*4,y,z),V(-dir,0,0));p.push((q?q.point.x:null),y,z);u.push(dir>0?1-i/nx:i/nx,j/ny)}
 let ok=p.filter((_,i)=>i%3==0&&_!=null),m=dir>0?Math.max(...ok):Math.min(...ok);for(let i=0;i<p.length;i+=3)p[i]=(p[i]==null?m-dir*.25:Math.abs(p[i]-m)>.42?m-dir*.42:p[i])+dir*off;
 for(let q=0;q<14;q++){const o=p.slice();for(let j=0;j<=ny;j++)for(let i=0;i<=nx;i++){const k=(j*(nx+1)+i)*3,A=[];if(i&&i<nx)A.push((o[k-3]+o[k+3])/2);if(j&&j<ny)A.push((o[k-3*(nx+1)]+o[k+3*(nx+1)])/2);for(const v of A)p[k]=dir>0?Math.max(p[k],v):Math.min(p[k],v)}}
 if(flat)for(let j=0;j<=ny;j++){const o=j*(nx+1),X=i=>p[(o+i)*3],e=(X(0)+X(nx))/2;let mm=X(0);for(let i=0;i<=nx;i++)mm=dir>0?Math.max(mm,X(i)):Math.min(mm,X(i));for(let i=0;i<=nx;i++){const t=i/nx*2-1;p[(o+i)*3]=mm+(e-mm)*t*t}}
 for(let j=0;j<ny;j++)for(let i=0;i<nx;i++){const a=j*(nx+1)+i;dir>0?ix.push(a,a+nx+2,a+1,a,a+nx+1,a+nx+2):ix.push(a,a+1,a+nx+2,a,a+nx+2,a+nx+1)}
 const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(p,3));g.setAttribute('uv',new T.Float32BufferAttribute(u,2));g.setIndex(ix);g.computeVertexNormals();return g}
const PT_={};function popTex(){if(PT_.ok)return PT_;PT_.ok=1;
 PT_.lamp=tex(cv(256,160,(g,w,h)=>{g.fillStyle='#0c0d10';g.fillRect(0,0,w,h);const q=g.createLinearGradient(0,0,0,h);q.addColorStop(0,'#5d646c');q.addColorStop(.5,'#cfd6dd');q.addColorStop(1,'#6a7178');g.fillStyle=q;g.beginPath();g.roundRect(9,9,w-18,h-18,20);g.fill();for(const[x,r]of[[92,54],[190,34]]){const k=g.createRadialGradient(x,80,3,x,80,r);k.addColorStop(0,'#fff');k.addColorStop(.35,'#eef4fb');k.addColorStop(.75,'#8b949d');k.addColorStop(1,'#30353b');g.fillStyle=k;g.beginPath();g.arc(x,80,r,0,7);g.fill()}g.strokeStyle='rgba(255,255,255,.18)';for(let x=16;x<w-12;x+=9){g.beginPath();g.moveTo(x,12);g.lineTo(x,h-12);g.stroke()}g.fillStyle='#e07a14';g.beginPath();g.roundRect(226,16,18,h-32,8);g.fill()}));
 PT_.lampE=tex(cv(256,160,(g,w,h)=>{g.fillStyle='#000';g.fillRect(0,0,w,h);const k=g.createRadialGradient(92,80,2,92,80,56);k.addColorStop(0,'#fff');k.addColorStop(.6,'#8fa0b0');k.addColorStop(1,'#000');g.fillStyle=k;g.fillRect(0,0,w,h)}));
 PT_.tail=tex(cv(96,256,(g,w,h)=>{g.fillStyle='#2a0406';g.fillRect(0,0,w,h);const S=[['#b01016',10,96],['#d9760f',110,52],['#d8dade',166,34],['#8e0c12',204,42]];for(const[c,y,H]of S){g.fillStyle=c;g.beginPath();g.roundRect(8,y,w-16,H,10);g.fill()}g.strokeStyle='rgba(0,0,0,.28)';for(let y=12;y<h;y+=7){g.beginPath();g.moveTo(8,y);g.lineTo(w-8,y);g.stroke()}g.fillStyle='rgba(255,255,255,.16)';g.fillRect(14,10,8,h-20)}));
 PT_.tailE=tex(cv(96,256,(g,w,h)=>{g.fillStyle='#000';g.fillRect(0,0,w,h);g.fillStyle='#c00d10';g.fillRect(12,16,w-24,84)}));
 PT_.gr=[0,1].map(t=>tex(cv(512,128,(g,w,h)=>{g.fillStyle='#0b0b0d';g.fillRect(0,0,w,h);if(t){g.strokeStyle='#2c2d31';g.lineWidth=5;for(let x=-h;x<w+h;x+=22){g.beginPath();g.moveTo(x,0);g.lineTo(x+h,h);g.moveTo(x+h,0);g.lineTo(x,h);g.stroke()}}else{for(let y=10;y<h;y+=22){g.fillStyle='#34353a';g.fillRect(0,y,w,9);g.fillStyle='#5a5c62';g.fillRect(0,y,w,2)}}g.strokeStyle=t?'#17181b':'#aeb3b9';g.lineWidth=12;g.strokeRect(6,6,w-12,h-12)})));
 return PT_}
function popFace(c,k,B,ms,solid,O,own){const P=popTex(),a=c.pop,W1=c.W,G_=(o,m,n=1)=>{const q=new T.Mesh(o,m);q.renderOrder=n;B.add(q);return q},pm=(m,o={})=>O(new T.MeshPhysicalMaterial({map:m,roughness:.12,metalness:.1,clearcoat:1,clearcoatRoughness:.03,envMapIntensity:1.3,polygonOffset:true,polygonOffsetFactor:-3,...DS,...o}));
 const lh=a.face==2?.14:.18,hy=a.hy+(c.lift||0),lm=pm(P.lamp,{emissive:new T.Color(k.hl||'#ffffff'),emissiveMap:P.lampE,emissiveIntensity:2.6}),tm=pm(P.tail,{emissive:new T.Color('#ff1a10'),emissiveMap:P.tailE,emissiveIntensity:1.5});
 for(const s of[1,-1]){const g=patch(solid,1,hy,s*W1*.64,.36,lh,.014);if(s<0){const u=g.attributes.uv;for(let i=0;i<u.count;i++)u.setX(i,1-u.getX(i))}G_(g,lm);
  const t=patch([...solid,ms.glass,ms.inB],-1,.86+(c.lift||0),s*W1*.74,.15,a.back?.34:.2,.014,8,10);G_(t,tm)}
 G_(patch(solid,1,hy,0,W1*.88,a.face==2?.14:.12,.012,14,4,1),pm(P.gr[a.face==1?0:1],{roughness:.5,clearcoat:.2}));
 const all=[...solid,ms.glass,ms.inB],ty=.86+(c.lift||0),nm=(k.nick||c.name).toUpperCase(),pt=tex(cv(1024,160,(g,w,h)=>{g.fillStyle='#0e0f11';g.fillRect(0,0,w,h);g.fillStyle='#c9cdd2';g.font='800 84px '+FNT;g.textAlign='center';g.textBaseline='middle';g.fillText(nm,w/2,h/2+4,820)}));own.push(pt);
 G_(patch(all,-1,ty+(a.back?.1:-.02),0,W1*1.3,a.back?.13:.1,.013,16,3,1),pm(pt,{roughness:.4,clearcoat:.4}));
 if(a.rail){const S=O(std('#b9bdc2',.3,.85));for(const s of[1,-1]){const z=s*W1*.6,x0=-1.2,x1=.1,yy=x=>{const h=hit(all,V(x,4,z),V(0,-1,0));return h?h.point.y:1.4};const Y9=Math.max(yy(-.2),yy(-.6),yy(-1));let pr=null;for(let i=0;i<=6;i++){const x=lp(x0,x1,i/6),q=V(x,(i==0||i==6?yy(x):Y9+.045),z);if(pr){const d=q.clone().sub(pr),m=mesh(new T.CylinderGeometry(.015,.015,d.length()+.01,8),S,0,0,0,B);m.position.copy(pr).addScaledVector(d,.5);m.quaternion.setFromUnitVectors(V(0,1,0),d.normalize())}pr=q}}}}
function mkCar(k){""")
r("if(k.hl)mt.head=O(","if(c.pop){mt.head=pc;mt.tail=pc;mt.signal=pc}else if(k.hl)mt.head=O(")

# para-choque preto de plástico
r("uniform float gfN;uniform vec3 gfC;uniform vec2 gfL;","uniform float gfN;uniform vec3 gfC;uniform vec2 gfL;uniform vec2 gfB;")
r("diffuseColor.rgb=mix(diffuseColor.rgb,gfC*vColor.rgb,mm);}`)};","diffuseColor.rgb=mix(diffuseColor.rgb,gfC*vColor.rgb,mm);}\nif(gfB.x>0.){float bb=smoothstep(gfB.x+.006,gfB.x-.006,vGf.y)*(gfB.y>1.5?1.:smoothstep(gfL.x-.66,gfL.x-.64,abs(vGf.x)));diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.017)*vColor.rgb,bb);}`)};")
r("gfL:{value:new T.Vector2(c.L/2,c.W)}}","gfL:{value:new T.Vector2(c.L/2,c.W)},gfB:{value:new T.Vector2(c.pop&&c.pop.bk&&!k.kit?.44+(c.lift||0):0,c.pop?c.pop.bk:0)}}")

# ================= 3. GARAGEM =================
i=s.index("function buildGarage(){");j=s.index("/* ================= SOM",i)
s=s[:i]+r"""function buildGarage(){
 const A=(g,m,x,y,z,p=GS)=>mesh(g,m,x,y,z,p),emi=(c,k)=>new T.MeshBasicMaterial({color:new T.Color(c).multiplyScalar(k)}),I=(g,m,arr)=>{const q=new T.InstancedMesh(g,m,arr.length),d=new T.Object3D();arr.forEach((a,i)=>{d.position.set(a[0],a[1],a[2]);d.rotation.set(a[3]||0,a[4]||0,a[5]||0);d.scale.set(...(a[6]||[1,1,1]));d.updateMatrix();q.setMatrixAt(i,d.matrix);if(a[7])q.setColorAt(i,new T.Color(a[7]))});q.frustumCulled=false;GS.add(q);return q};
 GS.background=new T.Color('#0b0c0f');GS.fog=new T.Fog('#0b0c0f',18,40);
 // piso de resina com juntas
 const ft=tex(cv(1024,1024,(g,w,h)=>{g.fillStyle='#3a3b3f';g.fillRect(0,0,w,h);const im=g.getImageData(0,0,w,h),d=im.data;for(let y=0;y<h;y++)for(let x=0;x<w;x++){const o=(y*w+x)*4,n=(fbm(x/w*6,y/h*6,6,5)-.5)*34+(Math.random()-.5)*7;d[o]+=n;d[o+1]+=n;d[o+2]+=n+1}g.putImageData(im,0,0);g.strokeStyle='rgba(12,12,14,.9)';g.lineWidth=5;g.strokeRect(0,0,w,h);for(let i=0;i<40;i++){g.strokeStyle=`rgba(20,20,22,${rnd(.05,.25)})`;g.lineWidth=rnd(.6,2);g.beginPath();const x=rnd(0,w),y=rnd(0,h);g.moveTo(x,y);g.lineTo(x+rnd(-160,160),y+rnd(-60,60));g.stroke()}}));ft.wrapS=ft.wrapT=T.RepeatWrapping;ft.repeat.set(9,9);
 const fl=A(new T.PlaneGeometry(40,40),mirrorMat(std('#8d8f95',.2,.0,{map:ft,envMapIntensity:.9})),0,0,0);fl.isFloor=1;fl.rotation.x=-PI/2;fl.layers.set(1);
 // paredes de concreto com painéis
 const wt=(rx,ry)=>{const t=tex(cv(1024,512,(g,w,h)=>{g.fillStyle='#4a4b50';g.fillRect(0,0,w,h);const im=g.getImageData(0,0,w,h),d=im.data;for(let y=0;y<h;y++)for(let x=0;x<w;x++){const o=(y*w+x)*4,n=(fbm(x/w*8,y/h*4,8,4)-.5)*46+(Math.random()-.5)*10-(y/h)*18;d[o]+=n;d[o+1]+=n;d[o+2]+=n}g.putImageData(im,0,0);for(const x of[0,512])for(const y of[0,256]){g.strokeStyle='rgba(14,14,16,.85)';g.lineWidth=5;g.strokeRect(x,y,512,256);g.fillStyle='rgba(15,15,17,.8)';for(const a of[60,452])for(const b of[50,206]){g.beginPath();g.arc(x+a,y+b,8,0,7);g.fill()}}}));t.wrapS=t.wrapT=T.RepeatWrapping;t.repeat.set(rx,ry);return t};
 const wm=std('#a9a4a2',.85,0,{map:wt(4,1),envMapIntensity:1.5}),wm2=std('#a9a4a2',.85,0,{map:wt(3,1),envMapIntensity:1.5});
 const bk=A(new T.PlaneGeometry(26,6.4),wm,0,3.2,-8);bk.g3=1;for(const s of[1,-1]){const m=A(new T.PlaneGeometry(22,6.4),wm2,s*12,3.2,0);m.rotation.y=-s*PI/2}{const m=A(new T.PlaneGeometry(26,6.4),wm,0,3.2,10);m.rotation.y=PI}
 A(new T.PlaneGeometry(26,20),std('#131316',.9),0,6.4,1).rotation.x=PI/2;
 // rodapé vermelho e faixa Growse
 A(box(26,.5,.06),std('#8e1a10',.45,.2),0,.25,-7.96);A(box(26,.05,.07),emi('#ff4326',1.4),0,.53,-7.95);
 // vigas e grade de LED em colmeia: é ela que desenha os reflexos na lataria
 const bm=std('#1d1d21',.5,.6);for(let i=-2;i<3;i++)A(box(.22,.4,20),bm,i*5,6.1,1);for(const z of[-6,-1,4,8])A(box(26,.3,.2),bm,0,6.2,z);
 {const L=[],R1=1.05,e=new Set(),w=emi('#eef4ff',3.4);for(let q=-3;q<=3;q++)for(let p=-1;p<=1;p++){const cx=q*R1*1.5,cz=(p+((q&1)?.5:0))*R1*Math.sqrt(3)+.4;for(let k=0;k<6;k++){const a=k*PI/3,b=(k+1)*PI/3,x0=cx+Math.cos(a)*R1,z0=cz+Math.sin(a)*R1,x1=cx+Math.cos(b)*R1,z1=cz+Math.sin(b)*R1,id=[(x0+x1).toFixed(1),(z0+z1).toFixed(1)].join();if(e.has(id))continue;e.add(id);L.push([(x0+x1)/2,4.75,(z0+z1)/2,0,-Math.atan2(z1-z0,x1-x0),0])}}I(box(R1*.93,.045,.06),w,L);GS.led=L}
 // fitas verticais nas laterais, dão o risco de luz ao longo do carro
 for(const s of[1,-1])for(const z of[-5,-1.5,2,5.5])A(box(.05,4.6,.09),emi('#fff1dc',2.4),s*11.9,2.7,z);
 for(const x of[-9.5,9.5])A(box(.09,4.4,.05),emi('#fff1dc',2.2),x,2.9,-7.9);
 // letreiro
 GS.sign=A(new T.PlaneGeometry(5.6,1.22),new T.MeshBasicMaterial({transparent:true,depthWrite:false,color:new T.Color(1.9,1.9,1.9),map:tex(cv(1400,306,(g,w,h)=>{g.font='900 250px '+FNT;g.textAlign='center';g.textBaseline='middle';g.lineJoin='round';g.shadowColor='#ff2a10';for(const b of[60,24]){g.shadowBlur=b;g.fillStyle='#ff3a1c';g.fillText('GROWSE MKT',w/2,h/2+10,w-150)}g.shadowBlur=0;g.fillStyle='#ffe9df';g.font='900 244px '+FNT;g.fillText('GROWSE MKT',w/2,h/2+10,w-158)}))}),0,2.35,-7.88);
 const glow=A(new T.PlaneGeometry(11,5),new T.MeshBasicMaterial({map:glowT,color:'#1c0502',transparent:true,blending:T.AdditiveBlending,depthWrite:false}),0,2.35,-7.92);glow.layers.set(1);
 // gaveteiros, bancada e painel de ferramentas
 const rd=new T.MeshPhysicalMaterial({color:'#a81d10',roughness:.35,metalness:.2,clearcoat:.8,envMapIntensity:1}),gy=std('#8b8e94',.35,.85),dk=std('#1a1a1d',.6,.3),hd=[],bd=[];
 for(const x0 of[-5.1,5.1]){for(let k=0;k<3;k++){const x=x0+(k-1)*1.36;A(box(1.3,1.0,.72),rd,x,.6,-7.55);A(box(1.3,.1,.74),dk,x,.06,-7.55);for(let i=0;i<5;i++){hd.push([x,.24+i*.185,-7.17,0,0,0,[1.12,.022,.03]]);bd.push([x,.335+i*.185,-7.186,0,0,0,[1.24,.01,.012]])}}A(box(4.2,.06,.82),gy,x0,1.14,-7.55);A(box(4.1,1.3,.05),std('#2a2b30',.7,.3),x0,2.05,-7.93)}
 I(box(1,1,1),gy,hd);I(box(1,1,1),dk,bd);
 {const t=[];for(const x0 of[-5.1,5.1])for(let i=0;i<13;i++){const h=.2+((i*7)%5)*.07;t.push([x0-1.85+i*.31,2.45-h/2,-7.88,0,0,((i*13)%5-2)*.03,[.045+(i%3)*.012,h,.03],i%4==0?'#c4281a':'#c3c7cc'])}I(box(1,1,1),std('#fff',.35,.8),t)}
 // parede de rodas
 {const rg=AS.w_rim1,rg2=AS.w_side;const ps=[];for(const s of[1,-1])for(let r=0;r<2;r++)for(let i=0;i<3;i++)ps.push([s*11.72,1.35+r*1.15,-5.2+i*1.5,0,s>0?-PI/2:PI/2,0,[1.15,1.15,1.15]]);I(rg,new T.MeshStandardMaterial({color:'#b9bdc3',roughness:.22,metalness:.95,...DS}),ps);I(rg2,std('#121214',.8,0,DS),ps);I(new T.CylinderGeometry(.04,.04,4.4,8),gy,[1,-1].flatMap(s=>[0,1].map(r=>[s*11.86,1.35+r*1.15,-3.7,PI/2])))}
 // pneus, tambores e elevador
 {const t=[];for(const[x,z,n]of[[-2.3,-7.3,4],[-7.8,-7.2,5],[-8.5,-7.35,3],[2.25,-7.3,3]])for(let i=0;i<n;i++)t.push([x+((i*17)%5-2)*.015,.13+i*.235,z,PI/2]);I(new T.TorusGeometry(.265,.115,12,30),std('#17171a',.85),t)}
 for(const[x,c]of[[7.75,'#1b3f8a'],[8.5,'#c98a12']]){const q=std(c,.4,.5);A(new T.CylinderGeometry(.29,.29,.86,24),q,x,.43,-7.3);for(const y of[.28,.58])A(new T.TorusGeometry(.292,.014,8,30),q,x,y,-7.3).rotation.x=PI/2}
 for(const s of[1,-1]){const g=new T.Group();g.position.set(s*7.9,0,-3.4);GS.add(g);const y=std('#b01c10',.4,.4);for(const e of[1,-1]){mesh(box(.2,3.2,.3),y,e*1.75,1.6,0,g);mesh(box(.21,.5,.31),std('#d8a413',.5,.2),e*1.75,.5,0,g);mesh(box(.5,.05,.8),dk,e*1.75,.03,0,g);for(const f of[1,-1]){const a=mesh(box(1.1,.09,.13),dk,e*1.2,.32,f*.55,g);a.rotation.y=e*f*.55}}mesh(box(3.7,.1,.16),dk,0,3.2,0,g)}
 // carros da coleção ao fundo
 for(const[i,x,z,ry_,col]of[[8,-7.9,-3.4,PI/2,'#8e0f14'],[20,7.9,-3.4,PI/2+.05,'#e9e6df'],[12,-8.6,2.6,.5,'#23262b'],[6,8.6,2.6,PI-.5,'#1b3f8a']]){const c=CARS[i],g=new T.Group();g.position.set(x,.0,z);g.rotation.y=ry_;GS.add(g);const m=new T.Mesh(parkGeo(c),[new T.MeshPhysicalMaterial({color:col,roughness:.3,metalness:.4,clearcoat:1,vertexColors:true,...DS}),std(c.two?'#101012':col,.4,.3,{vertexColors:true,...DS}),std('#07090c',.06,.3,DS),std('#0d0d0f',.6,0,DS)]);g.add(m);const q=c.R/BR;for(const u of[c.wf,c.wr])for(const s of[1,-1])for(const[n,mm]of[['lo_w_side',std('#141416',.8,0,DS)],['lo_w_tread',std('#141416',.8,0,DS)],['lo_w_rim1',std('#9a9ea4',.28,.9,DS)]]){const w=new T.Mesh(AS[n],mm);w.position.set(uv2x(c,u),c.R,s*c.W/1.12*.985);w.scale.setScalar(q);if(s<0)w.rotation.y=PI;g.add(w)}const sh=mesh(new T.PlaneGeometry(c.L*1.2,c.W*2.6),new T.MeshBasicMaterial({map:shadT,transparent:true,depthWrite:false,color:'#000'}),0,.012,0,g);sh.rotation.x=-PI/2;sh.layers.set(1)}
 // faixas no chão
 {const y=std('#c9950f',.6,0),m=I(box(1,.004,1),y,[[-5.2,.004,-1.2,0,0,0,[.09,1,9]],[5.2,.004,-1.2,0,0,0,[.09,1,9]],[0,.004,-5.7,0,0,0,[10.5,1,.09]]]);m.layers.set(1)}
 // luzes
 GS.add(new T.HemisphereLight('#dfe8ff','#3a3432',.5));const d=new T.DirectionalLight('#f3f6ff',.75);d.position.set(1.5,8,3.5);GS.add(d);for(const x of[-8,8]){const p=new T.PointLight('#ffe2c0',.9,11,1.6);p.position.set(x,4.4,-4.5);GS.add(p)}{const p=new T.PointLight('#ff4a26',.9,7,1.8);p.position.set(0,2.6,-6.6);GS.add(p)}
 turn=new T.Group();GS.add(turn);
 const p=A(new T.CylinderGeometry(2.85,2.85,.03,80),mirrorMat(std('#26272b',.16,.4,{envMapIntensity:.5})),0,-.009,0);p.layers.set(1);p.isFloor=1;const rg=A(new T.TorusGeometry(2.88,.018,6,110),emi('#ffffff',2.2),0,.008,0);rg.rotation.x=PI/2;rg.layers.set(1);rg.isRing=1;
 // o próprio salão ilumina e reflete no carro
 GS.sign.visible=true;GS.position.set(0,-.75,0);GS.updateMatrixWorld(true);const ev=pm.fromScene(GS,0,.1,60).texture;GS.position.set(0,0,0);GS.updateMatrixWorld(true);GS.environment=ev;GS.env=ev}

"""+s[j:]
r("GS.sign.visible=false;const port","const port")
r("const hide=GS.children.filter(o=>o.isMesh&&!o.isFloor&&o!==turn);","const hide=GS.children.filter(o=>!o.isLight&&!o.isFloor&&o!==turn);")
r("GS.background=new T.Color('#231c1f');GS.fog.color.set('#231c1f');GS.fog.near=16;GS.fog.far=34}}","GS.background=new T.Color('#0b0c0f');GS.fog.color.set('#0b0c0f');GS.fog.near=18;GS.fog.far=40}}")

# ---------- tela da garagem: início limpo + painel de edição ----------
i=s.index('<section id="gar" class="scr">');j=s.index('</section>',i)
s=s[:i]+"""<section id="gar" class="scr">
<div class="top"><button id="gBack" aria-label="Voltar"><svg viewBox="0 0 24 24"><path d="M15 4 7 12l8 8"/></svg></button><div id="gTi"><h2 id="gName"></h2><small id="gTag"></small></div><div id="gR"><span id="gCl"></span><span id="cash1"></span></div></div>
<div class="sp" id="gMid"><button id="gPv" aria-label="Carro anterior"><svg viewBox="0 0 24 24"><path d="M15 4 7 12l8 8"/></svg></button><button id="gNx" aria-label="Próximo carro"><svg viewBox="0 0 24 24"><path d="m9 4 8 8-8 8"/></svg></button></div>
<div id="hub"><div id="stats"></div><div id="tiles"><button data-s="0"><svg viewBox="0 0 24 24"><path d="M3 15v-3l3-1 2.500-4h6l3.500 4 3 1.200V15h-2M7.500 15h8M3 15h.8"/><circle cx="5.700" cy="15.300" r="1.900"/><circle cx="17.300" cy="15.300" r="1.900"/></svg>Carros</button><button data-s="1"><svg viewBox="0 0 24 24"><path d="M4 4h12v6H4zM16 7h4v6h-9v3M9 16h4v5H9z"/></svg>Pintura</button><button data-s="2"><svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="2.200"/><path d="M12 9.800V3M14.100 11.300l6.400-2.100M13.300 13.800l4 5.500M10.700 13.800l-4 5.500M9.900 11.300 3.500 9.200"/></svg>Peças</button><button data-s="3"><svg viewBox="0 0 24 24"><path d="M4 18a9 9 0 1 1 16 0M12 14l4.500-5"/><circle cx="12" cy="14" r="1.600"/></svg>Motor</button></div>
<div class="row" id="gGo"><button id="gRv">Ouvir</button><button id="gFo">Foto</button><button class="go" id="gRace">Correr</button></div></div>
<div class="sheet" id="edit" hidden><div class="eh"><h3 id="eT"></h3><span id="eS"></span><button id="gUn" disabled aria-label="Desfazer"><svg viewBox="0 0 24 24"><path d="M8 5 3.500 9.500 8 14M4 9.500h10a5.500 5.500 0 0 1 0 11H9"/></svg></button><button id="eOk">Pronto</button></div><nav id="chips"></nav><div id="opts"></div></div>
"""+s[j:]
r("$('gRace').textContent=net.rm?'Voltar para a sala':'Ir para a pista';","$('gRace').textContent=net.rm?'Voltar para a sala':'Correr';hubOn(1);")
r("$('tabs').innerHTML=TABS.map((t,i)=>`<button data-t=\"${i}\" class=\"${i==tab?'on':''}\">${t[0]}</button>`).join('');","$('eT').textContent=TABS[tab][0];")
r("$('tabs').onclick=e=>{const b=e.target.closest('[data-t]');if(b){tab=+b.dataset.t;setFoc();opts()}};","""let hub=1;function hubOn(v){hub=v;$('hub').hidden=!v;$('edit').hidden=!!v;$('gar').classList.toggle('ed',!v);if(v)foc={a:-.82,go:1};else setFoc()}
$('tiles').onclick=e=>{const b=e.target.closest('[data-s]');if(b){tab=+b.dataset.s;hubOn(0);opts()}};$('eOk').onclick=()=>{hubOn(1);opts()};""")
r("$('gBack').onclick=()=>net.rm?duo():home();","$('gBack').onclick=()=>{if(!hub){hubOn(1);opts();return}net.rm?duo():home()};")
i=s.index("let ls_=null;\nfunction stats(){");j=s.index("const sw=(id,l,cur,cust=1)",i)
s=s[:i]+r"""let ls_=null;
// classe do carro: vem do tempo estimado em 402 m
const CLS=[[330,'E','#8a8f98'],[480,'D','#4aa3df'],[610,'C','#35b36b'],[730,'B','#d9a514'],[840,'A','#f0701a'],[930,'S','#e0281a'],[1e4,'X','#b04be0']];
const rate=c=>{const p=Math.round(cl(100+(18-spec(c,402).et)/8.3*899,100,999)),q=CLS.find(a=>p<a[0]);return{p,l:q[1],c:q[2]}};
const badge=q=>`<b class="cls" style="background:${q.c}">${q.l}<i>${q.p}</i></b>`;
function stats(){const c=cfg(),k=CARS[c.c],s=spec(c),q=rate(c),v=[Math.round(s.hp),Math.round(s.trap*3.6),+s.t100.toFixed(1),Math.round(s.kg)],o=ls_&&ls_.c==S.cur&&ls_.d==S.dist?ls_.v:null;ls_={c:S.cur,d:S.dist,v};
 $('gName').textContent=carName(c);$('gTag').textContent=c.nick?k.name:k.tag;$('cash1').textContent=S.cash.toLocaleString('pt-BR');$('gCl').innerHTML=badge(q);
 const w=[v[0]/1900,(v[1]-120)/290,1-(v[2]-2.6)/14,1-(v[3]-650)/2300],d=o?v.map((x,i)=>x-o[i]):[0,0,0,0];
 $('stats').innerHTML=[['Potência',v[0]+' cv'],['Final em '+LENS[S.dist]+' m',v[1]+' km/h'],['0 a 100 km/h',fx(v[2],1)+' s'],['Peso',v[3].toLocaleString('pt-BR')+' kg']].map((a,i)=>`<div><span>${a[0]}</span><b class="${(i<2?d[i]>0:d[i]<0)?'up1':''}">${a[1]}</b><i><u style="width:${cl(w[i]*100,4,100).toFixed(0)}%"></u></i></div>`).join('');
 $('eS').innerHTML=badge(q)+`<span class="${d[0]>0?'up1':''}">${v[0]} cv</span>`}
"""+s[j:]
# cartões de carro com foto
r("`<div class=\"hs car\">${listOf().map(i=>{const k=CARS[i];return`<button data-car=\"${i}\" class=\"${i==S.cur?'on':''}\"><span><b>${S.cars[i].nick?'':''}${k.name}</b><small>${k.tag}</small></span><small>${k.hp.toLocaleString('pt-BR')} cv, ${k.kg.toLocaleString('pt-BR')} kg</small></button>`}).join('')}</div>`;","`<div class=\"hs car\">${listOf().map(i=>{const k=CARS[i],t=TH[i];return`<button data-car=\"${i}\" class=\"${i==S.cur?'on':''}\"><img alt=\"\" ${t?`src=\"${t.u}\"`:''} data-th=\"${i}\"><b>${k.name}</b>${badge(rate(S.cars[i]))}</button>`}).join('')}</div>`;")
r("const listOf=()=>{","""const TH=[];let thS=null,thC,thR,thQ=0;
function thumbs(){if(mode!='gar'||hub||tab||++thQ%4)return;const l=listOf().sort((a,b)=>Math.abs(a-S.cur)-Math.abs(b-S.cur)),i=l.find(i=>!TH[i]||TH[i].k!=JSON.stringify(S.cars[i]));if(i==null)return;
 if(!thS){thS=new T.Scene();thS.environment=GS.env;thS.add(new T.HemisphereLight('#fff','#555',.55));const d=new T.DirectionalLight('#fff',1.1);d.position.set(3,6,5);thS.add(d);thC=new T.PerspectiveCamera(18.5,1.7,.1,40);thC.layers.enable(1);thC.position.set(5.6,2.3,9.4);thC.lookAt(0,.62,0);thR=new T.WebGLRenderTarget(272,160,{samples:4});thR.texture.encoding=T.sRGBEncoding}
 const k=JSON.stringify(S.cars[i]),c=mkCar(S.cars[i]);c.beam.visible=false;for(const f of c.fl)f.visible=false;thS.add(c);const a=R.getClearAlpha();R.setClearAlpha(0);const u=U.on.value;U.on.value=0;R.setRenderTarget(thR);R.clear();R.render(thS,thC);const px=new Uint8Array(272*160*4);R.readRenderTargetPixels(thR,0,0,272,160,px);R.setRenderTarget(null);R.setClearAlpha(a);U.on.value=u;thS.remove(c);c.free();
 const v=cv(272,160,g=>{const m=g.createImageData(272,160);for(let y=0;y<160;y++)m.data.set(px.subarray((159-y)*1088,(160-y)*1088),y*1088);g.putImageData(m,0,0)});TH[i]={k,u:v.toDataURL()};const e=$('opts').querySelector('[data-th="'+i+'"]');if(e)e.src=TH[i].u}
const listOf=()=>{""")
r("function loop(){requestAnimationFrame(loop);if(document.hidden||window.__stop)return;","function loop(){requestAnimationFrame(loop);if(document.hidden||window.__stop)return;thumbs();")
r("rua:['trio','caixa','pulga','bola','joana'],esp:","pop:['formiga','caixa','marmita','perua','jipinho','pulga','joana','bola','trio'],esp:")
r("arr:['urua','caia','joaa','trva']","arr:['formt','urua','caia','joaa','trva']")
r("['rua','Rua'],['esp','Esportivos']","['pop','Populares'],['esp','Esportivos']")
r("go:(t,g)=>{tab=t;","thumbs,go:(t,g)=>{hubOn(0);tab=t;")
r("setTab:i=>{tab=i;setFoc();opts()}","setTab:i=>{tab=i;hubOn(0);opts()}")
# câmera mais baixa e perto
r("cam.position.set(0,2,port?cl(5.4/cam.aspect,9,13):7.8);cam.lookAt(land?(g?1.7:-.6):0,g&&port?-.75:port?.1:.75,0);","cam.position.set(0,g?1.55:1.7,port?cl(5.35/cam.aspect,8.5,13):7.8);cam.lookAt(land?(g?1.7:-.6):0,g&&port?-.55:port?.2:.85,0);")
r("lp(2,p.y+.55+.35*fT.z,fz)","lp(1.55,p.y+.55+.35*fT.z,fz)");r("port?lp(-.75,p.y-k,fz):lp(.75,p.y,fz)","port?lp(-.55,p.y-k,fz):lp(.85,p.y,fz)")
s=s.replace('<script src="https://cdn.jsdelivr.net/npm/three@0.149.0/build/three.min.js"></script>',"""<style>
#gar .top{display:grid;grid-template-columns:auto 1fr auto;align-items:start;gap:12px;width:auto}#gBack{width:46px;height:46px;padding:0;background:#0e0f12b8;border-radius:50%}#gar svg{width:26px;height:26px;fill:none;stroke:currentColor;stroke-width:1.9;stroke-linecap:round;stroke-linejoin:round;display:block;margin:auto}
#gar{background:linear-gradient(#0b0c0fd0,#0b0c0f00 20%,#0b0c0f00 52%,#0b0c0ff0 88%)}#gTi h2{font-size:32px;line-height:.95;text-wrap:balance}#gTi small{display:block;color:var(--dim);font-size:15px;margin-top:3px;text-shadow:0 1px 6px #000}#gR{display:grid;justify-items:end;gap:5px}#cash1{font-size:17px}#cash1::before{content:'';display:inline-block;width:11px;height:11px;border-radius:50%;background:#e0b01c;margin-right:6px}
.cls{display:inline-flex;align-items:stretch;border-radius:4px;overflow:hidden;font:900 21px/1 'Saira Extra Condensed',sans-serif;color:#fff;padding-left:8px;align-items:center}.cls i{font-style:normal;background:#fff6ee;color:#15161a;padding:4px 7px 3px;margin-left:8px;font-size:20px}
#gMid{position:relative}#gMid button{position:absolute;top:auto;bottom:16%;width:48px;height:64px;padding:0;background:#0e0f1299;border-radius:8px}#gar #gPv{left:-8px;margin:0}#gar #gNx{right:-8px;margin:0}#gar.ed #gMid button{display:none}#gar.ed #gTi small{display:none}
#hub{display:grid;gap:12px}#hub[hidden],#edit[hidden]{display:none}#stats{display:grid;grid-template-columns:1fr 1fr;gap:9px 18px;margin:0;font-size:15px;color:var(--dim)}#stats div{display:grid;grid-template-columns:1fr auto;align-items:baseline;gap:3px 8px}#stats b{display:inline;font-size:19px;color:#fff;font-weight:800;line-height:1}#stats i{grid-column:1/-1;height:4px;background:#ffffff24;border-radius:2px;overflow:hidden;margin:0}#stats u{display:block;height:100%;background:#f23a1d;border-radius:2px;transition:width .35s}#stats .up1,#eS .up1{color:var(--ok)}
#tiles{display:grid;grid-template-columns:repeat(4,1fr);gap:8px}#tiles button{height:82px;padding:10px 2px 8px;background:#1a1b20e6;border-radius:8px;font-size:17px;font-weight:700;display:grid;align-content:space-between;justify-items:center}#tiles button:active{background:#f23a1d}#gGo button{flex:0 0 auto;background:#1a1b20e6;min-height:56px;padding:8px 16px}#gGo .go{flex:1;background:var(--red);font-size:24px}
#edit{background:#101115ed;border-radius:14px 14px 0 0;padding-top:12px}.eh{display:flex;align-items:center;gap:10px}.eh h3{margin:0;font:900 27px/1 'Saira Extra Condensed',sans-serif}#eS{flex:1;display:flex;align-items:center;gap:8px;font-size:16px;font-weight:700;color:var(--dim);white-space:nowrap}#eS .cls{font-size:16px;padding-left:6px}#eS .cls i{font-size:15px;margin-left:6px;padding:3px 5px 2px}.eh button{min-height:42px;padding:4px 14px;background:#2a2b31}.eh #gUn{padding:4px 12px}.eh #eOk{background:var(--red);font-weight:800}
#chips button{background:#26272d}#opts .hs button{background:#26272d}#opts .hs.car button{width:148px;min-height:122px;padding:4px 8px 8px;display:grid;align-content:end;justify-items:start;gap:3px;position:relative;overflow:hidden}#opts .hs.car img{width:100%;height:78px;object-fit:contain;display:block;background:linear-gradient(#3a3b42,#26272d);border-radius:4px}#opts .hs.car b{font-size:19px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;max-width:100%}#opts .hs.car .cls{position:absolute;left:12px;top:8px;font-size:15px;padding-left:6px;display:inline-flex}#opts .hs.car .cls i{font-size:14px;margin-left:5px;padding:3px 5px 2px}
@media(orientation:landscape) and (max-height:560px){#hub,#gar .sheet{position:absolute;right:calc(14px + var(--sr));top:calc(70px + var(--st));bottom:calc(12px + var(--sb));width:min(44%,400px);margin:0;border-radius:12px}#hub{align-content:end}#hub{background:#101115d9;padding:12px 14px}#gar .sheet{top:calc(12px + var(--st));padding:10px 14px}#gMid{width:52%}#gar.ed .top{width:52%}#tiles button{height:70px}}
</style>
<script src="https://cdn.jsdelivr.net/npm/three@0.149.0/build/three.min.js"></script>""",1)

r("cam.position.set(0,g?1.55:1.7,port","GS.sign.visible=g||!port;cam.position.set(0,g?1.55:1.7,port")
r("['Final em '+LENS[S.dist]+' m',v[1]+' km/h']","['Velocidade',v[1]+' km/h']")
# ================= 4. AUTÓDROMO =================
r("const CH=[],CW=230","let TRK=0;const CH=[],CW=230")
r("for(const c of CH){const F=Q<1?c.f*.7:c.f;","for(const c of CH){if(c.k>=0&&c.k!=TRK){c.o.visible=false;continue}const F=Q<1?c.f*.7:c.f;")
r("CH.push({o,a:o.position.x-9,b:o.position.x+9,f:380})}","CH.push({o,a:o.position.x-9,b:o.position.x+9,f:380,k:o.trk==null?-1:o.trk})}")
r("const dyn=new Set([W.sky,finG,","const dyn=new Set([W.sky,W.sf,finG,")
i=s.index(" {CH.forEach(c=>c.o.visible=true);W.rain.visible=false;");j=s.index("\n",i)
s=s[:i]+""" W.envs=[];for(const t of[0,1]){setTrack(t);W.envs.pop();CH.forEach(c=>c.o.visible=c.k<0||c.k==t);W.rain.visible=false;W.updateMatrixWorld(true);W.position.set(-140,-1.2,0);W.updateMatrixWorld(true);const ev=pm.fromScene(W,0,.3,1500).texture;W.position.set(0,0,0);W.updateMatrixWorld(true);W.envs[t]=ev}setTrack(S.tk==null?1:S.tk);"""+s[j:]
r("W.rain.visible=Q>0&&!calm;","W.rain.visible=Q>0&&!calm&&!TRK;")
r("CU.on.value=1;draw(W);CU.on.value=0;return}","CU.on.value=TRK?0:1;draw(W);CU.on.value=0;return}")
r("u.ex.value=sc===W?1.15:1.05;","u.ex.value=sc===W?(TRK?.5:1.15):1.05;")
r("function lampLights(x){","function lampLights(x){if(TRK){const k=W.key;k.intensity=3.5;k.position.set(x-8.4,5.6,6.0);k.target.position.set(x+.4,0,0);k.target.updateMatrixWorld();return}")
r("meCar.beam.visible=opCar.beam.visible=true;","meCar.beam.visible=opCar.beam.visible=!TRK;")
r("LEN=LENS[o.d==null?S.dist:o.d];finG.position.x=LEN;","setTrack(S.tk==null?1:S.tk);LEN=LENS[o.d==null?S.dist:o.d];finG.position.x=LEN;W.sf.position.x=LEN;W.sb(null);")
r("say(fx(p.et)+' s');r.mt=3}","say(fx(p.et)+' s');r.mt=3;W.sb(p)}")
r("outgoingLight=mix(outgoingLight,min(a/wt,vec3(6.)),clamp(k,0.,.9)*uOn);}","outgoingLight=mix(outgoingLight,min(a/wt,vec3(6.)),clamp(k,0.,.9)*uOn);${road?'vec2 gq=vUv*vec2(28.,14.);float gr=fract(sin(dot(floor(gq*62.),vec2(12.99,78.23)))*43758.5)*.6+fract(sin(dot(floor(gq*23.),vec2(39.3,11.1)))*24634.6)*.4;outgoingLight*=mix(1.,.8+.4*gr,clamp(1.5-length(vViewPosition)*.11,0.,1.));':''}}")
# construção
r("\n}\nconst skT=",r"""
 /* ---------- autódromo de arrancada, fim de tarde ---------- */
 const shared=new Set([W.sky,W.rain,W.key,W.key.target,finG,l,...W.pl,...W.children.filter(o=>o.isLight)]);for(const o of W.children)o.trk=shared.has(o)?-1:0;CH.forEach(c=>c.k=0);
 const st_m=std('#8d9095',.5,.6),st_=()=>st_m;
 // pista: asfalto claro com trilhos de borracha
 {const C1=cv(1024,512,(g,w,h)=>{g.fillStyle='#514f52';g.fillRect(0,0,w,h);const im=g.getImageData(0,0,w,h),d=im.data;for(let y=0;y<h;y++)for(let x=0;x<w;x++){const o=(y*w+x)*4,n=(fbm(x/w*14,y/h*7,14,3)-.47)*34+(Math.random()-.5)*30;d[o]+=n;d[o+1]+=n;d[o+2]+=n}g.putImageData(im,0,0);const py=z=>(z+7)/14*h;
   for(const z0 of[LZ,-LZ])for(const e of[-.82,.82])for(let i=0;i<26;i++){g.fillStyle=`rgba(16,15,17,${rnd(.05,.13)})`;const q=rnd(-.42,.42)*(i<16?.6:1);g.fillRect(0,py(z0+e+q)-7,w,rnd(5,16))}
   for(const z0 of[LZ,-LZ]){g.fillStyle='rgba(26,25,27,.28)';g.fillRect(0,py(z0-1.1),w,py(z0+1.1)-py(z0-1.1))}
   g.fillStyle='#ece9e2';for(const z of[-5.2,5.2])g.fillRect(0,py(z)-3,w,6);g.fillRect(0,py(-.09)-2,w,4);g.fillRect(0,py(.09)-2,w,4);for(let i=0;i<1700;i++){g.fillStyle='rgba(90,88,90,.5)';const z=[-5.2,5.2,-.09,.09][i%4];g.fillRect(rnd(0,w),py(z)+rnd(-3,3),rnd(1,5),rnd(1,2))}
   g.strokeStyle='rgba(30,29,31,.5)';g.lineWidth=2;for(const x of[256,768]){g.beginPath();g.moveTo(x,0);g.lineTo(x,h);g.stroke()}});
  const C2=cv(256,256,(g,w,h)=>{g.fillStyle='rgb(0,196,0)';g.fillRect(0,0,w,h);const py=z=>(z+7)/14*h;for(const z0 of[LZ,-LZ])for(const e of[-.82,.82]){const q=g.createLinearGradient(0,py(z0+e-.6),0,py(z0+e+.6));q.addColorStop(0,'rgba(0,95,0,0)');q.addColorStop(.5,'rgba(0,95,0,1)');q.addColorStop(1,'rgba(0,95,0,0)');g.fillStyle=q;g.fillRect(0,py(z0+e-.6),w,py(1.2)-py(0))}for(let i=0;i<900;i++){g.fillStyle=`rgba(0,${rnd(80,230)|0},0,.16)`;g.fillRect(rnd(0,w),rnd(0,h),rnd(2,22),1)}});
  const a=tex(C1),b=tex(C2,false);for(const t of[a,b])t.wrapS=t.wrapT=T.RepeatWrapping;a.repeat.set(L/28,1);b.repeat.set(L/28,1);a.anisotropy=16;const m=mesh(new T.PlaneGeometry(L,14),mirrorMat(new T.MeshStandardMaterial({map:a,roughnessMap:b,roughness:1,envMapIntensity:.3}),1),L/2-120,0,0,W);m.rotation.x=-PI/2;m.layers.set(1);m.receiveShadow=true;
  const pd=tex(cv(1024,256,(g,w,h)=>{const q=g.createLinearGradient(0,0,w,0);q.addColorStop(0,'rgba(14,14,15,0)');q.addColorStop(.1,'rgba(14,14,15,.72)');q.addColorStop(.6,'rgba(14,14,15,.6)');q.addColorStop(1,'rgba(14,14,15,0)');g.fillStyle=q;g.fillRect(0,0,w,h);g.globalCompositeOperation='destination-out';for(let i=0;i<700;i++){g.fillStyle=`rgba(0,0,0,${rnd(.04,.25)})`;g.fillRect(rnd(0,w),rnd(0,h),rnd(20,160),rnd(.6,2))}}));
  for(const z of[LZ,-LZ]){const q=mesh(new T.PlaneGeometry(110,3.5),new T.MeshStandardMaterial({map:pd,transparent:true,roughness:.32,envMapIntensity:.8,depthWrite:false}),24,.006,z,W);q.rotation.x=-PI/2;q.layers.set(1);q.receiveShadow=true;q.renderOrder=-3}}
 let mu;
 // grama, via de retorno e muros
 {const gt=tex(cv(512,512,(g,w,h)=>{g.fillStyle='#66702f';g.fillRect(0,0,w,h);const im=g.getImageData(0,0,w,h),d=im.data;for(let y=0;y<h;y++)for(let x=0;x<w;x++){const o=(y*w+x)*4,n=(fbm(x/w*10,y/h*10,10,6)-.5)*60+(Math.random()-.5)*36;d[o]+=n*1.05;d[o+1]+=n;d[o+2]+=n*.5}g.putImageData(im,0,0)}));gt.wrapS=gt.wrapT=T.RepeatWrapping;gt.repeat.set(210,60);gt.anisotropy=8;const m=mesh(new T.PlaneGeometry(3000,900),std('#fff',1,0,{map:gt,envMapIntensity:.4}),560,-.03,0,W);m.rotation.x=-PI/2;m.layers.set(1);
  for(const s of[1,-1]){const q=mesh(new T.PlaneGeometry(L,3.6),std('#77736f',.95),L/2-120,.0,s*10.2,W);q.rotation.x=-PI/2;q.layers.set(1)}
  mu=tex(cv(2048,96,(g,w,h)=>{const S=[['#f0ece4','GROWSE MKT','#c92c14'],['#c92c14','ARRANCADA GROWSE','#fff'],['#16171b','GROWSE MKT','#fff'],['#f0ece4','MARKETING EM ALTA ROTAÇÃO','#16171b']];S.forEach(([b,t,f],i)=>{g.fillStyle=b;g.fillRect(i*w/4,0,w/4,h);g.fillStyle=f;g.font='900 72px '+FNT;g.textAlign='center';g.textBaseline='middle';g.fillText(t,(i+.5)*w/4,h/2+4,w/4-40)});for(let i=0;i<700;i++){g.fillStyle=`rgba(30,24,20,${rnd(0,.18)})`;g.fillRect(rnd(0,w),h-rnd(0,46)*Math.random(),rnd(2,26),rnd(1,8))}for(let i=0;i<16;i++){g.fillStyle='rgba(0,0,0,.4)';g.fillRect(i*128,0,2,h)}}));mu.wrapS=T.RepeatWrapping;mu.anisotropy=8;
  for(const s of[1,-1]){const g=new T.PlaneGeometry(L,.95),u=g.attributes.uv;for(let i=0;i<u.count;i++)u.setX(i,u.getX(i)*Math.round(L/24));const m=mesh(g,std('#fff',.7,0,{map:mu,envMapIntensity:.7}),L/2-120,.475,s*6.6,W);if(s>0)m.rotation.y=PI;mesh(box(L,.1,.42),std('#b9b3aa',.9),L/2-120,.98,s*6.8,W);mesh(new T.PlaneGeometry(L,1.0),std('#a7a199',.9,0,DS),L/2-120,.5,s*7.02,W)}
  const fe=tex(cv(64,64,g=>{g.strokeStyle='rgba(215,218,222,.85)';g.lineWidth=2.2;for(let i=-64;i<=64;i+=32){g.beginPath();g.moveTo(i,0);g.lineTo(i+64,64);g.moveTo(i+64,0);g.lineTo(i,64);g.stroke()}}));fe.wrapS=fe.wrapT=T.RepeatWrapping;fe.repeat.set(L/.5,5);for(const s of[1,-1]){const m=mesh(new T.PlaneGeometry(L,2.5),new T.MeshBasicMaterial({map:fe,transparent:true,opacity:.4,depthWrite:false,color:'#c8c4bd',...DS}),L/2-120,2.25,s*7.15,W);m.layers.set(1)}
  const ps=[];for(let x=-60;x<XM;x+=5)for(const s of[1,-1])ps.push([x,1.8,s*7.16]);inst(new T.CylinderGeometry(.045,.045,3.6,6),std('#9a9da1',.5,.6),ps,1,190)}
 // arquibancadas com cobertura e torcida
 {const cz=std('#6f6a64',.95),st2=std('#e8e4dc',.5,.3),rf=std('#c92c14',.55,.2,DS),bd=[],hdz=[],fg=[],stp=[],clm=[],COL=['#c4281a','#f2efe8','#22365f','#d8a02a','#1f5b43','#2b2c31','#7d2f86','#e4703a','#5c86b8'];
  for(const[x0,ln,s,rows]of[[-14,58,1,8],[-14,46,-1,8],[62,54,1,7],[96,60,-1,8],[380,46,1,7],[380,46,-1,7],[782,46,1,7],[782,46,-1,7]]){const z0=13.2;
   for(let r=0;r<rows;r++){const y=1.3+r*.52,z=s*(z0+r*.95);stp.push([x0+ln/2,y/2,z,[ln,y,.95]]);for(let i=0;i<ln/.66;i++)if(Math.random()<.68){const X=x0+.4+i*.66+rnd(-.1,.1),c=COL[Math.random()*COL.length|0];bd.push([X,y+.42,z+s*.12,[1,rnd(.85,1.15),1],rnd(-.3,.3),c]);hdz.push([X-rnd(-.04,.04),y+.86,z+s*.1,[1,1,1],0,sk[Math.random()*4|0]])}}
   const y1=1.3+rows*.52,zb=s*(z0+rows*.95),bn=mesh(new T.PlaneGeometry(ln,1.1),new T.MeshBasicMaterial({map:(()=>{const t=mu.clone();t.needsUpdate=true;t.repeat.set(ln/24,1);t.offset.x=.25;return t})(),color:'#d8d2c8'}),x0+ln/2,.75,s*(z0-.49),W);if(s>0)bn.rotation.y=PI;
   const rr=mesh(box(ln+2,.16,rows*.95+3),rf,x0+ln/2,y1+3.5,s*(z0+rows*.5-.2),W);rr.rotation.x=s*-.1;mesh(box(ln+2,.6,.12),st2,x0+ln/2,y1+3.0,s*(z0-1.65),W);
   for(let x=x0+2;x<x0+ln;x+=9){clm.push([x,(y1+3.6)/2,zb,[1,y1+3.6,1]]);fg.push([x,y1+4.7,s*(z0-1.2),[1,1,1],0,COL[(x|0)%4]])}}
  inst(box(1,1,1),cz,stp,0,700);inst(new T.CylinderGeometry(.11,.11,1,8),st2,clm,0,500);inst(new T.CylinderGeometry(.2,.14,.62,7),std('#fff',.9),bd,1,330);inst(new T.SphereGeometry(.115,7,5),std('#fff',.7),hdz,1,330);const f2=new T.PlaneGeometry(1.25,.72);f2.translate(-.62,.5,0);inst(f2,std('#fff',.8,0,{...DS,emissive:'#221a14'}),fg);inst(new T.CylinderGeometry(.03,.03,2.2,5),st2,fg.map(a=>[a[0],a[1]-.3,a[2]]));
  // gente encostada no muro, perto da largada
  const ss=[];for(let i=0;i<46;i++)ss.push([rnd(-18,70),.0,(i%2?1:-1)*rnd(7.7,8.5),i%2?1:-1]);cg.forEach((g,gi)=>{const pp=ss.filter((_,i)=>(i*7+3)%5<2==!!gi),cols=[sh,['#1d2430','#2b3a55','#26221f','#4a4238'],sk,['#15100e','#2c1a10','#0e0c0c','#5a3a1e']];parts3(g).forEach((o,pi)=>{W.crowd.push(inst(o,std('#fff',pi==2?.6:.85),pp.map((a,i)=>[a[0],a[1],a[2],[1,1,1],a[3]>0?PI/2:-PI/2,cols[pi][(i*(pi*3+5)+i%7)%cols[pi].length]]),1))})})}
 // torre de controle
 {const G=new T.Group();G.position.set(47,0,-17.5);W.add(G);const wh=std('#ece8e0',.6),gl_=new T.MeshPhysicalMaterial({color:'#1a2530',roughness:.05,metalness:.4,envMapIntensity:1.6}),rd=std('#c92c14',.5);mesh(box(7,8,7),wh,0,4,0,G);for(let y=2;y<8;y+=2.2)mesh(box(7.1,.9,5.4),gl_,0,y,0,G);mesh(box(9,.4,9),rd,0,8.2,0,G);mesh(box(8.4,2.6,8.4),gl_,0,9.7,0,G);for(const a of[-1,1])for(const b of[-1,1])mesh(box(.2,2.6,.2),wh,a*4.15,9.7,b*4.15,G);mesh(box(9.4,.5,9.4),wh,0,11.2,0,G);mesh(new T.CylinderGeometry(.05,.08,5,6),st_(),1.5,13.9,0,G);
  const t=tex(cv(1024,200,(g,w,h)=>{g.fillStyle='#c92c14';g.fillRect(0,0,w,h);g.fillStyle='#fff';g.font='900 170px '+FNT;g.textAlign='center';g.textBaseline='middle';g.fillText('GROWSE MKT',w/2,h/2+8,w-70)})),bm=new T.MeshBasicMaterial({map:t});for(const[x,z,r]of[[-4.75,0,-PI/2],[0,4.75,0]]){const q=mesh(new T.PlaneGeometry(8.6,1.7),bm,x,12.35,z,G);q.rotation.y=r}}

 // torres de luz
 {const p=[],h=[],la2=[];for(let x=-30;x<XM;x+=74)for(const s of[1,-1]){const X=x+(s>0?0:37);p.push([X,9,s*12]);h.push([X,18,s*11.7]);for(let i=0;i<4;i++)for(let j=0;j<2;j++)la2.push([X-1.35+i*.9,17.65+j*.7,s*11.45])}inst(new T.CylinderGeometry(.1,.2,18,8),st_(),p);inst(box(3.8,1.6,.16),std('#3a3c40',.6,.5),h);inst(box(.62,.46,.12),new T.MeshBasicMaterial({color:new T.Color('#fff1d6').multiplyScalar(2.6)}),la2)}
 // marcação de distância e blocos de espuma no meio
 {for(let d=100;d<=700;d+=100)for(const s of[1,-1]){const m=mesh(new T.PlaneGeometry(2,1),new T.MeshBasicMaterial({map:tex(cv(256,128,(g,w,h)=>{g.fillStyle='#16171b';g.fillRect(0,0,w,h);g.fillStyle='#ffd23c';g.font='900 104px '+FNT;g.textAlign='center';g.textBaseline='middle';g.fillText(d+' m',w/2,h/2+6)}))}),d,1.7,s*6.75,W);m.rotation.y=s>0?PI+.9:-.9}
  const fo=[];for(let x=18;x<XM;x+=20)fo.push([x,.09,0,[1,1,1],0,(x/20|0)%2?'#f2efe8':'#e0451f']);inst(box(.5,.18,.16),std('#fff',.8),fo,0,200)}
 // árvores e morros
 {const lm=new T.MeshStandardMaterial({map:leaf,alphaTest:.5,roughness:.9,color:'#e8d2a0',...DS}),lf=[];for(let i=0;i<190;i++){const s=i%2?1:-1,X=-110+i*7+rnd(-4,4),z=s*rnd(38,66),h=rnd(5,9.5);for(let j=0;j<4;j++)lf.push([X+rnd(-4,4),h*.42+rnd(-1,1.6),z+rnd(-2,2),[rnd(8,13),h*rnd(.8,1.15),1],j*.8+rnd(-.3,.3)])}for(let i=0;i<34;i++)for(let j=0;j<3;j++)lf.push([XM+90+rnd(0,30),3.6,(i-17)*7+rnd(-2,2),[9,8.5,1],j*1.05]);inst(new T.PlaneGeometry(1,1),lm,lf,1,900);
  for(const[Rr,H,c,sd]of[[1120,150,'#8f93b0',3],[900,92,'#6d7a7c',9],[720,44,'#53603f',17]]){const p=[],ix=[],n=150;for(let i=0;i<=n;i++){const a=i/n*2*PI,h=H*(.25+1.1*fbm(i/n*12,sd,12,sd));p.push(450+Math.cos(a)*Rr,-4,Math.sin(a)*Rr,450+Math.cos(a)*Rr,h,Math.sin(a)*Rr);if(i<n){const o=i*2;ix.push(o,o+1,o+2,o+1,o+3,o+2)}}const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(p,3));g.setIndex(ix);const m=mesh(g,new T.MeshBasicMaterial({color:c,fog:false,...DS}),0,0,0,W);m.frustumCulled=false}}
 // dirigível da Growse
 {const G=new T.Group();G.position.set(420,74,-120);G.rotation.y=.5;W.add(G);G.big=1;const t=tex(cv(1024,512,(g,w,h)=>{g.fillStyle='#f4f0e8';g.fillRect(0,0,w,h);g.fillStyle='#c92c14';g.fillRect(0,h*.66,w,h*.2);g.font='900 120px '+FNT;g.textAlign='center';g.textBaseline='middle';for(const x of[.25,.75]){g.fillStyle='#c92c14';g.fillText('GROWSE MKT',w*x,h*.5,400)}})),b=mesh(new T.SphereGeometry(1,36,20),std('#fff',.5,0,{map:t}),0,0,0,G);b.scale.set(21,6.4,6.4);for(const[y,z,r]of[[4,0,0],[-4,0,0],[0,4,PI/2],[0,-4,PI/2]]){const f=mesh(box(6,4.4,.25),std('#c92c14',.6),-17,y,z,G);f.rotation.x=r}mesh(box(6,1.6,1.8),std('#2b2c31',.5),1,-6.9,0,G)}
 // caixa de brita no fim e boxes atrás da largada
 {const q=mesh(new T.PlaneGeometry(120,13),std('#b79a6a',1),XM+80,.01,0,W);q.rotation.x=-PI/2;q.layers.set(1);const c=['#c92c14','#f0ece4','#22365f','#d8a02a'];for(let i=0;i<9;i++){const z=(i-4)*9,x=-46-((i*5)%3)*5,G=new T.Group();G.position.set(x,0,z);W.add(G);if(i%3==0){mesh(box(11,3.2,2.6),std(c[(i/3|0)%4],.5,.2),0,2.2,0,G);mesh(box(2.4,2.4,2.5),std('#e9e6df',.4,.3),6.9,1.7,0,G);mesh(box(12,.5,2.4),std('#1a1a1d',.8),1,.45,0,G)}else{const r=mesh(new T.ConeGeometry(4.2,1.7,4),std(c[i%4],.8,0,DS),0,3.7,0,G);r.rotation.y=PI/4;for(const a of[-1,1])for(const b of[-1,1])mesh(new T.CylinderGeometry(.05,.05,2.9,6),st_(),a*2.8,1.45,b*2.8,G);mesh(box(3,.9,1),std('#3a3c40',.6),0,.45,0,G)}}}
 gan('ARRANCADA GROWSE','#fff','#16171b').position.x=14;
 // placar eletrônico depois da chegada
 {const G=W.sf=new T.Group();W.add(G);const c=cv(1024,512,()=>{}),g=c.getContext('2d'),t=tex(c),m=new T.MeshBasicMaterial({map:t,color:new T.Color(1.5,1.5,1.5)});for(const s of[1,-1]){const q=mesh(new T.PlaneGeometry(6.4,3.2),m,22,5.6,s*10.6,G);q.rotation.y=-PI/2+s*.32;const b=mesh(box(.3,3.6,6.8),std('#1a1b1f',.6,.4),22.3,5.6,s*10.7,G);b.rotation.y=s*.32;for(const e of[-2,2])mesh(new T.CylinderGeometry(.13,.13,4,8),st_(),22.4,2,s*10.7+e,G)}
  W.sb=p=>{g.fillStyle='#08090b';g.fillRect(0,0,1024,512);g.textBaseline='middle';g.fillStyle='#ff4326';g.font='900 92px '+FNT;g.textAlign='center';g.fillText(p?'TEMPO':'GROWSE MKT',512,80);g.fillStyle='#ffd23c';g.font=(p?'900 230px ':'900 170px ')+FNT;g.fillText(p?fx(p.et)+' s':LEN+' METROS',512,250,960);g.fillStyle='#fff';g.font='900 110px '+FNT;g.fillText(p?(p.tv*3.6|0)+' km/h':'ACELERA!',512,430,960);t.needsUpdate=true}}
 // céu do fim de tarde
 {const w=1024,h=512,st=[[0,24,58,122],[.2,48,96,164],[.32,104,132,176],[.4,186,126,164],[.455,240,140,128],[.5,255,136,92],[.52,140,110,86],[1,80,74,64]],su=.105,sv=.415,c=cv(w,h,g=>{const im=g.createImageData(w,h),d=im.data;for(let y=0;y<h;y++){const v=y/h;let i=0;while(st[i+1][0]<v)i++;const k=(v-st[i][0])/(st[i+1][0]-st[i][0]);for(let x=0;x<w;x++){const o=(y*w+x)*4,el=Math.max(.02,.5-v),n=fbm(x/w*10,3+.5/(el+.08)+v*2,10),m=fbm(x/w*20,7+.8/(el+.08),20),cc=cl((n*.7+m*.3-.47)*5.5,0,1)*cl((.5-v)*12,0,1)*.85,dx=Math.min(Math.abs(x/w-su),1-Math.abs(x/w-su))*2,dy=(v-sv),gl=Math.exp(-(dx*dx*9+dy*dy*40)),C=[lp(214,255,gl),lp(176,214,gl),lp(170,168,gl)],sh_=cl((n-.62)*3,0,.5);for(let j=0;j<3;j++){let q=lp(lp(st[i][j+1],st[i+1][j+1],k),C[j]*(1-sh_*[.35,.3,.12][j]),cc);q=q+[120,84,34][j]*gl*(v<.5?1:.15);d[o+j]=Math.min(255,q)}d[o+3]=255}}g.putImageData(im,0,0)});W.sky2=tex(c);W.sky1=W.sky.material.map;const a=su*2*PI,ph=sv*PI,sn=mesh(new T.SphereGeometry(26,20,14),new T.MeshBasicMaterial({color:new T.Color('#ffe6b0').multiplyScalar(9),fog:false}),-Math.cos(a)*Math.sin(ph)*1200,Math.cos(ph)*1200,Math.sin(a)*Math.sin(ph)*1200,W.sky);W.sun=sn}
 for(const o of W.children)if(o.trk==null)o.trk=1;CH.forEach(c=>{if(c.k==null)c.k=1});W.sf.trk=1;
}
function setTrack(t){TRK=t;for(const o of W.children)if(o.trk>=0)o.visible=o.trk==t;W.sky.material.map=t?W.sky2:W.sky1;W.sky.material.color.setScalar(t?1.55:1);mFi.uniforms.sa.value=t?1.28:1;W.sun.visible=!!t;W.fog.color.set(t?'#d9bfa2':'#3d434f');W.fog.near=t?90:45;W.fog.far=t?1500:560;const L=W.children.filter(o=>o.isHemisphereLight||o.isDirectionalLight&&o!==W.key);for(const l of L)if(l.isHemisphereLight){l.color.set(t?'#b9cdf0':'#7f8fd0');l.groundColor.set(t?'#8a7a58':'#3c2a28');l.intensity=t?.18:.5}else l.intensity=t?.15:.3;W.pl.forEach(p=>p.intensity=t?0:1.25);W.key.color.set(t?'#ffb878':'#ffd2a0');if(W.envs[t])W.environment=W.envs[t]}
const skT=""")
# ---------- escolha da pista ----------
r('<div class="row" id="distL"></div><div id="bossL">','<div class="row" id="tkL"></div><div class="row" id="distL"></div><div id="bossL">')
r('<label>Distância</label><div class="row" id="dDist"></div>','<label>Pista e distância</label><div class="row" id="dTk"></div><div class="row" id="dDist"></div>')
r("function distUI(){","""const tkOn=()=>S.tk==null?1:S.tk;
function distUI(){for(const e of['tkL','dTk'])$(e).innerHTML=['Avenida à noite','Autódromo'].map((t,i)=>`<button data-k="${i}" style="${tkOn()==i?'box-shadow:inset 0 0 0 2px #fff':''}">${t}</button>`).reverse().join('');""")
r("for(const e of['distL','dDist'])$(e).onclick=","for(const e of['tkL','dTk'])$(e).onclick=v=>{const b=v.target.closest('[data-k]');if(b){net.sT=Math.max(Date.now(),(net.sT||0)+1);S.tk=+b.dataset.k;save();distUI();if(net.rm)duoPub()}};\nfor(const e of['distL','dDist'])$(e).onclick=")
r("eq:eqOn(),sT:net.sT||0}","eq:eqOn(),tk:tkOn(),sT:net.sT||0}")
r("S.eq=q.eq?1:0;save();distUI();","S.eq=q.eq?1:0;if(q.tk!=null)S.tk=q.tk?1:0;save();distUI();")
r("<h2>Reis da avenida</h2>","<h2>Reis da arrancada</h2>")
r("window.__g={thumbs,","window.__g={setTrack,thumbs,")

r("ti:{value:0},ex:{value:1},","ti:{value:0},ex:{value:1},sa:{value:1},");r("uniform float sp,ti,ex,nz;","uniform float sp,ti,ex,nz,sa;")

r("c=mix(vec3(lu),c,.9);","c=mix(vec3(lu),c,.9*sa);");r("c=mix(c,c*c*(3.-2.*c),.22);","c=mix(c,c*c*(3.-2.*c),.22+(sa-1.)*1.3);")

r("boi:{n:16,","formiga:{n:3,f:92,u:.8,d:1.7},marmita:{n:4,f:100,u:.7,d:1.8},perua:{n:4,f:88,u:1.1,d:2},jipinho:{n:4,f:94,u:.6,d:1.6,tb:1,ht:1.25},formt:{n:3,f:80,u:1.6,d:2.8,tb:2,ht:1.2,pop:1},boi:{n:16,")
r("const p=PROF[c.c.id],","const p=PROF[c.c.id]||PROF.bola,")

r("const N0=.58,N1=.77;","const N0=.58,N1=.85;")

r("$('load').textContent='Troque na hora certa. No vermelho, o motor explode.'","$('load').textContent='Troque no verde, estique no laranja. No vermelho, o motor pode explodir.'")
#@@FIM4
open(P,'w').write(s)
