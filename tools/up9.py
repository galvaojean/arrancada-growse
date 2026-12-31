import subprocess,re
subprocess.run(['python3','/home/claude/m/up8.py'],check=True)
P='/home/claude/g/index.html';s=open(P).read()
def r(a,b,n=1):
    global s
    c=s.count(a)
    assert c==n,(c,a[:140]);s=s.replace(a,b)
def cut(a,b,new):
    global s
    assert s.count(a)==1,(s.count(a),a[:90]);i=s.index(a);j=s.index(b,i);s=s[:i]+new+s[j:]
# ================= 1. BORBOLETA E REDUÇÃO =================
r("else if(S.cl){clutchIn(p)","else if(S.cl==1){clutchIn(p)")
r("S.runs<3&&p.g==1?(S.cl?","S.runs<3&&p.g==1?(S.cl==1?")
r("'Última marcha':S.cl?(p.clu","'Última marcha':S.cl==1?(p.clu")
r("if(S.cl)pr=Math.round(pr*1.5)","if(S.cl)pr=Math.round(pr*(S.cl==1?1.5:1.2))")
r("if(S.cl&&p.g&&p.g<p.s.n){const y=syncR","if(S.cl==1&&p.g&&p.g<p.s.n){const y=syncR")
r("'Câmbio: '+(S.cl?'embreagem':'toque')}","'Câmbio: '+['toque','embreagem','borboleta'][S.cl||0];$('hud').classList.toggle('pad',S.cl==2)}")
r("S.cl=S.cl?0:1;save();setUI();toast(S.cl?'Segure no verde, solte no azul. Prêmio 50% maior':'Um toque troca a marcha')","S.cl=((S.cl||0)+1)%3;save();setUI();toast(['Um toque troca a marcha. O botão Reduz volta uma','Segure no verde, solte no azul. Prêmio 50% maior','Borboleta: + sobe, − reduz. Prêmio 20% maior'][S.cl])")
r("// embreagem: segura (giro cai)","""// redução: volta uma marcha para o motor encher de novo; não deixa se o giro passar do limite
function down(p){if(p.dead||p.fin||p.g<2||p.cut>.03||p.clu)return null;const q=p.v/p.s.vg[p.g-2];if(q>1.09)return'Giro alto demais';p.g--;p.cut=.15;p.ct=.15;p.dn=(p.dn||0)+1;return'Reduziu para '+p.g+'ª'}
// embreagem: segura (giro cai)""")
r("function relShift(){","""function doDown(){if(mode!='race'||!race||race.ph=='end')return;const q=down(race.me);if(!q)return;const ok=q[0]=='R';if(ok){burst(700,.09,.35);burst(2600,.07,.18,'bandpass');buzz(18);if(meCar.c.ex.length)race.flame=.18}else buzz([12,20,12]);say(q,ok?'#7cc4ff':'#ffc05c')}
function relShift(){""")
r('<button id="bCam">Câmera</button>','<button id="bDn" aria-label="Reduzir marcha"><b>−</b>Reduz</button><button id="pDn" class="pd" aria-label="Reduzir marcha"><b>−</b><span>Reduz</span></button><button id="pUp" class="pd" aria-label="Subir marcha"><b>+</b><span>1ª</span></button><button id="bCam">Câmera</button>')
r("hold($('bNos'),()=>useNos());","hold($('bNos'),()=>useNos());hold($('pUp'),()=>{audio();doShift()});for(const e of['pDn','bDn'])hold($(e),()=>{audio();doDown()});")
r("if(e.code=='KeyN')useNos()});","if(e.code=='KeyN')useNos();if(/ArrowDown|KeyQ/.test(e.code))doDown()});")
r("if(gb.z!==z){gb.z=z;gb.classList.remove('now','or','rd');z&&gb.classList.add(z)}}","if(gb.z!==z){gb.z=z;for(const e of[gb,$('pUp')]){e.classList.remove('now','or','rd');z&&e.classList.add(z)}}const u=$('pUp').lastChild,ut=p.g==0?'Engata 1ª':p.g>=p.s.n?'Última':(p.g+1)+'ª';if(u.textContent!=ut)u.textContent=ut;const lo=p.g>1&&!p.dead&&!p.fin&&!(p.cut>.03)&&p.v/p.s.vg[p.g-2]<.84,can=p.g>1&&!p.dead;for(const e of['pDn','bDn'])if($(e).lo!==lo+'|'+can){$(e).lo=lo+'|'+can;$(e).classList.toggle('lo',lo);$(e).classList.toggle('off',!can)}}")
r("'Segure Acelera até a faixa verde. Na luz verde, toque em Engata 1ª.'","'Segure Acelera até a faixa verde. Na luz verde, toque em '+(S.cl==2?'+.':'Engata 1ª.')")
# ================= 2. AQUECER PNEUS E ÓLEO =================
r('<div id="tyre" hidden><span id="tyL"></span><div><i id="tyB"></i><b></b></div></div>','<div id="warm" hidden><p id="wL"></p><div class="wb"><span>Pneus</span><i><u id="wT"></u><s style="left:51.8%;width:23.8%"></s></i></div><div class="wb"><span>Óleo</span><i><u id="wO"></u><s style="left:50%;width:25%"></s></i></div><small id="wA"></small></div>')
r("green:(calm?6.6:8.4)+h*1.1,tt:.25,","green:(calm?7.6:10.6)+h,h9:h,tt:.25,oi:.15,")
i=s.index(" const w0=calm?.6:3.2,w1=r.green-2.4");j=s.index(" {const ox=r.op?r.op.x:r.ox,dr=(g,v)",i)
s=s[:i]+r""" const w0=calm?.6:2,w1=r.green-2.4,wm=r.ph=='stage'&&r.t>w0&&r.t<w1&&!p.g;r.bo=wm&&gas?1:0;
 // acelerar esquenta o pneu depressa e o óleo devagar; em marcha lenta o óleo segue subindo e o pneu esfria um pouco
 if(wm){if(gas){r.tt=Math.min(1.35,r.tt+dt*.31);r.oi=Math.min(1.2,r.oi+dt*.155);meCar.wh.forEach((w,i)=>{if(i>1)w.rotation.z-=w.sg*46*dt});if(Math.random()<dt*26)for(const s of[1,-1])puff(p.x+uv2x(meCar.c,meCar.c.wr)-.35,.22,LZ+s*meCar.c.W*.8,rnd(-2.2,-.6),rnd(.4,1.4),s*rnd(.1,.8),rnd(1.4,2.3),.6,rnd(2.6,4.4),meCar.k.sm||'#c4c6ca',0,meCar.k.sm?.42:.26);skidUpd(meCar,p.x,1)}else{r.tt=Math.max(.12,r.tt-dt*.05);r.oi=Math.min(1.2,r.oi+dt*.06)}
  if(r.op||net.op&&net.op.b){if(Math.random()<dt*14)for(const s of[1,-1])puff(opCar.position.x+uv2x(opCar.c,opCar.c.wr)-.35,.22,-LZ+s*opCar.c.W*.8,rnd(-2,-.6),rnd(.4,1.3),s*rnd(.1,.8),rnd(1,1.8),.5,rnd(2.4,4),opCar.k.sm||'#c4c6ca',0,opCar.k.sm?.4:.24);opCar.wh.forEach((w,i)=>{if(i>1)w.rotation.z-=w.sg*46*dt})}}
 {const e=$('warm'),on=r.ph=='stage'&&r.t>w0-.3;if(e.hidden==on)e.hidden=!on;if(on){const T1=r.tt<.7?0:r.tt<=1.02?1:2,O1=r.oi<.6?0:r.oi<=.9?1:2,C=['#39a8ff','#35d873','#ff3a20'];$('wT').style.cssText='width:'+cl(r.tt/1.35*100,0,100)+'%;background:'+C[T1];$('wO').style.cssText='width:'+cl(r.oi/1.2*100,0,100)+'%;background:'+C[O1];
  const t=wm?(T1==0?'Segure Acelera para esquentar':T1==2?'Pneus quentes demais, solte':O1==0?'Pneus no ponto. Solte e espere o óleo':O1==2?'Óleo quente demais, solte':'Tudo no ponto'):T1==1&&O1==1?'Tudo no ponto':[['Pneus frios','','Pneus quentes'][T1],['óleo frio','','óleo quente'][O1]].filter(Boolean).join(' e ').replace(/^ó/,'Ó');if($('wL').textContent!=t)$('wL').textContent=t}}
 if(r.t>=w1&&!r.tq){r.tq=1;const k=r.tt<.7?lp(.86,1.06,cl(r.tt/.7,0,1)):r.tt<=1.02?1.06:lp(1.06,.9,cl((r.tt-1.02)/.33,0,1)),o=r.oi,co=o<.6?lp(1.7,1,o/.6):o<=.9?.8:1.35,hp=o<.6?lp(.93,1,o/.6):1;p.s={...p.s,mu:p.s.mu*k,cool:p.s.cool*co,hp:p.s.hp*hp}}
"""+s[j:]
# ================= 3. CONTA-GIROS NO CAPÔ =================
r("tx:'',nm:'',wb:0,","tg:CARS[i].drag?1:0,tx:'',nm:'',wb:0,")
r("'gr','wl','nc','bv','tx',","'gr','wl','nc','bv','tg','tx',")
r("k.wb=o.wb?1:0;","k.wb=o.wb?1:0;k.tg=o.tg?1:0;")
r("sc:c=>c.kit==3?'<p class=\"lab\">O kit Arrancada já usa o compressor no capô.</p>':cards('sc',['Liso','Entrada de ar'],c.sc),","sc:c=>(c.kit==3?'':cards('sc',['Liso','Entrada de ar'],c.sc).replace('class=\"hs\"','class=\"hs sm\"'))+cards('tg',['Sem conta-giros','Conta-giros no capô<small>Mostra o giro e a luz de troca</small>'],c.tg||0).replace('class=\"hs\"','class=\"hs sm\"'),")
r(" if(k.tint){const g2=O(S1.glass.clone());",""" if(k.tg){const al=Object.values(ms),x=FX-1.18,z=-.36,h=hit(al,V(x,3,z),V(0,-1,0)),y=(h?h.point.y:.85),G9=new T.Group();G9.position.set(x,y+.13,z);B.add(G9);const cn=document.createElement('canvas');cn.width=cn.height=160;const t=tex(cn);own.push(t);const bd=mesh(new T.CylinderGeometry(.1,.085,.09,28),S1.wiper,.045,0,0,G9);bd.rotation.z=PI/2;const fc=mesh(new T.CircleGeometry(.092,36),O(new T.MeshBasicMaterial({map:t})),-.002,0,0,G9);fc.rotation.y=-PI/2;const rg=mesh(new T.TorusGeometry(.097,.009,8,32),M.chr,0,0,0,G9);rg.rotation.y=PI/2;const lm=O(new T.MeshBasicMaterial({color:'#331008'})),l=mesh(new T.SphereGeometry(.03,16,12),lm,.02,.125,0,G9);mesh(new T.CylinderGeometry(.012,.016,.16,8),S1.wiper,.05,-.13,0,G9);G.tg={g:cn.getContext('2d'),t,l:lm,f:0};tgDraw(G.tg,0,8000,0)}
 if(k.tint){const g2=O(S1.glass.clone());""")
r("function mkCar(k){","""function tgDraw(o,q,red,on){const g=o.g,w=160,c=80;g.fillStyle='#0d0d10';g.fillRect(0,0,w,w);const an=r=>PI*.8+PI*1.4*cl(r/1.15,0,1),arc=(a,b,k,l)=>{g.strokeStyle=k;g.lineWidth=l;g.beginPath();g.arc(c,c,66,an(a),an(b));g.stroke()};arc(0,ZG,'#4a4a50',5);arc(ZG,ZO,'#35d873',11);arc(ZO,ZR,'#ff9d1c',11);arc(ZR,1.15,'#ff2414',11);g.fillStyle='#fff';g.textAlign='center';g.textBaseline='middle';g.font="800 21px 'Saira Condensed',sans-serif";for(let i=0;i<=red*1.15/1000;i++){const a=an(i*1000/red);g.fillText(i,c+Math.cos(a)*49,c+Math.sin(a)*49)}const a=an(q);g.strokeStyle='#ff3a20';g.lineWidth=6;g.lineCap='round';g.beginPath();g.moveTo(c-Math.cos(a)*12,c-Math.sin(a)*12);g.lineTo(c+Math.cos(a)*62,c+Math.sin(a)*62);g.stroke();g.lineCap='butt';g.fillStyle='#222';g.beginPath();g.arc(c,c,11,0,7);g.fill();o.t.needsUpdate=true;o.l.color.set(on==3?'#ff2010':on==2?'#ff9d1c':on==1?'#35ff80':'#2a1410').multiplyScalar(on?4:1)}
function mkCar(k){""")
r("tach();","tach();{const p=race.me;if(meCar.tg&&++meCar.tg.f%2)tgDraw(meCar.tg,Math.max(0,p.r+(p.r>1?Math.sin(clock*90)*.012:0)),p.s.red,p.g&&p.g<p.s.n?(p.r>ZR?((clock*14|0)%2?3:0):p.r>=ZO?2:p.r>=ZG?1:0):0)}") if s.count("tach();")==1 else None
# ================= 4. ANÚNCIOS =================
r("const TRK_=0;","") if "const TRK_=0;" in s else None
r("let TRK=0;const CH=[]",r"""// Espaços de propaganda. O arquivo anuncios.json troca tudo sem mexer no jogo.
let ADS=[{nome:'GROWSE MKT',frase:'Marketing em alta rotação',fundo:'#c92c14',texto:'#ffffff'},{nome:'GROWSE PNEUS',frase:'Grip que não solta',fundo:'#f3b400',texto:'#16171b'},{nome:'ESTÉTICA GROWSE',frase:'Brilho de vitrine',fundo:'#0d3b5e',texto:'#ffffff'},{nome:'SUA MARCA AQUI',frase:'Anuncie com a Growse Mkt',fundo:'#f0ece4',texto:'#16171b'}];
async function loadAds(){try{const c=new AbortController(),t=setTimeout(()=>c.abort(),2500),q=await fetch('anuncios.json',{signal:c.signal,cache:'no-cache'});clearTimeout(t);if(!q.ok)return;const j=await q.json(),hx=(v,d)=>/^#[0-9a-f]{6}$/i.test(v)?v:d,l=(Array.isArray(j)?j:j.anuncios||[]).slice(0,8).map(a=>({nome:String(a.nome||'').toUpperCase().slice(0,26),frase:String(a.frase||'').slice(0,44),fundo:hx(a.fundo,'#c92c14'),texto:hx(a.texto,'#ffffff'),imagem:String(a.imagem||'')})).filter(a=>a.nome);if(!l.length)return;await Promise.all(l.map(a=>a.imagem?new Promise(o=>{const i=new Image();i.crossOrigin='anonymous';i.onload=()=>{a.img=i;o()};i.onerror=o;setTimeout(o,4000);i.src=a.imagem}):0));ADS=l}catch(e){}}
const ad=i=>ADS[((i%ADS.length)+ADS.length)%ADS.length];
function adDraw(g,x,y,w,h,a,sl=1){g.save();g.beginPath();g.rect(x,y,w,h);g.clip();g.fillStyle=a.fundo;g.fillRect(x,y,w,h);if(a.img){const k=Math.min(w*.94/a.img.width,h*.9/a.img.height),W=a.img.width*k,H=a.img.height*k;g.drawImage(a.img,x+(w-W)/2,y+(h-H)/2,W,H)}else{const two=sl&&a.frase&&h/w>.17;g.fillStyle=a.texto;g.globalAlpha=.1;for(let i=0;i<4;i++){g.beginPath();const X=x+w*(.62+i*.11);g.moveTo(X,y+h);g.lineTo(X+h*.5,y);g.lineTo(X+h*.5+w*.035,y);g.lineTo(X+w*.035,y+h);g.fill()}g.globalAlpha=1;g.textAlign='center';g.textBaseline='middle';let f=h*(two?.56:.82);g.font='900 '+f+'px '+FNT;const m=g.measureText(a.nome).width;if(m>w*.92){f*=w*.92/m;g.font='900 '+f+'px '+FNT}g.fillText(a.nome,x+w/2,y+h*(two?.4:.54));if(two){let q=h*.2;g.font='700 '+q+"px 'Saira Condensed',sans-serif";const n=g.measureText(a.frase).width;if(n>w*.9){q*=w*.9/n;g.font='700 '+q+"px 'Saira Condensed',sans-serif"}g.fillText(a.frase,x+w/2,y+h*.79)}}g.restore()}
const adTex=(a,w,h,sl=1)=>tex(cv(w,h,g=>adDraw(g,0,0,w,h,a,sl)));let WN=4;
function wallT(){WN=Math.max(4,ADS.length);const t=tex(cv(512*WN,96,(g,w,h)=>{for(let i=0;i<WN;i++)adDraw(g,i*512,0,512,h,ad(i),0);for(let i=0;i<240*WN;i++){g.fillStyle=`rgba(30,24,20,${rnd(0,.16)})`;g.fillRect(rnd(0,w),h-rnd(0,46)*Math.random(),rnd(2,26),rnd(1,8))}for(let i=0;i<4*WN;i++){g.fillStyle='rgba(0,0,0,.4)';g.fillRect(i*128,0,2,h)}}));t.wrapS=T.RepeatWrapping;t.anisotropy=8;return t}
let TRK=0;const CH=[]""")
cut(" const mur=tex(cv(1024,96"," for(const s of[1,-1]){const g=new T.PlaneGeometry(L,.85)"," const mur=wallT();\n")
r("u.getX(i)*Math.round(L/10)","u.getX(i)*Math.round(L/(6*WN))")
cut("  mu=tex(cv(2048,96","  for(const s of[1,-1]){const g=new T.PlaneGeometry(L,.95)","  mu=mur;\n")
r("u.getX(i)*Math.round(L/24)","u.getX(i)*Math.round(L/(6*WN))");r("t.repeat.set(ln/24,1);t.offset.x=.25;","t.repeat.set(ln/(6*WN),1);t.offset.x=1/WN;")
cut(" const ads=[['GROWSE MKT','Sua marca na pole'"," let n=0;for(let x=38;"," const adM=ADS.map(a=>new T.MeshBasicMaterial({map:adTex(a,1024,512),color:new T.Color(1.2,1.2,1.2)}));\n")
r("adM[n%4]","adM[n%adM.length]")
r("['BORRACHARIA','#15151a','#ffb52e']","['GROWSE PNEUS','#15151a','#ffb52e']");r("['AUTO SOM','#1a1024','#ff5fb0']","['ESTÉTICA GROWSE','#10263a','#7fd0ff']")
r("['PNEUS E RODAS','#ffae2a',152","['GROWSE PNEUS','#ffae2a',152");r("['AUTO PEÇAS','#ff3a20',392","['ESTÉTICA GROWSE','#2cc0ff',392")
r("g.fillText(p?'TEMPO':'GROWSE MKT',512,80)","if(!p){adDraw(g,0,0,1024,330,ad(race?race.ai||0:0));g.fillStyle='#fff';g.font='900 130px '+FNT;g.textAlign='center';g.fillText(LEN+' METROS',512,426,960);t.needsUpdate=true;return}g.fillText('TEMPO',512,80)")
r(" buildWorld();buildGarage();"," await loadAds();buildWorld();buildGarage();")
r('<div class="emo" id="emoR" hidden></div>','<div class="emo" id="emoR" hidden></div><div id="adB" aria-label="Propaganda"></div>')
r("race={o,me:mkSim(ms),","const ai=Math.floor(h*997)%ADS.length;race={o,ai,me:mkSim(ms),")
#@@A
# ================= 5. MOÇA COM A FAIXA =================
r("sw.push(1-w,w*(1-f),w*f,0)}","sw.push(1-w,w*(1-f),w*f,0);if(q.y<.98&&w<.02){const n=sw.length-4,t=ss(.97,.8,q.y),k=ss(.55,.43,q.y);si[n]=0;si[n+1]=5+s;si[n+2]=7+s;sw[n]=1-t;sw[n+1]=t*(1-k);sw[n+2]=t*k}}")
r("B=[0,1,2,3,4].map(()=>new T.Bone());G.arm=[];","B=[0,1,2,3,4,5,6,7,8].map(()=>new T.Bone());G.arm=[];G.leg=[];for(const s of[0,1]){const k=s?-1:1,a=B[5+s],e=B[7+s];a.position.set(0,.88,.09*k);e.position.set(0,.49-.88,0);a.add(e);B[0].add(a);G.leg.push({a,e})}")
r("function poseGirls(t,go){girls.forEach((g,i)=>{","""// a primeira entra andando com a faixa do patrocinador, para no meio da pista e dá a largada com as bandeiras
function mkBanner(g){const G=new T.Group();g.add(G);g.ban=G;G.position.set(.08,2.02,0);const m=g.bm=new T.MeshStandardMaterial({roughness:.75,envMapIntensity:.7,emissive:'#fff',emissiveIntensity:.16}),geo=new T.PlaneGeometry(2.3,.72,24,1),p=geo.attributes.position;g.bg=geo;for(const s of[1,-1]){const q=mesh(geo,m,s*.006,0,0,G);q.rotation.y=s*PI/2;q.castShadow=false}for(const s of[1,-1]){const q=mesh(new T.CylinderGeometry(.013,.013,.98,8),std('#e9e6df',.4,.3),0,-.1,s*1.15,G)}}
function setBanner(i){const g=girls[0];if(!g||!g.bm)return;const a=ad(i);g.bt=g.bt||{};const t=g.bt[i]||(g.bt[i]=adTex(a,1024,320));g.bm.map=t;g.bm.emissiveMap=t;g.bm.needsUpdate=true}
function poseGirls(t,go){girls.forEach((g,i)=>{if(i==0&&race&&!calm){const T0=1.1,T1=6.4,k=cl((t-T0)/(T1-T0),0,1),x=lp(14.6,7.2,k),wk=k>0&&k<1?1:0,ph_=(14.6-x)*4.3,off=cl((t-(race.green-3))/.45,0,1),up=go==null?1:Math.max(0,1-go*4.2),e=up*up*(3-2*up);
  g.wk=lp(g.wk||0,wk,.12);const b=Math.sin(ph_);g.position.set(x,Math.abs(Math.cos(ph_))*.018*g.wk,0);g.rotation.set(0,PI,Math.sin(ph_)*.012*g.wk);g.leg.forEach((L,j)=>{const s=j?-1:1,q=Math.sin(ph_)*s;L.a.rotation.z=q*.4*g.wk;L.e.rotation.z=-Math.max(0,Math.cos(ph_)*s)*.75*g.wk});
  g.ban.visible=off<1;g.ban.scale.y=1-off;for(const A of g.arm){A.a.rotation.x=-A.s*(lp(-.42,off<1?1.78:1.92,e)+Math.sin(t*1.9)*.03*e);A.e.rotation.x=-A.s*lp(.12,.1,e);A.f.rotation.y=A.s*.25+Math.sin(t*8+A.s)*.3;A.f.visible=off>=1}g.H.rotation.y=Math.sin(t*1.3)*.12;return}
""")
r("girls[i].scale.setScalar(1.04);W.add(girls[i])});","girls[i].scale.setScalar(1.04);W.add(girls[i])});mkBanner(girls[0]);")
r("mode='race';gas=false;show('hud');","setBanner(ai);$('wA').textContent='Aquecimento: '+(ADS.find(a=>/PNEU/.test(a.nome))||ad(ai)).nome;girls.forEach((g,i)=>{g.position.x=[7.2,8,8][i];if(g.ban)g.ban.visible=false});mode='race';gas=false;show('hud');")
# câmera: plano da faixa, depois o carro esquentando pneu
r("else if(r.ph=='stage'&&!calm&&r.t<r.green-2.6&&r.t>=3.1){const q=cl((r.t-3.1)/(r.green-5.7),0,1);","""else if(r.ph=='stage'&&!calm&&r.t<6.1){const q=(r.t-3.1)/3,e=q*q*(3-2*q);cp.set(lp(-6.6,-1.2,e),lp(2.1,1.55,e),lp(.5,0,e));ct.set(9,port?.35:1.2,0);fov=port?62:44}
 else if(r.ph=='stage'&&!calm&&r.t<r.green-2.6){const q=cl((r.t-6.1)/(r.green-8.7),0,1);""")
# ================= 6. RODOVIA SEM LEI =================
r("LENS=[402,804]","LENS=[402,804,1050]")
r("new T.SphereGeometry(1300,32,20)","new T.SphereGeometry(1300,32,20)")
r("S.dist=q.m?1:0;S.bo","S.dist=cl(q.m|0,0,2);S.bo");r("if(q.tk!=null)S.tk=q.tk?1:0;","if(q.tk!=null)S.tk=cl(q.tk|0,0,2);")
r("duoStart(N(q.go),q.m?1:0,","duoStart(N(q.go),cl(q.m|0,0,2),")
r("const bk=LEN>500?'b2':'best'","const bk=LEN>900?'b3':LEN>500?'b2':'best'")
r("['Avenida à noite','Autódromo'].map((t,i)=>","['Avenida à noite','Autódromo','Rodovia sem lei'].map((t,i)=>")
r("$(e).innerHTML=['402 m','804 m'].map(","$(e).innerHTML=['402 m','804 m','1.050 m'].map(")
r("function distUI(){","function distUI(){$('tkT').hidden=tkOn()!=2;")
r('<div class="row" id="tkL"></div>','<div class="row" id="tkL"></div><p id="tkT" hidden>Racha é só aqui no jogo. Na rua, respeite o limite.</p>')
r("const env","const env") if False else None
r("if(TRK){const k=W.key;","if(TRK==1){const k=W.key;")
r("meCar.beam.visible=opCar.beam.visible=!TRK;","meCar.beam.visible=opCar.beam.visible=TRK!=1;W.pol.position.x=LEN+95;")
r("W.rain.visible=Q>0&&!calm&&!TRK;","W.rain.visible=Q>0&&!calm&&!TRK;if(TRK==2)traffic(dt,p);")
r("CU.on.value=TRK?0:1;draw(W)","CU.on.value=[1,0,2][TRK];draw(W)")
r("(TRK?.5:1.15)","[1.15,.5,1.2][TRK]")
r("if(cOn>.5){vec3 dp=vCl*46.","if(cOn>.5&&cOn<1.5){vec3 dp=vCl*46.")
r("cl_+=vec3(1.,.76,.48)*5.5*exp","cl_+=(cOn>1.5?vec3(.78,.88,1.):vec3(1.,.76,.48))*5.5*exp")
r("if(ts>0.&&ts<90.){","if(ts>0.&&ts<90.&&cOn<1.5){")
r("p.v=Math.max(0,p.v-11*dt);gas=false}","p.br=p.br||Math.max(11,p.v*p.v/2/Math.max(90,XM-LEN+20));p.v=Math.max(0,p.v-p.br*dt);gas=false}")
r("else if(q.x>LEN+40)q.v=Math.max(0,q.v-11*dt)}","else if(q.x>LEN+40){q.br=q.br||Math.max(11,q.v*q.v/2/Math.max(90,XM-LEN+20));q.v=Math.max(0,q.v-q.br*dt)}}")
r("CH.forEach(c=>{if(c.k==null)c.k=1});W.sf.trk=1;\n",r"""CH.forEach(c=>{if(c.k==null)c.k=1});W.sf.trk=1;
 /* ---------- rodovia à noite, 1.050 m ---------- */
 const TU=[430,556],inT=x=>x>TU[0]-6&&x<TU[1]+6;
 {const C1=cv(1024,512,(g,w,h)=>{g.fillStyle='#3b3b40';g.fillRect(0,0,w,h);const im=g.getImageData(0,0,w,h),d=im.data;for(let y=0;y<h;y++)for(let x=0;x<w;x++){const o=(y*w+x)*4,n=(fbm(x/w*14,y/h*7,14,3)-.47)*26+(Math.random()-.5)*26;d[o]+=n;d[o+1]+=n;d[o+2]+=n}g.putImageData(im,0,0);const py=z=>(z+7)/14*h;for(const z0 of[LZ,-LZ])for(const e of[-.8,.8])for(let i=0;i<12;i++){g.fillStyle=`rgba(12,12,13,${rnd(.03,.1)})`;g.fillRect(0,py(z0+e+rnd(-.3,.3))-6,w,rnd(5,14))}
   g.fillStyle='#e8e6e0';for(let i=0;i<3;i++)g.fillRect(40+i*w/3,py(0)-3.5,w*.16,7);g.fillRect(0,py(5.2)-3,w,6);g.fillStyle='#e0a21c';g.fillRect(0,py(-5.2)-3,w,6);g.fillStyle='rgba(20,20,22,.45)';for(let i=0;i<40;i++)g.fillRect(i*w/40,py(5.75),w/90,18);for(let i=0;i<5;i++){g.strokeStyle='rgba(14,14,15,.7)';g.lineWidth=rnd(2,4);g.beginPath();let x=rnd(0,w),y=rnd(0,h);g.moveTo(x,y);for(let k=0;k<9;k++)g.lineTo(x+=rnd(10,40),y+=rnd(-16,16));g.stroke()}});
  const a=tex(C1);a.wrapS=T.RepeatWrapping;a.repeat.set(L/28,1);a.anisotropy=16;const m=mesh(new T.PlaneGeometry(L,14),mirrorMat(new T.MeshStandardMaterial({map:a,roughness:.5,envMapIntensity:.4}),1),L/2-120,0,0,W);m.rotation.x=-PI/2;m.layers.set(1);m.receiveShadow=true;
  const op=mesh(new T.PlaneGeometry(L,13),std('#2f2f34',.75),L/2-120,-.005,-14.2,W);op.rotation.x=-PI/2;op.layers.set(1);const dl=[];for(let x=-60;x<XM;x+=12)for(const z of[-12,-16])dl.push([x,.01,z,[4,1,.14]]);inst(box(1,.01,1),std('#cfcdc6',.8),dl,1);
  const gd=mesh(new T.PlaneGeometry(3200,1400),std('#141a12',1,0,{envMapIntensity:.5}),500,-.06,0,W);gd.rotation.x=-PI/2;gd.layers.set(1);
  // tachinhas refletivas: dão a sensação de velocidade
  const cp_=[];for(let x=-40;x<XM;x+=7)cp_.push(x,.05,0,x,.05,5.45,x,.05,-5.45);const pg2=new T.BufferGeometry();pg2.setAttribute('position',new T.Float32BufferAttribute(cp_,3));const p2=new T.Points(pg2,new T.PointsMaterial({map:flareT,size:.42,color:'#ffe2a0',transparent:true,blending:T.AdditiveBlending,depthWrite:false}));p2.frustumCulled=false;p2.layers.set(1);W.add(p2)}
 // muro central com anúncios e defensa metálica
 {const g=new T.PlaneGeometry(L,.9),u=g.attributes.uv;for(let i=0;i<u.count;i++)u.setX(i,u.getX(i)*Math.round(L/(6*WN)));mesh(g,std('#fff',.65,0,{map:mur}),L/2-120,.5,-6.6,W);mesh(box(L,.12,.34),std('#8d8a85',.9),L/2-120,.98,-6.75,W);mesh(box(L,.14,.6),std('#8d8a85',.9),L/2-120,.05,-6.7,W);
  const rl=[],pt=[];for(let x=-116;x<XM+40;x+=4){if(!inT(x))rl.push([x,.62,6.9]);rl.push([x,.62,-20.9]);pt.push([x,.4,7.02],[x,.4,-21.02])}const mt=std('#b4b9be',.32,.85);inst(box(4,.13,.05),mt,rl.flatMap(a=>[[a[0],.72,a[2]],[a[0],.53,a[2]]]));inst(box(.1,.8,.12),mt,pt,1,220)}
 // postes de LED branco
 {const F=a=>a.filter(q=>!inT(q[0]));inst(new T.CylinderGeometry(.065,.12,8.4,10),pm_,F(po));inst(box(.08,.07,2.2),pm_,F(ar));inst(box(.62,.07,.28),new T.MeshBasicMaterial({color:new T.Color('#dfeaff').multiplyScalar(5)}),F(la));const g9=[];for(let i=0;i<gl.length;i+=3)if(!inT(gl[i]))g9.push(gl[i],gl[i+1],gl[i+2]);const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(g9,3));const q=new T.Points(g,new T.PointsMaterial({map:flareT,size:3.2,color:'#bcd2ff',transparent:true,opacity:.7,blending:T.AdditiveBlending,depthWrite:false}));q.frustumCulled=false;W.add(q)}
 // túnel
 {const x=(TU[0]+TU[1])/2,l=TU[1]-TU[0],tl=tex(cv(512,256,(g,w,h)=>{g.fillStyle='#c9ccca';g.fillRect(0,0,w,h);g.strokeStyle='rgba(60,64,66,.5)';for(let i=0;i<=16;i++){g.beginPath();g.moveTo(i*32,0);g.lineTo(i*32,h);g.stroke()}for(let i=0;i<=8;i++){g.beginPath();g.moveTo(0,i*32);g.lineTo(w,i*32);g.stroke()}const q=g.createLinearGradient(0,0,0,h);q.addColorStop(0,'rgba(30,26,22,.75)');q.addColorStop(.5,'rgba(40,34,30,.1)');q.addColorStop(1,'rgba(24,20,18,.6)');g.fillStyle=q;g.fillRect(0,0,w,h);g.fillStyle='#c92c14';g.fillRect(0,150,w,14)}));tl.wrapS=T.RepeatWrapping;tl.repeat.set(l/12,1);
  for(const s of[1,-1]){const m=mesh(new T.PlaneGeometry(l,6.2),new T.MeshStandardMaterial({map:tl,roughness:.4,emissive:'#fff',emissiveMap:tl,emissiveIntensity:.13}),x,3.1,s*7.35,W);if(s>0)m.rotation.y=PI;mesh(box(l,6.4,.5),std('#4a4744',.95),x,3.2,s*7.65,W)}
  const ce=mesh(box(l,.5,15.6),std('#35322f',.95,0,{emissive:'#201a14',emissiveIntensity:.5}),x,6.4,0,W);const li=[];for(let X=TU[0]+3;X<TU[1];X+=5.2)for(const z of[-3.4,3.4])li.push([X,6.08,z]);inst(box(2.9,.09,.34),new T.MeshBasicMaterial({color:new T.Color('#ffd9a0').multiplyScalar(4.4)}),li);const rf=new T.PlaneGeometry(3.4,3.2);rf.rotateX(-PI/2);inst(rf,new T.MeshBasicMaterial({map:glowT,color:'#7a5024',transparent:true,opacity:.5,blending:T.AdditiveBlending,depthWrite:false}),li.map(a=>[a[0],.02,a[2]]),1);
  for(const X of[TU[0]-.6,TU[1]+.6]){mesh(box(1.4,2.3,19),std('#6d6862',.9),X,7.4,0,W);for(const s of[1,-1])mesh(box(1.4,6.4,2.2),std('#6d6862',.9),X,3.2,s*8.4,W)}const q=mesh(new T.PlaneGeometry(12,1.7),new T.MeshBasicMaterial({map:adTex(ad(1),1400,200,0),color:new T.Color(1.3,1.3,1.3)}),TU[0]-1.35,7.45,0,W);q.rotation.y=-PI/2;const hl=mesh(box(l-8,5,60),std('#10150e',1),x,8.6,40,W);mesh(box(l-8,3.4,17),std('#10150e',1),x,8.2,0,W)}
 // viadutos com faixa de anúncio
 [[214,0],[332,2],[700,1],[868,3],[1096,0]].forEach(([x,k])=>{const cc=std('#6a6762',.95);mesh(box(8.4,1.1,86),cc,x,7.7,0,W);for(const e of[-4.1,4.1])mesh(box(.25,.95,86),cc,x+e,8.7,0,W);for(const z of[-23,-7.6,8.6,24])mesh(box(1.3,7.3,1.1),cc,x,3.6,z,W);const m=mesh(new T.PlaneGeometry(9.2,2.1),new T.MeshBasicMaterial({map:adTex(ad(k),1024,234,0),color:new T.Color(1.05,1.05,1.05)}),x-4.32,8.2,1.4,W);m.rotation.y=-PI/2});
 // placas verdes e outdoors
 [[120,'CENTRO','3 km'],[284,'RETORNO','600 m'],[610,'BAIRRO','SAÍDA 7'],[980,'FIM DA PISTA','200 m']].forEach(([x,a,b])=>{const m=new T.MeshBasicMaterial({map:tex(cv(768,320,(g,w,h)=>{g.fillStyle='#0f5a37';g.fillRect(0,0,w,h);g.strokeStyle='#eef3ee';g.lineWidth=9;g.strokeRect(12,12,w-24,h-24);g.fillStyle='#fff';g.textAlign='center';g.textBaseline='middle';g.font='900 128px '+FNT;g.fillText(a,w/2,108,w-70);g.font="800 92px 'Saira Condensed',sans-serif";g.fillText(b,w/2,228,w-70)}))}),q=mesh(new T.PlaneGeometry(6,2.5),m,x-.2,7.1,3,W);q.rotation.y=-PI/2;const st=std('#8a8f94',.5,.7);mesh(box(.25,.25,15.5),st,x,6.2,.8,W);mesh(box(.25,.25,15.5),st,x,7.9,.8,W);for(const z of[-6.75,8.3])mesh(box(.3,8.2,.3),st,x,4.1,z,W)});
 {let n=0;for(let x=46;x<XM-20;x+=74){if(x>TU[0]-40&&x<TU[1]+30)continue;const G=new T.Group();G.position.set(x,0,13.5);W.add(G);G.rotation.y=-PI+.62+PI*0;G.rotation.y=PI+.7;mesh(new T.PlaneGeometry(10,5),adM[(n+1)%adM.length],0,9.4,.2,G);mesh(box(10.4,5.4,.3),std('#1d1a1d',.6,.5),0,9.4,0,G);for(const q of[-3,0,3])mesh(box(.4,.1,.25),new T.MeshBasicMaterial({color:new T.Color('#fff0d0').multiplyScalar(4)}),q,6.5,1.1,G);for(const q of[-3,3])mesh(new T.CylinderGeometry(.2,.26,7,10),pm_,q,3.4,-.1,G);n++}}
 // a turma do racha no acostamento
 {const S1=sharedM(),hs=[];[[8,-9,'#8e0f14'],[2,-1.5,'#e8e4da'],[12,6.5,'#f3b400'],[20,14,'#1450b4'],[6,22,'#101114'],[4,30,'#0c7a5b'],[13,38,'#7a3fb0'],[7,47,'#c4571a']].forEach(([ci,x,col],n)=>{const c=CARS[ci],z=10.2+(n%2)*.5,ry_=PI/2+(n%3-1)*.16;inst(parkGeo(c),[new T.MeshPhysicalMaterial({color:col,roughness:.3,metalness:.35,clearcoat:1,vertexColors:true,envMapIntensity:1.3,...DS}),std(c.two?'#111113':col,.4,.3,{vertexColors:true,...DS}),std('#07090c',.06,.3,DS),std('#0d0d0f',.6,0,DS)],[[x,0,z,[1,1,1],ry_]],1);const q=c.R/BR,ti=[];for(const u of[c.wf,c.wr])for(const e of[1,-1]){const lx=uv2x(c,u),lz=e*c.W/1.12*.985;ti.push([x+lx*Math.cos(ry_)+lz*Math.sin(ry_),c.R,z-lx*Math.sin(ry_)+lz*Math.cos(ry_),[q,q,q],ry_+(e<0?PI:0)])}inst(AS.lo_w_side,S1.side,ti,1);inst(AS.lo_w_rim1,std('#8d9196',.3,.9,DS),ti,1);for(const e of[-.6,.6]){const lx=c.L/2-.1;hs.push(x+lx*Math.cos(ry_)+e*Math.sin(ry_),.72,z-lx*Math.sin(ry_)+e*Math.cos(ry_))}});
  const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(hs,3));const q=new T.Points(g,new T.PointsMaterial({map:flareT,size:1.7,color:'#fff3dc',transparent:true,blending:T.AdditiveBlending,depthWrite:false}));q.frustumCulled=false;W.add(q);
  const ss=[];for(let i=0;i<54;i++)ss.push([rnd(-14,62),0,rnd(7.5,9)]);cg.forEach((g,gi)=>{const pp=ss.filter((_,i)=>(i*7+3)%5<2==!!gi),cols=[sh,['#1d2430','#2b3a55','#26221f','#4a4238'],sk,['#15100e','#2c1a10','#0e0c0c','#5a3a1e']];parts3(g).forEach((o,pi)=>{W.crowd.push(inst(o,std('#fff',pi==2?.6:.85),pp.map((a,i)=>[a[0],a[1],a[2],[1,1,1],PI/2+rnd(-.5,.5)*(pi==0?0:0),cols[pi][(i*(pi*3+5)+i%7)%cols[pi].length]]),1))})})}
 // cidade acesa no horizonte
 {const f2=fm.map(()=>new Buf());for(let i=0;i<70;i++){const s=i%3?-1:1,x=i*21-160+rnd(-8,8);f2[i%5].box(x,0,s*rnd(95,240),rnd(18,34),rnd(26,s<0?120:60),22,1/24,1/38.4,Math.random())}for(let i=0;i<22;i++)f2[i%5].box(XM+230+rnd(0,220),0,(i-11)*28,26,rnd(40,150),24,1/24,1/38.4,Math.random());f2.forEach((b,i)=>b.mesh(fm[i]))}
 gan('RODOVIA SEM LEI','#ffd23c','#141519').position.x=14;
 // trânsito na pista contrária, com caminhões de anúncio
 {W.tr=[];const mk=(i,col)=>{const c=CARS[i],G=new T.Group(),m=new T.Mesh(parkGeo(c),[std(col,.35,.35,{vertexColors:true,...DS}),std(c.two?'#111113':col,.4,.3,{vertexColors:true,...DS}),std('#07090c',.06,.3,DS),std('#0d0d0f',.6,0,DS)]);G.add(m);G.l=c.L/2;G.h=.68;return G},tk=a=>{const G=new T.Group(),t=adTex(a,1024,256),m=new T.MeshStandardMaterial({map:t,roughness:.6,emissive:'#fff',emissiveMap:t,emissiveIntensity:.3});mesh(box(11,2.7,2.5),std('#dcd8d0',.7),-1.2,2.35,0,G);for(const s of[1,-1]){const q=mesh(new T.PlaneGeometry(10.6,2.5),m,-1.2,2.35,s*1.262,G);if(s<0)q.rotation.y=PI}mesh(box(2.2,2.5,2.4),std(a.fundo,.4,.3),5.7,1.75,0,G);mesh(box(.1,.95,2.1),std('#07090c',.08,.3),6.83,2.3,0,G);mesh(box(13,.4,2.2),std('#141416',.8),.2,.75,0,G);const w=[];for(const x of[-5.4,-4.2,-3,3.4,5.6])for(const s of[1,-1]){const q=mesh(new T.CylinderGeometry(.5,.5,.34,18),std('#141416',.85),x,.5,s*1.1,G);q.rotation.x=PI/2}G.l=6.9;G.h=1;return G};
  [mk(20,'#e9e6df'),mk(0,'#23262b'),tk(ad(1)),mk(22,'#0c5c8a'),mk(9,'#101114'),mk(3,'#a81d10'),tk(ad(2)),mk(21,'#8c9196'),mk(4,'#1450b4')].forEach((G,i)=>{G.rotation.y=PI;for(const s of[.62,-.62]){const f=new T.Sprite(new T.SpriteMaterial({map:flareT,color:'#fff2dc',transparent:true,blending:T.AdditiveBlending,depthWrite:false}));f.scale.setScalar(1.9);f.position.set(G.l+.1,G.h,s);G.add(f)}G.inst=1;G.tv=[27,33,22][i%3]+rnd(0,4);G.position.set(60+i*58,0,[-10,-14,-18][i%3]);W.add(G);W.tr.push(G)})}
 // no fim, a polícia
 {const G=W.pol=new T.Group();G.inst=1;W.add(G);G.lt=[];for(const[x,z,a]of[[0,-3.6,.5],[3,3.4,-.45]]){const c=CARS[21],q=new T.Group();q.position.set(x,0,z);q.rotation.y=PI+a;G.add(q);q.add(new T.Mesh(parkGeo(c),[std('#e8e8e4',.4,.2,{vertexColors:true,...DS}),std('#15171c',.4,.2,{vertexColors:true,...DS}),std('#07090c',.06,.3,DS),std('#0d0d0f',.6,0,DS)]));mesh(box(.22,.12,1.1),std('#1a1b20',.4),-.1,1.52,0,q);for(const s of[1,-1]){const m=new T.SpriteMaterial({map:flareT,color:s>0?'#ff1c10':'#2050ff',transparent:true,blending:T.AdditiveBlending,depthWrite:false}),f=new T.Sprite(m);f.scale.setScalar(5);f.position.set(-.1,1.62,s*.4);q.add(f);G.lt.push(f)}}}
 // céu limpo com lua
 {const w=1024,h=512,st=[[0,4,7,20],[.22,9,15,36],[.36,18,28,56],[.45,42,46,66],[.5,110,74,48],[.52,30,30,40],[1,12,13,18]];W.sky3=tex(cv(w,h,g=>{const im=g.createImageData(w,h),d=im.data;for(let y=0;y<h;y++){const v=y/h;let i=0;while(st[i+1][0]<v)i++;const k=(v-st[i][0])/(st[i+1][0]-st[i][0]);for(let x=0;x<w;x++){const o=(y*w+x)*4,el=Math.max(.02,.5-v),n=fbm(x/w*9,5+.5/(el+.09)+v*2,9),c=cl((n-.53)*4,0,1)*cl((.5-v)*10,0,1)*.45;for(let j=0;j<3;j++)d[o+j]=lp(lp(st[i][j+1],st[i+1][j+1],k),[46,52,74][j],c);d[o+3]=255}}g.putImageData(im,0,0);for(let i=0;i<420;i++){const a=Math.random();g.fillStyle=`rgba(255,255,255,${rnd(.15,.9)*a})`;g.fillRect(rnd(0,w),rnd(0,h*.42),a>.93?2:1,a>.93?2:1)}}));W.moon=mesh(new T.SphereGeometry(30,24,16),new T.MeshBasicMaterial({color:new T.Color('#fff4da').multiplyScalar(2.2),fog:false}),1010,430,-560,W.sky)}
 for(const o of W.children)if(o.trk==null)o.trk=2;CH.forEach(c=>{if(c.k==null)c.k=2});
""")
i=s.index("function setTrack(t){");j=s.index("const skT=",i)
s=s[:i]+r"""const TKC=[{fog:'#3d434f',n:45,f:560,hs:'#7f8fd0',hg:'#3c2a28',hi:.5,di:.3,pl:1.25,plc:'#ffb873',key:'#ffd2a0',sa:1,sky:1},{fog:'#cdbfae',n:90,f:1500,hs:'#c3d2ee',hg:'#8a7f66',hi:.24,di:.15,pl:0,plc:'#fff',key:'#ffcf9c',sa:1.16,sky:1.5},{fog:'#171d2b',n:60,f:720,hs:'#7c93d6',hg:'#22262e',hi:.42,di:.22,pl:1.35,plc:'#d5e2ff',key:'#e2ebff',sa:1.08,sky:1.15}];
function setTrack(t){TRK=t;const c=TKC[t];for(const o of W.children)if(o.trk>=0)o.visible=o.trk==t;W.sky.material.map=[W.sky1,W.sky2,W.sky3][t];W.sky.material.color.setScalar(c.sky);mFi.uniforms.sa.value=c.sa;W.sun.visible=t==1;W.moon.visible=t==2;W.fog.color.set(c.fog);W.fog.near=c.n;W.fog.far=c.f;for(const l of W.children)if(l.isHemisphereLight){l.color.set(c.hs);l.groundColor.set(c.hg);l.intensity=c.hi}else if(l.isDirectionalLight&&l!==W.key)l.intensity=c.di;W.pl.forEach(p=>{p.intensity=c.pl;p.color.set(c.plc)});W.key.color.set(c.key);
 if(W.envs&&!W.envs[t]){const pv=[meCar,opCar].filter(Boolean),rv_=W.rain.visible;pv.forEach(o=>o.visible=false);CH.forEach(q=>q.o.visible=q.k<0||q.k==t);W.rain.visible=false;W.updateMatrixWorld(true);W.position.set(-140,-1.2,0);W.updateMatrixWorld(true);W.envs[t]=pm.fromScene(W,0,.3,1500).texture;W.position.set(0,0,0);W.updateMatrixWorld(true);W.rain.visible=rv_;pv.forEach(o=>o.visible=true)}if(W.envs)W.environment=W.envs[t]}
function traffic(dt,p){const cx=cam.position.x;for(const g of W.tr){const a=g.position.x;g.position.x-=g.tv*dt;if(a>cx&&g.position.x<=cx&&p.g&&g.position.z>-12)burst(g.l>4?420:700,.4,g.l>4?.3:.16,'bandpass');if(g.position.x<cx-50)g.position.x=cx+rnd(260,560)}const on=p.x>LEN-260;for(let i=0;i<W.pol.lt.length;i++)W.pol.lt[i].visible=on&&(clock*6+i*.5+(i>>1)*.3)%1<.5}
"""+s[j:]
r("const dyn=new Set([W.sky,W.sf,finG,","const dyn=new Set([W.sky,W.sf,W.pol,...W.tr,finG,")
i=s.index(" W.envs=[];for(const t of[0,1]){setTrack(t);");j=s.index("\n",i)
s=s[:i]+" W.envs=[];setTrack(S.tk==null?1:S.tk);"+s[j:]
# ================= 7. VISUAL MAIS LIMPO =================
r("[.4,186,126,164],[.455,240,140,128],[.5,255,136,92]","[.4,150,140,176],[.455,226,164,134],[.5,255,172,108]")
r("U.rf.value=RT.ref.texture;U.on.value=1}","U.rf.value=RT.ref.texture;U.on.value=sc===W?[1,.32,.55][TRK]:1}")
r("vec2 gq=vUv*vec2(28.,14.);float gr=fract(sin(dot(floor(gq*62.),vec2(12.99,78.23)))*43758.5)*.6+fract(sin(dot(floor(gq*23.),vec2(39.3,11.1)))*24634.6)*.4;outgoingLight*=mix(1.,.8+.4*gr,clamp(1.5-length(vViewPosition)*.11,0.,1.));","vec2 gq=vUv*vec2(8.6,7.3)+.37;float gr=(dot(texture2D(map,gq).rgb,vec3(1.))+.012)/(dot(texture2D(map,gq,5.).rgb,vec3(1.))+.012);outgoingLight*=mix(1.,clamp(gr,.62,1.5),clamp(1.45-length(vViewPosition)*.09,0.,1.));")
r("#hud{padding:","#hud{background:linear-gradient(#0b0c0f99,#0b0c0f00 17%);padding:")
#@@B
CSS="""<style>
#warm{align-self:center;width:min(330px,86vw);margin-top:8px;background:#101115e0;border-radius:10px;padding:9px 14px 9px;display:grid;gap:7px}#warm[hidden]{display:none}#warm p{margin:0;text-align:center;font-size:18px;font-weight:800;color:#fff}.wb{display:grid;grid-template-columns:54px 1fr;align-items:center;gap:8px;font-size:16px;font-weight:700}.wb i{position:relative;height:12px;background:#ffffff22;border-radius:6px;overflow:hidden;display:block}.wb u{position:absolute;inset:0 auto 0 0;border-radius:6px 0 0 6px}.wb s{position:absolute;top:0;bottom:0;border:2px solid #fff;border-radius:3px}#wA{color:#ffcf5c;text-align:center;font-size:14px;font-weight:700}
#bDn{position:absolute;left:calc(12px + var(--sl));bottom:calc(206px + var(--sb));width:76px;height:62px;padding:0;background:#1a1b20e6;border:2px solid #fff3;font-size:15px;line-height:1;touch-action:none}#bDn b{display:block;font:900 30px/.7 'Saira Condensed',sans-serif}#bDn.off,#pDn.off{opacity:.4}#bDn.lo,#pDn.lo{border-color:#7cc4ff;background:#1c5f96;animation:lo .5s infinite alternate}@keyframes lo{to{filter:brightness(1.45)}}
.pd{display:none;position:absolute;bottom:calc(140px + var(--sb));width:80px;height:176px;padding:0;border:2px solid #ffffff38;touch-action:none;color:#fff;font-size:17px;font-weight:800;line-height:1.05;background:linear-gradient(100deg,#3a3c43,#17181c 60%)}.pd b{display:block;font:900 58px/.8 'Saira Condensed',sans-serif;margin-bottom:12px}#pDn{left:calc(10px + var(--sl));border-radius:40px 10px 10px 26px}#pUp{right:calc(10px + var(--sr));border-radius:10px 40px 26px 10px;background:linear-gradient(260deg,#3a3c43,#17181c 60%)}#pUp.now{background:#1f9d4d}#pUp.or{background:#d97b08}#pUp.rd{background:#e01b0c;animation:bl .16s infinite alternate}.pd.dn{filter:brightness(1.5);transform:scale(.96)}
#hud.pad .pd{display:block}#hud.pad #bDn,#hud.pad #gate{display:none}#hud.pad #bShift{visibility:hidden}#hud.pad #tach{width:min(54vw,32vh,226px);height:min(54vw,32vh,226px)}#hud.pad #bNos{left:calc(12px + var(--sl));right:auto;bottom:calc(12px + var(--sb))!important;width:calc(50% - 17px - var(--sl)/2);height:112px!important;border-radius:8px!important;font-size:30px!important;font-family:'Saira Extra Condensed',sans-serif;font-weight:900}#hud.pad #bNos.hot{transform:none}#hud.pad #bNos small{font-size:16px;margin-top:4px;font-family:'Saira Condensed',sans-serif;font-weight:700}
#adB{margin-top:4px}#adB canvas{width:100%;display:block;border-radius:6px}#tkT{margin:0;font-size:15px}
@media(orientation:landscape) and (max-height:560px){#warm{position:absolute;left:12px;top:calc(76px + var(--st));width:250px;margin:0}#bDn{bottom:calc(182px + var(--sb))}.pd{height:128px;bottom:calc(112px + var(--sb));width:76px}#hud.pad #tach{width:min(46vh,220px);height:min(46vh,220px)}#hud.pad #bNos{width:24vw;height:92px!important}.pd b{font-size:46px}}
</style>
"""
r('<script src="https://cdn.jsdelivr.net/npm/three@0.149.0/build/three.min.js"></script>',CSS+'<script src="https://cdn.jsdelivr.net/npm/three@0.149.0/build/three.min.js"></script>')
r("if(win)confetti();","if(win)confetti();{const c=cv(900,190,g=>adDraw(g,0,0,900,190,ad(r.ai||0)));$('adB').replaceChildren(c)}")
r("let S=","let S=") if False else None
r("const HA9=0;","") if "const HA9=0;" in s else None
#@@C
exec(open('/home/claude/m/partC.py').read())
#@@FIM
open(P,'w').write(s)
