# ===== 01/01: símbolo da Growse em todos os carros, cabine nova do Crimson, couro com grão e costura =====
# índice grande vem em duas metades
r("D=u16(a.i,a.m),N=","D=u16(a.i,a.G?a.m*2:a.m),N=")
i=s.index("function unMD(a,sc");j=s.index("{let p=0;for(let i=0;i<a.m;i++){const d=D[i];",i)
s=s[:j]+"if(a.G)for(let i=0;i<a.m;i++)I[i]=D[i]|D[i+a.m]<<16;else "+s[j:]
r("I=new (n*w>65535?Uint32Array:Uint16Array)(a.m*w)","I=new (n*w>65535?Uint32Array:Uint16Array)(a.m*w)")
# desenho do símbolo para telas, rodas e placas
r("function adDraw(g,x,y,w,h,a,sl=1){","""// símbolo da Growse: G com a seta roxa, centro em x,y e altura h
function marcaG(g,x,y,h,c='#fff',s='#6a2cf0'){const k=h/480;g.save();g.translate(x-350*k,y-350*k);g.scale(k,k);g.fillStyle=c;g.beginPath();g.arc(330,350,232,-PI/2,-PI*1.382,true);g.lineTo(320,487);g.arc(330,350,136,-PI*1.47,-PI/2);g.lineTo(515,213);g.lineTo(608,118);g.closePath();g.fill();const p=P=>{g.beginPath();P.forEach((q,i)=>i?g.lineTo(q[0],q[1]):g.moveTo(q[0],q[1]));g.closePath();g.fill()};p([[425,318],[594,318],[594,465],[494,571],[481,520],[478,415],[335,415]]);g.fillStyle=s;p([[406,421],[472,421],[477,470],[370,586],[258,586]]);g.restore()}
function adDraw(g,x,y,w,h,a,sl=1){""")
# rodas
r(" if(k.wh!=12)cy(.022,.024,.05,k.wh==4?M.chr:M.blk,h*.62+.01);"," if(k.wh!=12){cy(.0265,.0285,.05,M.blk,h*.62+.01);const q=mesh(new T.CircleGeometry(.0255,28),GM(),0,0,h*.62+.0356,g);q.geometry.keep=1}")
r("const TWC={};function mkWheel(","let GM_=null;function GM(){if(!GM_){const t=tex(cv(128,128,g=>{g.fillStyle='#0a0a0c';g.fillRect(0,0,128,128);marcaG(g,64,64,82,'#eceef2')}));t.anisotropy=8;GM_=new T.MeshStandardMaterial({map:t,roughness:.3,metalness:.2,envMapIntensity:.8,...DS});GM_.keep=1}return GM_}\nconst TWC={};function mkWheel(")
# placa
r("g.fillStyle='#111';g.font=\"800 58px 'Saira Condensed',sans-serif\";g.fillText((k.pl||'GROWSE').slice(0,8),w/2,72,236)","marcaG(g,24,51,36,'#17181c');g.fillStyle='#111';g.font=\"800 58px 'Saira Condensed',sans-serif\";g.fillText((k.pl||'GROWSE').slice(0,8),w/2+22,72,186)")
# telas do carro
r("g.fillText('GROWSE',26,36);","g.fillText('GROWSE',52,36);marcaG(g,32,34,26);")
i=s.index("g.fillStyle='#0a0c10';g.fillRect(520,0,504,h);");j=s.index("t.needsUpdate=true}};o.des(",i)
s=s[:i]+"""{const q=g.createLinearGradient(520,0,1024,h);q.addColorStop(0,'#07070c');q.addColorStop(.6,'#0e0a22');q.addColorStop(1,'#1c0f4a');g.fillStyle=q;g.fillRect(520,0,504,h);g.strokeStyle='#6a2cf0';g.lineWidth=3;for(let n=0;n<3;n++){g.globalAlpha=.6-.18*n;g.beginPath();for(let x=520;x<=1024;x+=8)g.lineTo(x,196-n*12+Math.sin(x/70+n*.8)*(14+n*6)-(x-520)*.10);g.stroke()}g.globalAlpha=1;marcaG(g,640,104,112);g.fillStyle='#fff';g.textAlign='left';g.font='800 64px '+FNT;g.fillText('GROWSE',716,108);g.fillStyle='#ffffff14';for(let i=0;i<4;i++)g.fillRect(540+i*118,222,108,54);g.fillStyle='#dfe4ec';g.font='800 24px '+FNT;g.textAlign='center';['Mapa','Som','Clima','Modo'].forEach((q,i)=>g.fillText(q,594+i*118,250))}"""+s[j:]
# propagandas da própria Growse levam o símbolo
r("g.fillStyle=a.fundo;g.fillRect(x,y,w,h);if(a.img)","g.fillStyle=a.fundo;g.fillRect(x,y,w,h);if(!a.img&&/^GROWSE/.test(a.nome)&&w/h>2.3){marcaG(g,x+h*.56,y+h*.5,h*.62,a.texto,/^#c4/i.test(a.fundo)?'#3a0f9c':'#6a2cf0');x+=h*.78;w-=h*.78}if(a.img)")
# símbolo na frente dos outros carros
r(" if(c.pop)popFace(c,k,B,ms,solid,O,own);"," if(!hero){const y=(c.pf||.36)+.17,h=hit([...solid,ms.inB,ms.grille,ms.head].filter(Boolean),V(3.6,y,0),V(-1,0,0));if(h){const h2=hit([...solid,ms.inB,ms.grille,ms.head].filter(Boolean),V(3.6,y+.05,0),V(-1,0,0)),dx=h2?Math.max(0,h.point.x-h2.point.x):0,n={y:dx/Math.hypot(dx,.05)},q=mesh(new T.PlaneGeometry(.10,.10),GD(),h.point.x+.012,y+.012,0,B);q.rotation.order='YXZ';q.rotation.y=PI/2;q.rotation.x=-Math.asin(cl(n.y,-.75,.75));q.renderOrder=1}}\n if(c.pop)popFace(c,k,B,ms,solid,O,own);")
r("let GM_=null;function GM(){","let GD_=null;function GD(){if(!GD_){const t=tex(cv(128,128,g=>marcaG(g,64,64,118,'#e9ebef')));t.anisotropy=8;GD_=new T.MeshStandardMaterial({map:t,transparent:true,roughness:.25,metalness:.55,envMapIntensity:1.1,polygonOffset:true,polygonOffsetFactor:-2,...DS});GD_.keep=1}return GD_}\nlet GM_=null;function GM(){")
# telão do pódio
r("g.fillText('ARRANCADA GROWSE',w/2,116,w-120)","g.fillText('ARRANCADA GROWSE',w/2+80,116,w-320);marcaG(g,130,108,168,'#fff','#2a0b78')")
# couro com grão dentro do carro
r("ui.customProgramCacheKey=ub.customProgramCacheKey;ui.color=new T.Color(1.9,1.9,1.9);ui.envMapIntensity=1.25;","""const gt_=couroT();ui.onBeforeCompile=s=>{ub.onBeforeCompile(s);s.uniforms.uGr={value:gt_};s.vertexShader='varying vec3 vOb,vNo;\\n'+s.vertexShader.replace('#include <begin_vertex>','#include <begin_vertex>\\nvOb=position;vNo=normal;');s.fragmentShader='varying vec3 vOb,vNo;uniform sampler2D uGr;\\n'+s.fragmentShader.replace('#include <normal_fragment_maps>',`#include <normal_fragment_maps>
 if(vRm.x>.56&&vRm.x<.70){vec3 a=abs(vNo);vec2 q=(a.x>a.y&&a.x>a.z?vOb.zy:a.y>a.z?vOb.xz:vOb.xy)*20.,dx=dFdx(q),dy=dFdy(q);float H=textureGrad(uGr,q,dx,dy).g;vec2 dH=vec2(textureGrad(uGr,q+dx,dx,dy).g-H,textureGrad(uGr,q+dy,dx,dy).g-H)*.0016;vec3 sX=dFdx(-vViewPosition),sY=dFdy(-vViewPosition),R1=cross(sY,normal),R2=cross(normal,sX);float dt=dot(sX,R1)*faceDirection;normal=normalize(abs(dt)*normal-sign(dt)*(dH.x*R1+dH.y*R2));}`)};ui.customProgramCacheKey=()=>'uberI';ui.color=new T.Color(1.9,1.9,1.9);ui.envMapIntensity=1.25;""")
r("let GD_=null;function GD(){","""function couroT(){const N=128,P=[];let sd=5;const R=()=>(sd=sd*16807%2147483647)/2147483647;for(let j=0;j<13;j++)for(let i=0;i<13;i++)P.push([(i+.15+R()*.7)/13*N,(j+.15+R()*.7)/13*N]);const t=tex(cv(N,N,g=>{const d=g.createImageData(N,N);for(let y=0;y<N;y++)for(let x=0;x<N;x++){let a=1e9,b=1e9;for(const p of P){let u=Math.abs(p[0]-x),v=Math.abs(p[1]-y);u=Math.min(u,N-u);v=Math.min(v,N-v);const q=u*u+v*v;if(q<a){b=a;a=q}else if(q<b)b=q}const h=Math.min(1,(Math.sqrt(b)-Math.sqrt(a))/3.2),k=(y*N+x)*4;d.data[k]=d.data[k+1]=d.data[k+2]=90+h*150;d.data[k+3]=255}g.putImageData(d,0,0)}),false);t.wrapS=t.wrapT=T.RepeatWrapping;t.anisotropy=4;return t}
let GD_=null;function GD(){""")
r("window.__g={get LEN()","window.__g={nivel,get LEN()")

# letreiro da garagem com o símbolo
r("g.fillText('GROWSE MKT',w/2,h/2+10,w-150)}g.shadowBlur=0;","g.fillText('GROWSE MKT',w/2+105,h/2+10,w-330);marcaG(g,130,h/2,190,'#ff3a1c','#7a3cff')}g.shadowBlur=0;marcaG(g,130,h/2,184,'#ffe9df','#a98bff');")
r("g.fillText('GROWSE MKT',w/2,h/2+10,w-158)","g.fillText('GROWSE MKT',w/2+105,h/2+10,w-338)")
