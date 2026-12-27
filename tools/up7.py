import subprocess,re
subprocess.run(['python3','/home/claude/m/up6.py'],check=True)
P='/home/claude/g/index.html';s=open(P).read()
def r(a,b,n=1):
    global s
    c=s.count(a)
    assert c==n,(c,a[:120]);s=s.replace(a,b)
# ---------- dados novos do carro ----------
NEW="tx:'',nm:'',wb:0,gf:0,gc:'#f26a1b',iv:'',hl:'',sm:'',tw:''"
r("bv:0,gr:0,wl:0,nc:''});","bv:0,gr:0,wl:0,nc:'',"+NEW+"});")
r("'gr','wl','nc','bv'];","'gr','wl','nc','bv','tx','nm','wb','gf','gc','iv','hl','sm','tw'];")
r("k.nc=hex(o.nc,'');","k.nc=hex(o.nc,'');k.gc=hex(o.gc,k.gc);for(const q of['iv','hl','sm','tw'])k[q]=hex(o[q],'');k.gf=cl(o.gf|0,0,GF.length-1);k.wb=o.wb?1:0;k.tx=String(o.tx||'').slice(0,14);k.nm=String(o.nm||'').replace(/\\D/g,'').slice(0,3);k.nick=String(o.nick||'').slice(0,22);")
# ---------- grafismos no material da pintura ----------
r("function flake(m,a){",r"""const GF=['Sem','Degradê','Chamas','Faixas duplas','Xadrez','Rajada','Camuflado','Pixels'];
function gfx(m,u){const prev=m.onBeforeCompile,pk=m.customProgramCacheKey();m.onBeforeCompile=(s,g)=>{prev(s,g);Object.assign(s.uniforms,u);s.vertexShader='varying vec3 vGf;\n'+s.vertexShader.replace('#include <begin_vertex>','#include <begin_vertex>\nvGf=position;');s.fragmentShader=`varying vec3 vGf;uniform float gfN;uniform vec3 gfC;uniform vec2 gfL;
float gh(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453);}
float gn(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(gh(i),gh(i+vec2(1.,0.)),f.x),mix(gh(i+vec2(0.,1.)),gh(i+1.),f.x),f.y);}
`+s.fragmentShader.replace('#include <color_fragment>',`#include <color_fragment>
if(gfN>.5){float X=vGf.x/gfL.x,az=abs(vGf.z),v=vGf.y+az,d=gfL.x-vGf.x,mm=0.;float aa=fwidth(vGf.x)+fwidth(vGf.y)+fwidth(vGf.z)+.0006;
 if(gfN<1.5)mm=smoothstep(.45,-.7,X);
 else if(gfN<2.5){float w=v*6.2+sin(d*2.6+vGf.y*3.)*.75;float ln=.62+1.15*pow(abs(sin(w)),1.7)+.32*sin(v*15.+1.)+.18*gn(vec2(d*3.,v*5.));mm=1.-smoothstep(-aa*2.,aa*2.,d-ln);}
 else if(gfN<3.5)mm=smoothstep(-aa,aa,az-.055)*(1.-smoothstep(-aa,aa,az-.25))+smoothstep(-aa,aa,az-.285)*(1.-smoothstep(-aa,aa,az-.305));
 else if(gfN<4.5){vec2 q=vec2(vGf.x,v)*6.5;vec2 f=smoothstep(-aa*6.5,aa*6.5,abs(fract(q*.5)-.5)-.25);float c=abs(f.x-f.y);mm=c*smoothstep(.25,-.25,X);}
 else if(gfN<5.5){float q=vGf.x*1.25+v*1.05,f=fract(q),t=clamp(.62-X*.62,0.,.86);mm=smoothstep(0.,aa*3.,f)*(1.-smoothstep(t-aa*3.,t,f));}
 else if(gfN<6.5){float n1=gn(vec2(vGf.x,v)*3.1)+.35*gn(vec2(vGf.x,v)*7.3),n2=gn(vec2(vGf.x+9.,v+4.)*3.7)+.3*gn(vec2(vGf.x,v+2.)*8.);diffuseColor.rgb*=mix(1.,.45,smoothstep(.72,.75,n2));mm=smoothstep(.74,.77,n1);}
 else{vec2 q=floor(vec2(vGf.x,v)*vec2(9.,9.));mm=step(gh(q),smoothstep(.55,-.85,X));}
 diffuseColor.rgb=mix(diffuseColor.rgb,gfC*vColor.rgb,mm);}`)};m.customProgramCacheKey=()=>'gfx'+pk;return m}
function flake(m,a){""")
r("city(pc,'p'+(pc.iridescence?1:0),1);city(p2,'q',.9);","""city(pc,'p'+(pc.iridescence?1:0),1);city(p2,'q',.9);const gu={gfN:{value:0},gfC:{value:new T.Color()},gfL:{value:new T.Vector2(c.L/2,c.W)}},gu2={...gu,gfN:{value:0}},setGf=()=>{gu.gfN.value=k.gf||0;gu2.gfN.value=k.gf==3||k.gf==6?k.gf:0;gu.gfC.value.set(k.gc||'#f26a1b')};setGf();gfx(pc,gu);gfx(p2,gu2);""")
r("G.repaint=()=>{pc.color.set(k.col);","G.repaint=()=>{setGf();if(G.sco)G.sco.color.set(k.col);pc.color.set(k.col);")
r("mesh(q,O(new T.MeshPhysicalMaterial({color:k.col,clearcoat:1,envMapIntensity:1.2,...fin})),0,0,0,o)","mesh(q,G.sco=O(new T.MeshPhysicalMaterial({color:k.col,clearcoat:1,envMapIntensity:1.2,...fin})),0,0,0,o)")
# interior, faróis, letra do pneu, fumaça
r("const acc=O(new T.MeshStandardMaterial({color:k.cal,","const acc=O(new T.MeshStandardMaterial({color:k.iv||k.cal,")
r("const mt={paint1:pc,paint2:p2,inA:acc,tail:tl};","const mt={paint1:pc,paint2:p2,inA:acc,tail:tl};if(k.hl)mt.head=O(new T.MeshBasicMaterial({color:new T.Color(k.hl).multiplyScalar(4.5),...DS}));")
r("const bu=mesh(new T.CircleGeometry(r*.55,28),S1.head,","const bu=mesh(new T.CircleGeometry(r*.55,28),mt.head||S1.head,")
r("[[hx,1,'#eaf2ff',.9,.5]","[[hx,1,k.hl||'#eaf2ff',.9,.5]")
r("opacity:.3,color:'#dfe9ff'}),c.L/2+6","opacity:.3,color:k.hl||'#dfe9ff'}),c.L/2+6")
r("function mkWheel(c,k){","const TWC={};function mkWheel(c,k){")
r("new T.RingGeometry(ri+.024,r-.028,48),tyreT,","new T.RingGeometry(ri+.024,r-.028,48),k.tw?TWC[k.tw]||(TWC[k.tw]=Object.assign(tyreT.clone(),{color:new T.Color(k.tw)})):tyreT,")
r("rnd(1.8,3),'#c9c6c4',0,.4)","rnd(1.8,3),car.k.sm||'#c9c6c4',0,car.k.sm?.55:.4)")
r("'#c4c6ca',0,.26)","meCar.k.sm||'#c4c6ca',0,meCar.k.sm?.42:.26)");r("'#c4c6ca',0,.24)","opCar.k.sm||'#c4c6ca',0,opCar.k.sm?.4:.24)")
# ---------- adesivos: texto livre, número e faixa no para-brisa ----------
i=s.index(" // adesivo projetado na porta");j=s.index(" // kit: lâmina dianteira")
s=s[:i]+r""" // adesivos projetados: texto da porta, número e faixa do para-brisa
 {const lum=new T.Color(k.col).getHSL({}).l,ink=lum>.5?'#111':'#fff',xm=(uv2x(c,c.wf)+uv2x(c,c.wr))/2,dk=c.dk=c.dk||{};
  const dmat=t=>{own.push(t);return O(new T.MeshStandardMaterial({map:t,transparent:true,roughness:.35,envMapIntensity:1,polygonOffset:true,polygonOffsetFactor:-4,...DS}))};
  const side_=(id,xc,yc,ww,hh)=>dk[id]||(dk[id]=[1,-1].map(s=>{const NX=14,NY=6,p=[],u=[],ix=[];for(let j=0;j<=NY;j++)for(let i=0;i<=NX;i++){const x=xc+(i/NX-.5)*ww*s,y=yc+(j/NY-.5)*hh,h=hit(solid,V(x,y,s*2),V(0,0,-s));p.push(x,y,(h?h.point.z:s*c.W*.95)+s*.005);u.push(i/NX,j/NY)}for(let j=0;j<NY;j++)for(let i=0;i<NX;i++){const a=j*(NX+1)+i;ix.push(a,a+1,a+NX+2,a,a+NX+2,a+NX+1)}const o=new T.BufferGeometry();o.setAttribute('position',new T.Float32BufferAttribute(p,3));o.setAttribute('uv',new T.Float32BufferAttribute(u,2));o.setIndex(ix);o.computeVertexNormals();o.keep=1;return o}));
  const put=(gs,m)=>{for(const o of gs){const q=new T.Mesh(o,m);q.renderOrder=1;B.add(q)}},txt=(k.tx||'GROWSE MKT').toUpperCase();
  if(k.dec){const t=tex(cv(1024,200,g=>{g.fillStyle=ink;g.font='900 190px '+FNT;g.textAlign='center';g.textBaseline='middle';const w=g.measureText(txt).width;if(txt!='GROWSE MKT'&&w<940)g.fillText(txt,512,108);else g.fillText(txt,512,108,1000)}));put(k.nm?side_('b',xm+.27,c.R*1.42,.86,.17):side_('a',xm,c.R*1.42,1.15,.225),dmat(t))}
  if(k.nm){const t=tex(cv(256,256,g=>{g.fillStyle='#f6f4ee';g.beginPath();g.arc(128,128,122,0,PI*2);g.fill();g.lineWidth=8;g.strokeStyle='#111';g.beginPath();g.arc(128,128,112,0,PI*2);g.stroke();g.fillStyle='#111';g.font='900 '+(k.nm.length>2?128:168)+'px '+FNT;g.textAlign='center';g.textBaseline='middle';g.fillText(k.nm,128,138,190)}));put(side_('n',xm-(k.dec?.42:0),c.R*1.42,.4,.4),dmat(t))}
  if(k.wb){const all=[ms.glass,...solid],dn=(x,z)=>{const h=hit(all,V(x,4,z),V(0,-1,0));return h};
   const o=dk.w||(dk.w=(()=>{let x0=null,y0=0,yt=0;const ys=[];for(let x=FX-.6;x>RX+1;x-=.04){const h=dn(x,.04);if(!h)continue;if(x0==null&&h.object==ms.glass){x0=x;y0=h.point.y}if(x0!=null){ys.push([x,h.point.y]);yt=Math.max(yt,h.point.y)}}if(x0==null)return null;const at=f=>{const Y=y0+(yt-y0)*f,q=ys.find(p=>p[1]>=Y);return q?q[0]:x0-.5},xa=at(.62),xb=at(.86),NX=20,NY=3,p=[],u=[],ix=[],zw=c.W*.56;for(let j=0;j<=NY;j++)for(let i=0;i<=NX;i++){const z=(.5-i/NX)*2*zw,x=lp(xa,xb,j/NY)-.10*(z/zw)*(z/zw),h=dn(x,z);p.push(x+.004,(h?h.point.y:y0)+.007,z);u.push(i/NX,j/NY)}for(let j=0;j<NY;j++)for(let i=0;i<NX;i++){const a=j*(NX+1)+i;ix.push(a,a+1,a+NX+2,a,a+NX+2,a+NX+1)}const o=new T.BufferGeometry();o.setAttribute('position',new T.Float32BufferAttribute(p,3));o.setAttribute('uv',new T.Float32BufferAttribute(u,2));o.setIndex(ix);o.computeVertexNormals();o.keep=1;return o})());
   if(o){const t=tex(cv(1024,128,g=>{g.fillStyle=k.gf?k.gc:k.cal;g.fillRect(0,0,1024,128);const l2=new T.Color(k.gf?k.gc:k.cal).getHSL({}).l;g.fillStyle=l2>.45?'#111':'#fff';g.font='900 112px '+FNT;g.textAlign='center';g.textBaseline='middle';g.fillText((k.nick||CARS[k.c].name).toUpperCase(),512,70,900)}));const q=new T.Mesh(o,dmat(t));q.renderOrder=3;B.add(q)}}}
"""+s[j:]
# ---------- tela da garagem ----------
i=s.index('<section id="gar" class="scr">');j=s.index('</section>',i)
s=s[:i]+'''<section id="gar" class="scr">
<div class="top"><button id="gBack">Voltar</button><span id="cash1"></span></div>
<h2 id="gName" style="margin-top:10px"></h2><div id="stats"></div>
<div class="sp" id="gMid"><div class="tl"><button id="gPv" aria-label="Carro anterior">‹</button><button id="gUn" disabled>Desfazer</button><button data-rev="1" id="gRv">Ouvir</button><button id="gFo">Foto</button><button id="gNx" aria-label="Próximo carro">›</button></div></div>
<div class="sheet"><nav class="tabs" id="tabs"></nav><nav id="chips"></nav><div id="opts"></div><button class="go" id="gRace">Ir para a pista</button></div>
'''+s[j:]
r('<section id="pick" class="scr">','''<section id="foto" class="scr"><div class="top"><button id="fX">Fechar</button><div class="row" id="fBg"></div></div><p id="fH">Arraste para girar o carro</p><div class="sp"></div><button class="go" id="fGo">Tirar foto</button></section>
<div id="fOut" hidden><img id="fImg" alt="Foto do seu carro"><p>Segure o dedo na foto para salvar.</p><div class="row"><button id="fSh" class="go">Compartilhar</button><button id="fDl">Baixar</button><button id="fCl">Fechar</button></div></div>
<section id="pick" class="scr">''')
r("const SC=['home','gar',","const SC=['home','gar','foto',")
s=s.replace('#tabs button{padding-left:8px!important;padding-right:8px!important;font-size:15px!important}</style>','''.tabs{border-bottom:1px solid var(--line)}#tabs{gap:0}#tabs button{flex:1;padding:8px 2px;font-size:18px;font-weight:700}
#chips{display:flex;gap:8px;overflow-x:auto;scrollbar-width:none;margin:0 calc(-16px - var(--sr)) 0 calc(-16px - var(--sl));padding:0 calc(16px + var(--sr)) 0 calc(16px + var(--sl))}#chips button{flex:none;min-height:40px;padding:6px 14px;border-radius:20px;background:#3b2d30;color:var(--dim);font-size:16px}#chips .on{background:var(--ink);color:#1b1518}
#opts{height:126px;overflow:hidden auto;margin:0 calc(-16px - var(--sr)) 0 calc(-16px - var(--sl));padding:0 calc(16px + var(--sr)) 0 calc(16px + var(--sl));display:flex;flex-direction:column;justify-content:safe center;touch-action:pan-x pan-y}
.hs{display:flex;gap:10px;overflow-x:auto;scrollbar-width:none;margin:0 -16px;padding:4px 16px;scroll-snap-type:x proximity;flex:none}#opts .hs button{flex:none;scroll-snap-align:center;background:#3b2d30;text-align:left;line-height:1.2;font-size:17px;font-weight:700;min-width:112px;max-width:190px;min-height:64px;padding:10px 14px;border-radius:8px}
#opts .hs small{display:block;color:var(--dim);font-size:14px;font-weight:600}#opts .hs .on{box-shadow:inset 0 0 0 3px #fff}
#opts .hs.car button{width:158px;min-height:104px;display:flex;flex-direction:column;justify-content:space-between}#opts .hs.car b{display:block;font:900 23px/1 'Saira Extra Condensed',sans-serif}
#opts .hs.upg button{width:186px;min-height:112px;display:grid;gap:4px;align-content:space-between}#opts .hs.upg .pr{justify-self:start;background:var(--red);color:#fff;border-radius:4px;padding:1px 8px;font-size:16px}#opts .hs.upg .no .pr{background:#54433f;color:var(--dim)}#opts .hs.upg .mx .pr{background:none;color:var(--ok);padding:0}
.pips i{width:auto;flex:1;height:6px}#opts .hs+.sw,.fld .sw{flex-wrap:nowrap;overflow-x:auto;scrollbar-width:none;flex:none}#opts .hs+.sw{margin:6px 0 0}#opts .sw button,#opts .sw input{flex:none}.fld .sw{margin-right:-16px;padding-right:16px}.fld{display:grid;grid-template-columns:auto 1fr;gap:6px 10px;align-items:center}.fld label{color:var(--dim);font-size:16px}.fld .txt{min-height:44px}
#gMid{position:relative}#gMid button{pointer-events:auto;background:#1b1518b0}#gar .tl #gPv,#gar .tl #gNx{font:900 34px/1 'Saira Condensed',sans-serif;width:52px;padding:0 0 5px;background:#1b1518d9}#gPv{margin-right:auto}#gNx{margin-left:auto}#gar{background:linear-gradient(#1b1518e0,#1b151800 27%)}.tl{position:absolute;right:0;bottom:10px;left:0;display:flex;gap:8px;justify-content:center}.tl button{min-height:44px;padding:6px 14px;font-size:16px}#gUn:disabled{opacity:.4}
#stats .up1{color:var(--ok)}#stats i{font-style:normal;font-size:15px;color:var(--ok);margin-left:5px}
#foto .top{display:flex;justify-content:space-between;gap:10px}#foto .row{flex:none}#fH{text-align:center;margin:10px 0;text-shadow:0 1px 8px #000}#fOut{position:fixed;inset:0;z-index:9;background:#120d0ff5;display:flex;flex-direction:column;align-items:center;gap:10px;padding:calc(14px + var(--st)) 16px calc(14px + var(--sb))}#fOut[hidden]{display:none}#fOut img{flex:1;min-height:0;max-width:100%;object-fit:contain;border-radius:8px;-webkit-touch-callout:default;user-select:auto;-webkit-user-select:auto}#fOut p{margin:0;color:var(--dim)}#fOut .row{width:100%;max-width:440px}#fOut .go{font-size:18px;min-height:48px}
@media(orientation:landscape) and (max-height:560px){.hs{flex-wrap:wrap;overflow:visible}#opts{justify-content:flex-start;flex:1;height:auto}#gar .sheet{position:absolute}#gMid{width:52%}#gar h2{max-width:50%}}
@media(max-height:620px) and (orientation:portrait){#opts{height:112px}#gar h2{font-size:26px}#stats b{font-size:20px}}
</style>''')
assert '#gMid{position' in s
# ---------- lógica da garagem ----------
i=s.index("const TABS=[");j=s.index("let back='home';")
s=s[:i]+r"""const KIND={rua:['trio','caixa','pulga','bola','joana'],esp:['gt','trov','kat','fag','cas','saci','cur','boi'],suv:['uru','tatu','jag'],arr:['urua','caia','joaa','trva']};
const TABS=[['Carros',[['todos','Todos'],['rua','Rua'],['esp','Esportivos'],['suv','SUV'],['arr','Arrancada']]],
 ['Pintura',[['est','Estilos prontos'],['col','Cor'],['fin','Acabamento'],['gf','Grafismo'],['st','Recortes'],['tx','Nome e número'],['pl','Placa'],['iv','Interior']]],
 ['Peças',[['wh','Rodas'],['wc','Cor da roda'],['pn','Pneu e freio'],['kit','Kit'],['sp','Aerofólio'],['sc','Capô'],['low','Altura'],['tint','Vidros'],['luz','Faróis'],['ne','Neon'],['sm','Fumaça']]],
 ['Motor',[['pot','Potência'],['tra','Tração'],['cam','Câmbio'],['nit','Nitro'],['fg','Cor do fogo'],['tur','Turbo']]]];
let tab=0,sub=[0,0,0,0],ry=-.6,drag=null,rv=.25,foc=null,fz=0;const undo=[];
// para onde a câmera vai em cada grupo: ângulo, altura e ponto do carro (x em meias-larguras), aproximação
const FOC={est:[-.75],col:[-.75],fin:[-.75],gf:[-.55],st:[-.35],tx:[-.12,.75,0,.55],pl:[.98,.6,-.9,.5],iv:[-.7,.95,.05,.5],wh:[-.3,.42,'f',.5],wc:[-.3,.42,'f',.5],pn:[-.3,.42,'f',.42],kit:[-.95],sp:[.85,.85,-.75,.62],sc:[-1.05,.85,.5,.55],low:[0,.4,0,.85],tint:[-1.0,.95,.1,.62],luz:[-1.15,.6,.9,.5],ne:[-.4],sm:[.6],nit:[.95],pot:null,tra:[-.1],cam:null,tur:null};
const grp=()=>TABS[tab][1][sub[tab]][0];
function setFoc(){const f=FOC[grp()];foc=f?{a:f[0],y:f[1],x:f[2],z:f[3],go:1}:null}
let ls_=null;
function stats(){const c=cfg(),s=spec(c),v=[Math.round(s.hp),Math.round(s.kg),s.et],o=ls_&&ls_.c==S.cur&&ls_.d==S.dist?ls_.v:null;$('gName').textContent=carName(c);$('cash1').textContent='Saldo '+S.cash.toLocaleString('pt-BR');
 const df=o?[v[0]-o[0],v[1]-o[1],v[2]-o[2]]:[0,0,0];ls_={c:S.cur,d:S.dist,v};$('stats').innerHTML=[['Potência',v[0]+' cv',df[0]>0&&'+'+df[0]],['Peso',v[1]+' kg',df[1]<0&&''+df[1]],[LENS[S.dist]+' m, estimado',fx(v[2],1)+' s',df[2]<-.04&&fx(df[2],1)]].map(a=>`<span>${a[0]}<b class="${a[2]?'up1':''}">${a[1]}</b></span>`).join('')}
const sw=(id,l,cur,cust=1)=>`<div class="sw">${l.map(c=>`<button data-${id}="${c}" class="${c==cur?'on':''}" style="background:${c||'repeating-linear-gradient(45deg,#1b1518 0 6px,#54433f 6px 12px)'}" aria-label="${c?'Cor '+c:'Original'}"></button>`).join('')}${cust?`<input type="color" id="x${id}" data-x="${id}" value="${/^#.{6}$/.test(cur)?cur:'#ffffff'}" aria-label="Escolher outra cor">`:''}</div>`;
const cards=(id,l,cur)=>`<div class="hs">${l.map((t,i)=>`<button data-${id}="${i}" class="${i==cur?'on':''}">${t}</button>`).join('')}</div>`;
const upg=l=>`<div class="hs upg">${l.map(k=>{let[,n,t]=UPS.find(u=>u[0]==k);const c=cfg(),v=c.up[k],mx=upMax(k),co=v<mx?costOf(k,v):0,no=v<mx&&S.cash<co;if(k=='esc'&&!CARS[c.c].ex.length&&!CARS[c.c].drag)n='Bateria de alta descarga';return`<button data-up="${k}" class="${v>=mx?'mx':no?'no':''}"><span>${n}<small>${t}</small></span><span class="pips">${[...Array(mx).keys()].map(i=>`<i class="${i<v?'f':''}"></i>`).join('')}</span><span class="pr">${v>=mx?'No máximo':no?'Falta '+(co-S.cash).toLocaleString('pt-BR'):co.toLocaleString('pt-BR')}</span></button>`}).join('')}</div>`;
// estilos prontos: mudam só a aparência, nunca a potência
const LK0={fin:0,st:'',ne:'',gf:0,tint:0,low:0,kit:0,sp:0,sc:0,wl:0,dec:1,nm:'',wb:0,hl:'',iv:'',sm:'',tw:''};
const LOOK=[['Blackout','Tudo preto',{col:'#07080a',fin:1,st:'#07080a',wh:1,wc:6,cal:'#26262a',tint:2,low:1,sp:1,dec:0,kit:1,iv:'#1c1c20'}],
 ['Pista','Branco e vermelho',{col:'#f2f2ee',st:'#c4161c',gf:3,gc:'#c4161c',wh:4,wc:3,cal:'#d4141a',kit:2,low:2,sp:2,nm:'27',wb:1}],
 ['Rua de noite','Azul com neon',{col:'#1450b4',wh:6,wc:3,cal:'#f3c400',kit:1,low:2,sp:1,tint:1,ne:'#2e7bff',hl:'#7ab8ff',sm:'#4f8dff'}],
 ['Fogo','Preto com chamas',{col:'#101114',gf:2,gc:'#f26a1b',wh:4,wc:6,wl:2,cal:'#f26a1b',low:1,sc:1,sm:'#ff8a3a',tint:1,tw:'#ff8a3a'}],
 ['Vaporwave','Roxo e rosa',{col:'#5a2bb0',fin:3,gf:1,gc:'#ff3f8e',wh:7,wc:2,cal:'#ff3f8e',ne:'#ff4fd0',low:2,kit:1,sm:'#ff6fd0',hl:'#ff9be0'}],
 ['Retrô','Creme e cromado',{col:'#e9dcc0',fin:1,st:'#6a2a1c',wh:4,wc:2,wl:1,cal:'#6a2a1c',iv:'#8a4a2c',hl:'#ffe08a',tw:'#ffffff'}],
 ['Militar','Fosco camuflado',{col:'#5b6348',fin:2,gf:6,gc:'#2c3324',st:'#22261c',wh:9,wc:6,cal:'#22261c',tint:1,kit:1,nm:'13'}],
 ['Digital','Pixels verdes',{col:'#14171c',fin:2,gf:7,gc:'#36ff88',wh:8,wc:6,wl:2,cal:'#2fae55',ne:'#36ff88',low:1,sm:'#4dff9a',sp:2,kit:2}]];
const LKK=['col','fin','st','wh','wc','cal','sp','ne','dec','kit','low','tint','sc','wl','nc','tx','nm','wb','gf','gc','iv','hl','sm','tw'];
const CLR=['col','st','cal','ne','nc','gc','iv','hl','sm','tw'];
const VIEW={
 est:()=>'<div class="hs">'+LOOK.map((l,i)=>`<button data-look="${i}">${l[0]}<small>${l[1]}</small></button>`).join('')+'<button data-look="r">Sorteio<small>Surpresa a cada toque</small></button><button data-look="o">Original<small>Como veio</small></button>'+(S.lk||[]).map((l,i)=>`<button data-look="s${i}">${'Meu estilo '+(i+1)}<small>Salvo por você</small></button>`).join('')+'<button data-look="+">Salvar este<small>Usar em outro carro</small></button></div>',
 col:c=>sw('col',COLORS,c.col),fin:c=>cards('fin',FIN,c.fin),
 gf:c=>cards('gf',GF,c.gf)+(c.gf?sw('gc',['#f26a1b','#c4161c','#ffffff','#101114','#f3b400','#2e7bff'],c.gc):''),
 st:c=>sw('st',['','#ffffff','#111214','#c4161c','#f3b400','#1450b4','#0c7a5b'],c.st),
 tx:c=>`<div class="fld"><label for="tx">Na porta</label><input class="txt" id="tx" maxlength="14" autocomplete="off" placeholder="GROWSE MKT"><label for="nm">Número</label><input class="txt" id="nm" maxlength="3" inputmode="numeric" autocomplete="off" placeholder="Sem número"></div>`,
 pl:c=>`<div class="fld"><label for="pl">Placa</label><input class="txt" id="pl" maxlength="8" autocomplete="off"><label for="nick">Apelido</label><input class="txt" id="nick" maxlength="22" autocomplete="off" placeholder="${CARS[S.cur].name}"></div>`,
 iv:c=>sw('iv',['','#1c1c20','#8a4a2c','#c4161c','#e9dcc0','#1d4fc0','#f26a1b'],c.iv),
 wh:c=>cards('wh',WHEELS,c.wh),
 wc:c=>'<div class="sw">'+WCOL.map((q,i)=>`<button data-wc="${i}" class="${i==c.wc?'on':''}" style="background:${q}" aria-label="Cor ${i+1}"></button>`).join('')+'</div>'+(c.wh?cards('wl',['Borda igual','Cromada','Cor do freio'],c.wl).replace('class="hs"','class="hs sm"'):''),
 pn:c=>'<div class="fld"><label>Freio</label>'+sw('cal',['#f3c400','#d4141a','#1d5fd0','#2fae55','#1a1a1c'],c.cal)+(c.wh?'<label>Letra</label>'+sw('tw',['','#ffffff','#f3c400','#ff3b2a','#4f8dff'],c.tw):'')+'</div>',
 kit:c=>cards('kit',['Original','Pista<small>Lâmina e saias</small>','Competição<small>Mais largo embaixo</small>','Arrancada<small>Compressor e paraquedas</small>'],c.kit),
 sp:c=>cards('sp',['Sem','Discreto','De corrida'],c.sp),sc:c=>c.kit==3?'<p class="lab">O kit Arrancada já usa o compressor no capô.</p>':cards('sc',['Liso','Entrada de ar'],c.sc),
 low:c=>cards('low',['Original','Rebaixado','No chão'],c.low),tint:c=>cards('tint',['Originais','Fumê','Pretos'],c.tint)+cards('wb',['Sem faixa','Faixa com o apelido'],c.wb).replace('class="hs"','class="hs sm"'),
 luz:c=>sw('hl',['','#ffe08a','#ffb03a','#7ab8ff','#b48aff','#ff5a4a','#5affa0'],c.hl),ne:c=>sw('ne',NEON,c.ne),
 sm:c=>sw('sm',['','#ff4a3a','#ff8a3a','#ffd23c','#4dff9a','#4f8dff','#a86bff','#ff6fd0'],c.sm),
 pot:()=>upg(['motor','turbo','ecu','esc','inter']),tra:()=>upg(['pneu','susp','peso']),
 cam:c=>'<div class="hs upg" style="align-items:stretch">'+upg(['cambio']).replace(/^<div[^>]*>|<\/div>$/g,'')+['Curta<small>Até 500 cv</small>','Original<small>Relação de fábrica</small>','Longa<small>Acima de 800 cv</small>'].map((t,i)=>`<button data-gr="${i}" class="gr ${i==c.gr+1?'on':''}"><span>${t}</span><small>Grátis</small></button>`).join('')+'</div>',
 nit:()=>upg(['cil','nitro']),fg:c=>sw('nc',['#3f6bff','#a24bff','#2fe07a','#ff7a1c','#ff3f8e'],c.nc||'#3f6bff'),
 tur:c=>PROF[CARS[c.c].id].tb||c.up.turbo?cards('bv',['Original<small>Toque para ouvir</small>','Espirro<small>Pshhh</small>','Metralhada<small>Stu-tu-tu</small>'],c.bv||0):CARS[c.c].cyl<0?'<p class="lab">Carro elétrico não tem turbo.</p>':'<p class="lab">Este carro é aspirado. Compre o Turbo em Potência para liberar a descarga.</p>'};
const listOf=()=>{const g=TABS[0][1][sub[0]][0];return CARS.map((k,i)=>i).filter(i=>g=='todos'||KIND[g].includes(CARS[i].id))};
function opts(keep){const c=cfg(),o=$('opts'),h0=[...o.querySelectorAll('.hs')].map(e=>e.scrollLeft),y=o.scrollTop;
 $('tabs').innerHTML=TABS.map((t,i)=>`<button data-t="${i}" class="${i==tab?'on':''}">${t[0]}</button>`).join('');
 const cx=$('chips'),cl0=cx.scrollLeft,same=cx.dataset.t==tab;cx.dataset.t=tab;cx.innerHTML=TABS[tab][1].map((g,i)=>`<button data-g="${i}" class="${i==sub[tab]?'on':''}">${g[1]}</button>`).join('');cx.scrollLeft=same?cl0:0;
 const g=grp();o.innerHTML=tab?VIEW[g](c):`<div class="hs car">${listOf().map(i=>{const k=CARS[i];return`<button data-car="${i}" class="${i==S.cur?'on':''}"><span><b>${S.cars[i].nick?'':''}${k.name}</b><small>${k.tag}</small></span><small>${k.hp.toLocaleString('pt-BR')} cv, ${k.kg.toLocaleString('pt-BR')} kg</small></button>`}).join('')}</div>`;
 for(const id of['nick','pl','tx','nm'])if($(id))$(id).value=c[id]||'';
 const mid=(e,b)=>{if(e&&b)e.scrollLeft=b.offsetLeft-e.offsetLeft-(e.clientWidth-b.offsetWidth)/2};mid(cx,cx.querySelector('.on'));
 o.querySelectorAll('.hs').forEach((e,i)=>{if(keep&&h0[i]!=null)e.scrollLeft=h0[i];else mid(e,e.querySelector('.on'))});o.scrollTop=keep?y:0;$('gUn').disabled=!undo.length;stats()}
const mark=()=>{undo.push([S.cur,JSON.stringify(cfg())]);if(undo.length>40)undo.shift();$('gUn').disabled=false};
const clack=()=>{audio();burst(1500,.05,.16,'bandpass');burst(300,.08,.2)};
function pickCar(i){S.cur=i;save();opts();setShow();clack()}
$('tabs').onclick=e=>{const b=e.target.closest('[data-t]');if(b){tab=+b.dataset.t;setFoc();opts()}};
$('chips').onclick=e=>{const b=e.target.closest('[data-g]');if(b){sub[tab]=+b.dataset.g;setFoc();opts()}};
$('gPv').onclick=$('gNx').onclick=e=>{const l=listOf(),d=e.currentTarget.id=='gNx'?1:-1,i=l.indexOf(S.cur);pickCar(l[(i<0?0:i+d+l.length)%l.length])};
$('gRv').onclick=()=>revv();
$('gUn').onclick=()=>{const u=undo.pop();if(!u)return;const up=S.cars[u[0]].up;S.cur=u[0];Object.assign(S.cars[u[0]],JSON.parse(u[1]),{up});save();opts();setShow()};
function applyLook(v){const c=cfg(),R1=n=>Math.random()*n|0;mark();
 if(v=='r'){const l=LOOK[R1(LOOK.length)][2];Object.assign(c,LK0,{col:COLORS[R1(COLORS.length)],fin:R1(4),gf:R1(GF.length),gc:['#f26a1b','#c4161c','#ffffff','#101114','#f3b400','#2e7bff','#36ff88','#ff3f8e'][R1(8)],wh:R1(WHEELS.length),wc:R1(WCOL.length),wl:R1(3),cal:l.cal,kit:R1(3),low:R1(3),sp:R1(3),sc:R1(2),tint:R1(3),ne:NEON[R1(NEON.length)],nm:Math.random()<.5?''+(1+R1(99)):''})}
 else if(v=='o'){const d=defCfg(S.cur);for(const k of LKK)c[k]=d[k]}
 else if(v[0]=='s')Object.assign(c,S.lk[+v.slice(1)]);
 else{const l=LOOK[+v][2];Object.assign(c,LK0,l,{kit:CARS[c.c].drag?3:l.kit||0})}save()}
$('opts').onclick=e=>{const b=e.target.closest('button');if(!b)return;const d=b.dataset,c=cfg();
 if('car'in d)return pickCar(+d.car);
 if('up'in d){const l=c.up[d.up];if(l>=upMax(d.up))return toast('Essa peça já está no máximo');const co=costOf(d.up,l);if(S.cash<co)return toast('Falta '+(co-S.cash).toLocaleString('pt-BR')+'. Vença corridas para juntar');S.cash-=co;c.up[d.up]++;save();opts(1);clack();setTimeout(()=>beep(980,.12),90);return}
 if('look'in d){if(d.look=='+'){S.lk=[...(S.lk||[]),Object.fromEntries(LKK.map(k=>[k,c[k]]))].slice(-4);save();opts(1);return toast('Estilo salvo. Ele aparece aqui em qualquer carro')}applyLook(d.look);opts(1);setShow();clack();return}
 let ch=0;for(const k in d){const v=CLR.includes(k)?d[k]:k=='gr'?+d[k]-1:+d[k];if(c[k]!==v){if(!ch)mark();ch=1;c[k]=v}}save();
 if('bv'in d){audio();AC&&bov(prof({c:CARS[c.c],k:c}),.5,0);opts(1);return}opts(1);if(!ch||'gr'in d)return;
 if(['col','st','gf','gc'].some(k=>k in d)&&!c.wb&&!('col'in d&&(c.dec||c.nm)))showCar.repaint();else setShow();if(!['col','st','gc','iv','hl','sm','nc','ne'].some(k=>k in d))clack()};
let inQ=0;$('opts').addEventListener('focusin',e=>{if(e.target.matches('input'))mark()});
$('opts').oninput=e=>{const t=e.target,c=cfg(),later=ms=>{clearTimeout(inQ);inQ=setTimeout(setShow,ms)};if(t.dataset.x){c[t.dataset.x]=t.value;save();if(/^(col|st|gc)$/.test(t.dataset.x))showCar.repaint();else later(120)}
 else if(t.id=='nick'){c.nick=t.value.trim();save();stats();if(c.wb)later(400)}else if(t.id=='pl'){c.pl=t.value.toUpperCase();save();later(400)}
 else if(t.id=='tx'){c.tx=t.value.trim();c.dec=1;save();later(400)}else if(t.id=='nm'){c.nm=t.value=t.value.replace(/\D/g,'');save();later(300)}};
$('opts').onchange=e=>{if(e.target.dataset.x)opts(1)};
// ---------- foto do carro ----------
const FBG=[['Grafite','#3a3b3e','#08090a'],['Vermelho','#7a1612','#0c0405'],['Azul','#153a66','#04070c']];let fb=0,fB=null;
function studio(on){const hide=GS.children.filter(o=>o.isMesh&&!o.isFloor&&o!==turn);for(const o of hide){if(on)o.v0=o.visible,o.visible=false;else if(o.v0!=null)o.visible=o.v0,o.v0=null}
 if(on){const[,a,b]=FBG[fb];GS.background=tex(cv(64,512,(g,w,h)=>{const q=g.createLinearGradient(0,0,0,h);q.addColorStop(0,b);q.addColorStop(.42,a);q.addColorStop(.62,b);q.addColorStop(1,b);g.fillStyle=q;g.fillRect(0,0,w,h)}));GS.fog.color.set(b);GS.fog.near=9;GS.fog.far=22}else{if(GS.background.isTexture)GS.background.dispose();GS.background=new T.Color('#231c1f');GS.fog.color.set('#231c1f');GS.fog.near=16;GS.fog.far=34}}
const fUI=()=>{$('fBg').innerHTML=FBG.map((f,i)=>`<button data-f="${i}" aria-label="Fundo ${f[0]}" style="width:44px;padding:0;border-radius:50%;background:linear-gradient(${f[2]},${f[1]},${f[2]});${i==fb?'box-shadow:0 0 0 3px #fff':''}"></button>`).join('')};
$('gFo').onclick=()=>{mode='foto';foc=null;rv=0;ry=.66;show('foto');fUI();studio(1)};
$('fBg').onclick=e=>{const b=e.target.closest('[data-f]');if(b){studio(0);fb=+b.dataset.f;studio(1);fUI()}};
const fEnd=()=>{studio(0);$('fOut').hidden=true;garage()};$('fX').onclick=fEnd;$('fCl').onclick=()=>$('fOut').hidden=true;
$('fGo').onclick=()=>{const a=Math.max(1.3,Math.min(2.3,screen.height/screen.width||2.1)),w=1080,h=Math.round(w*(a<1.4?16/9:a));const q0=Q;Q=2;R.setPixelRatio(1);R.setSize(w,h,false);cam.aspect=w/h;rtSize();shot=1;frame(0);shot=0;let u='';try{u=$('gl').toDataURL('image/jpeg',.93)}catch(e){}Q=q0;size();frame(0);if(!u||u.length<9999)return toast('Não consegui tirar a foto neste celular');const bin=atob(u.split(',')[1]),ar=new Uint8Array(bin.length);for(let i=0;i<bin.length;i++)ar[i]=bin.charCodeAt(i);fB=new File([ar],'meu-carro.jpg',{type:'image/jpeg'});$('fImg').src=u;$('fSh').hidden=!(navigator.canShare&&navigator.canShare({files:[fB]}));$('fOut').hidden=false;audio();burst(5200,.05,.3,'highpass')};
let shot=0;$('fSh').onclick=()=>navigator.share({files:[fB],title:'Arrancada Growse',text:'Meu carro na Arrancada Growse'}).catch(()=>{});
$('fDl').onclick=()=>{const a=document.createElement('a');a.href=URL.createObjectURL(fB);a.download='meu-carro.jpg';a.click();setTimeout(()=>URL.revokeObjectURL(a.href),4e3)};
"""+s[j:]
r("race=null;engSnd(0,0,4,0,0);show('gar');opts();if(!showCar||showCar.k!==cfg())setShow();else setShow()}","race=null;engSnd(0,0,4,0,0);show('gar');setFoc();opts();setShow()}")
r("const fl=mesh(new T.PlaneGeometry(50,50)","const fl=mesh(new T.PlaneGeometry(50,50)")
r("GS);fl.rotation.x=-PI/2;fl.layers.set(1);\n","GS);fl.isFloor=1;fl.rotation.x=-PI/2;fl.layers.set(1);\n")
r("addEventListener('contextmenu',e=>e.preventDefault());","addEventListener('contextmenu',e=>{if(e.target.id!='fImg')e.preventDefault()});")
r("drag=e.clientX;ry+=d*.01;","drag=e.clientX;if(foc)foc.go=0;ry+=d*.01;")
r("$('gl').addEventListener('pointerdown',e=>drag=e.clientX)","$('gl').addEventListener('pointerdown',e=>{drag=e.clientX;if(document.activeElement&&document.activeElement.blur)document.activeElement.blur()})")
# compressor sobre o capô, longe do vidro
r("const x=FX-1.0,h=hit(Object.values(ms),V(x,3,.05),V(0,-1,0)),y=h?h.point.y:.9;","const x=FX-.74,h=hit(Object.values(ms),V(x-.12,3,.05),V(0,-1,0)),y=h?h.point.y-.015:.85;")
# câmera
r(" if(drag==null){rv+=((calm?0:.22)-rv)*.03;ry+=rv*dt}turn.rotation.y=ry;GS.sign.visible=false;const port=cam.aspect<.9,g=mode=='gar';"," const ph=mode=='foto';if(drag==null){if(foc&&foc.go&&mode=='gar'){const d=Math.atan2(Math.sin(foc.a-ry),Math.cos(foc.a-ry));ry+=d*(1-Math.exp(-dt*5));rv=0}else{rv+=((calm||ph||mode=='gar'?0:.22)-rv)*.05;ry+=rv*dt}}turn.rotation.y=ry;GS.sign.visible=false;const port=cam.aspect<.9,g=mode=='gar';")
r("cam.lookAt(land?(g?1.7:-.6):0,g&&port?-.75:port?.1:.75,0);cam.updateProjectionMatrix();","""cam.lookAt(land?(g?1.7:-.6):0,g&&port?-.75:port?.1:.75,0);
 if(g||fz>.002){const f=g&&foc&&foc.z?foc:null;fz+=((f?1:0)-fz)*(1-Math.exp(-dt*5));if(f){fT.z=f.z;const c=showCar.c,x=f.x=='f'?uv2x(c,c.wf):f.x*c.L/2,z=f.x=='f'||Math.abs(f.x)<.1?c.W*.9:0;fT.p.lerp(V(x*Math.cos(ry)+z*Math.sin(ry),f.y*(c.lift?1.1:1),-x*Math.sin(ry)+z*Math.cos(ry)),fz<.05?1:1-Math.exp(-dt*7))}
  if(g&&fz>.002){const D=cam.position.z,d=lp(D,D*fT.z,fz),p=fT.p,k=.128*d;cam.position.set(p.x*fz,lp(2,p.y+.55+.35*fT.z,fz),lp(D,p.z+d,fz));cam.lookAt(p.x*fz+(land?.218*d*fz+1.7*(1-fz):0),port?lp(-.75,p.y-k,fz):lp(.75,p.y,fz),p.z*fz)}}
 if(ph){cam.fov=port?34:30;cam.position.set(0,shot?1.15:1.15,port?(shot?7.7:7.9)/cam.aspect:9.2);cam.lookAt(0,shot?.35:.55,0)}
 cam.updateProjectionMatrix();""")
r("function frame(dt){","const fT={p:new T.Vector3(),z:1};function frame(dt){")
r("for(const f of showCar.fl)f.visible=false;draw(GS)}","for(const f of showCar.fl)f.visible=ph&&f.nz<0;draw(GS)}")
r("window.__g={cfg,","window.__g={go:(t,g)=>{tab=t;sub[t]=TABS[t][1].findIndex(q=>q[0]==g);setFoc();opts()},applyLook:v=>{applyLook(v);opts();setShow()},cfg,")
r("setTab:i=>{tab=i;opts()}","setTab:i=>{tab=i;setFoc();opts()}")
open(P,'w').write(s)
