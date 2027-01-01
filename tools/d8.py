# ===== pódio: piloto novo com macacão pintado e costurado, palco com telão, torcida dos lados e espumante =====
i=s.index("let pilG;function mkPilot(P,lead){");j=s.index(" // capacete do jogador\n",i)
s=s[:i]+r"""// macacão desenhado de frente e de costas, em metros; o relevo guarda costura, dobra de painel e bordado
function macacao(P,A,B){const S=1024/1.32,H0=Math.round(1.54*S),W0=2048,C=cv(W0,H0,()=>{}),Hh=cv(W0/2,H0/2|0,()=>{}),nm=(P.name||'PILOTO').toUpperCase().slice(0,12),lum=c=>new T.Color(c).getHSL({}).l,cl_='#f4f1ea',pr='#141519',ink=lum(A)>.55?'#141519':'#f4f1ea';
 const bump=(g,f)=>{const h=Hh.getContext('2d');h.save();h.setTransform(1,0,0,1,0,0);h.scale(.5,.5);f(h);h.restore()};
 for(const bk of[0,1]){const g=C.getContext('2d'),h=Hh.getContext('2d'),X=z=>bk?1024+(z+.66)*S:(.66-z)*S,Y=y=>(1.54-y)*S,both=f=>{for(const e of[1,-1])f(e)};
  for(const[q,k]of[[g,1],[h,.5]]){q.save();q.scale(k,k);q.beginPath();q.rect(bk*1024,0,1024,H0);q.clip();const rl=q===h,F=(c,b)=>rl?b:c;
   const poly=(pts,c,b,lw,ds)=>both(e=>{q.beginPath();pts.forEach(([z,y],i)=>i?q.lineTo(X(z*e),Y(y)):q.moveTo(X(z*e),Y(y)));if(lw){q.lineWidth=lw*S;q.lineJoin='round';q.lineCap=ds?'butt':'round';q.setLineDash(ds||[]);q.strokeStyle=F(c,b);q.stroke();q.setLineDash([])}else{q.closePath();q.fillStyle=F(c,b);q.fill()}});
   const cost=(pts,o=0)=>{poly(pts,'#00000055','#4a4a4a',.0052);poly(pts,'#ffffff66','#b0b0b0',.0022,[4,3.4])};
   q.fillStyle=F(A,'#808080');q.fillRect(bk*1024,0,1024,H0);
   if(!rl){for(let i=0;i<2600;i++){q.fillStyle=Math.random()<.5?'#0000000b':'#ffffff0b';q.fillRect(bk*1024+Math.random()*1024,Math.random()*H0,rnd(1,3),rnd(4,22))}}else for(let i=0;i<9000;i++){q.fillStyle=Math.random()<.5?'#7a7a7a':'#868686';q.fillRect(bk*1024+Math.random()*1024,Math.random()*H0,2,2)}
   // manga: faixa larga com vivo branco, do ombro ao punho
   const mg=[[.10,1.445],[.162,1.405],[.345,1.215],[.51,1.035]];poly(mg,cl_,'#8c8c8c',.066);poly(mg,B,'#8c8c8c',.052);
   // laterais do tronco e da perna
   poly([[.118,1.345],[.135,1.20],[.106,1.075],[.128,.93],[.150,.80],[.142,.49],[.140,.20],[.24,.20],[.24,.93],[.24,1.23]],cl_,'#8a8a8a');poly([[.126,1.33],[.143,1.20],[.114,1.075],[.136,.93],[.158,.80],[.150,.49],[.148,.20],[.24,.20],[.24,.93],[.24,1.22]],B,'#8a8a8a');cost([[.112,1.35],[.129,1.20],[.100,1.075],[.122,.93],[.144,.80],[.136,.49],[.134,.20]]);
   // ombreira escura
   poly([[0,1.395],[.09,1.385],[.175,1.345],[.235,1.35],[.12,1.47],[0,1.47]],pr,'#8c8c8c');poly([[0,1.392],[.09,1.382],[.172,1.342]],B,'#909090',.007);cost([[0,1.40],[.09,1.392],[.175,1.353]]);
   // joelheira e cotoveleira acolchoadas
   if(!bk){poly([[.048,.575],[.150,.575],[.146,.42],[.058,.42]],pr,'#8e8e8e');for(let y=.44;y<.57;y+=.022)cost([[.05,y],[.15,y]])}else{poly([[.30,1.285],[.375,1.215],[.35,1.165],[.27,1.235]],pr,'#8e8e8e')}
   // recortes e bolsos
   cost([[.02,.86],[.075,.93]]);cost([[.0,.875],[.006,.80],[.03,.62],[.05,.20]]);if(bk)cost([[.03,.905],[.115,.905],[.115,.90]]);
   // cinto
   poly([[0,1.026],[.2,1.026],[.2,.986],[0,.986]],pr,'#969696');cost([[0,1.020],[.2,1.020]]);cost([[0,.992],[.2,.992]]);if(!bk){poly([[0,1.021],[.024,1.021],[.024,.991],[0,.991]],'#c9ced4','#c8c8c8');poly([[0,1.013],[.016,1.013],[.016,.999],[0,.999]],'#5a5e64','#7a7a7a')}
   // zíper
   if(!bk){poly([[.017,1.44],[.017,1.03]],'#00000040','#5a5a5a',.004);poly([[0,1.45],[0,1.028]],'#1a1b1f','#5e5e5e',.013);poly([[0,1.45],[0,1.028]],'#c4c9ce','#b4b4b4',.0055,[2.2,2.2]);cost([[.022,1.44],[.022,1.03]])}
   // gola, punho, luva e bota
   poly([[0,1.476],[.1,1.476],[.1,1.432],[0,1.425]],B,'#929292');cost([[0,1.434],[.1,1.441]]);poly([[0,1.56],[.2,1.56],[.2,1.476],[0,1.476]],'#0c0c0e','#808080');
   {const d=[.7071,-.7071],p=(a,b)=>[.51+d[0]*a+d[0]*b,1.035+d[1]*a+d[0]*b];const L=(a0,a1,c,b)=>poly([p(a0,.12),p(a1,.12),p(a1,-.12),p(a0,-.12)],c,b);L(-.078,.4,'#17181c','#808080');L(-.078,-.066,B,'#a0a0a0');L(-.040,-.016,'#2c2e34','#9a9a9a');L(-.012,.0,'#0e0f12','#707070');if(bk)for(const o of[-.026,-.008,.010,.028]){const a=p(.088,o);both(e=>{q.beginPath();q.arc(X(a[0]*e),Y(a[1]),.0085*S,0,7);q.fillStyle=F(B,'#b8b8b8');q.fill()})}}
   poly([[0,.208],[.24,.208],[.24,0],[0,0]],'#15161a','#808080');poly([[0,.208],[.24,.208],[.24,.196],[0,.196]],B,'#989898');poly([[0,.026],[.24,.026],[.24,0],[0,0]],'#e9e6df','#707070');if(!bk)for(let y=.075;y<.185;y+=.017)poly([[.092,y],[.126,y+.004]],'#d8d5ce','#c4c4c4',.0055);
   q.restore()}
  // bordados: desenho pronto do bordado e o relevo dele
  const lg=(t,o,z,y,w,hh,rz=0)=>{const m=bordado(t,o);for(const[q,im,k]of[[g,m.map.image,1],[h,m.bumpMap.image,.5]]){q.save();q.scale(k,k);q.translate(X(z),Y(y));q.rotate(rz);if(q===h)q.globalAlpha=.8;q.drawImage(im,-w*S/2,-hh*S/2,w*S,hh*S);q.restore()}};
  const N_={h:120,bg:'#15161a',fg:'#ffffff',bd:B};
  if(!bk){lg('GROWSE MKT',{bg:cl_,fg:'#c4161c'},0,1.315,.232,.072);lg('GROWSE\nPNEUS',{w:320,h:200,bg:'#f3b400',fg:'#141518',bd:'#141518'},.062,1.235,.088,.055);lg('ESTÉTICA\nGROWSE',{w:320,h:200,bg:'#0d3b5e',fg:'#ffffff',bd:'#7fd0ff'},-.062,1.235,.088,.055);lg(nm,N_,.058,1.168,.098,.026);lg('GROWSE',{w:512,h:120,bg:cl_,fg:'#c4161c'},.092,.70,.10,.026,PI/2);lg('PNEUS',{w:512,h:120,bg:'#f3b400',fg:'#141518',bd:'#141518'},-.092,.70,.10,.026,-PI/2)}
  else{lg('GROWSE\nMKT',{w:512,h:320,bg:cl_,fg:'#c4161c'},0,1.265,.225,.14);lg(nm,N_,0,1.155,.21,.052);lg('GROWSE PNEUS',{w:640,h:120,bg:'#f3b400',fg:'#141518',bd:'#141518'},0,1.095,.17,.032)}
  for(const e of[1,-1]){const a=(bk?1:-1)*e*PI/4*1.02;lg('GROWSE',{w:420,h:120,bg:cl_,fg:'#c4161c'},e*.262,1.303,.105,.030,a);lg('GROWSE MKT',{w:560,h:120,bg:pr,fg:'#ffffff',bd:B},e*.425,1.128,.098,.022,a*.97)}}
 const t=tex(C),b=tex(Hh,false);t.anisotropy=b.anisotropy=8;return[t,b]}
let pilG;function mkPilot(P,lead){const G=new T.Group(),own=[];pilG=pilG||net3(bodyF(EL,WR,HA,0),[-.2,-.02,-.66],[.22,1.54,.66],.0135,'piloto');let A=P.hm.a,B=P.hm.b;{const c=new T.Color(A).getHSL({});if(c.l<.09)A='#20222a'}
 const g=pilG.clone(),p=g.attributes.position,si=[],sw=[],ss=(a,b,x)=>{x=cl((x-a)/(b-a),0,1);return x*x*(3-2*x)};
 const S0=V(0,1.4,.158),d1=V(...EL).sub(S0).normalize(),E0=V(...EL),d2=V(...WR).sub(E0).normalize(),q=V(0,0,0);
 for(let i=0;i<p.count;i++){const s=p.getZ(i)<0?1:0;q.set(p.getX(i),p.getY(i),Math.abs(p.getZ(i)));const qa=[q.x,q.y,q.z],sg=[0,1.4,.158],u=q.clone().sub(S0).dot(d1),dA=cone(qa,sg,EL,0,0),dT=Math.hypot(Math.max(0,q.z-.10),Math.max(0,q.y-1.33)),near=Math.min(ss(.125,.066,Math.min(dA,cone(qa,EL,WR,0,0),cone(qa,WR,[.05,.90,.63],0,0))),q.y<1.30?ss(.150,.195,q.z+(1.30-q.y)*.10):1),w=near*ss(-.05,.105,u+(q.y-1.4)*.25),f=near*ss(-.05,.05,q.clone().sub(E0).dot(d2));si.push(0,1+s*2,2+s*2,0);sw.push(1-w,w*(1-f),w*f,0);if(q.y<.98&&w<.02){const n=sw.length-4,t=ss(.97,.8,q.y),k=ss(.55,.43,q.y);si[n]=0;si[n+1]=5+s;si[n+2]=7+s;sw[n]=1-t;sw[n+1]=t*(1-k);sw[n+2]=t*k}}
 g.setAttribute('skinIndex',new T.Uint16BufferAttribute(si,4));g.setAttribute('skinWeight',new T.Float32BufferAttribute(sw,4));
 const[tM,tB]=macacao(P,A,B),mt=new T.MeshStandardMaterial({roughness:.8,envMapIntensity:.55});own.push(tM,tB);mt.onBeforeCompile=s=>{s.uniforms.uM={value:tM};s.uniforms.uB={value:tB};s.vertexShader=s.vertexShader.replace('#include <common>','#include <common>\nvarying vec3 vR0,vN0;').replace('#include <begin_vertex>','#include <begin_vertex>\nvR0=position;vN0=normal;');s.fragmentShader=s.fragmentShader.replace('#include <common>','#include <common>\nvarying vec3 vR0,vN0;uniform sampler2D uM,uB;vec2 uF,uX,uY;').replace('#include <map_fragment>',`{float k=vN0.x>0.?-1.:1.;uF=vec2((k<0.?.25:.75)+k*vR0.z/2.64,vR0.y/1.54);vec2 c=vec2(vR0.z/2.64,vR0.y/1.54);uX=dFdx(c)*vec2(k,1.);uY=dFdy(c)*vec2(k,1.);diffuseColor.rgb*=textureGrad(uM,uF,uX,uY).rgb;}`).replace('#include <normal_fragment_maps>',`{float H=textureGrad(uB,uF,uX,uY).g;vec2 dH=vec2(textureGrad(uB,uF+uX,uX,uY).g-H,textureGrad(uB,uF+uY,uX,uY).g-H)*.0062;vec3 sX=dFdx(-vViewPosition),sY=dFdy(-vViewPosition),R1=cross(sY,normal),R2=cross(normal,sX);float dt=dot(sX,R1)*faceDirection;normal=normalize(abs(dt)*normal-sign(dt)*(dH.x*R1+dH.y*R2));}`)};mt.customProgramCacheKey=()=>'macacao';
 const m=new T.SkinnedMesh(g,mt),Bn=[0,1,2,3,4,5,6,7,8].map(()=>new T.Bone());own.push(mt,g);const arm=[];for(const s of[0,1]){const k=s?-1:1,a=Bn[5+s],e=Bn[7+s];a.position.set(0,.88,.09*k);e.position.set(0,.49-.88,0);a.add(e);Bn[0].add(a)}for(const s of[0,1]){const k=s?-1:1,a=Bn[1+s*2],e=Bn[2+s*2];a.position.set(0,1.4,.158*k);e.position.set(EL[0],EL[1]-1.4,(EL[2]-.158)*k);a.add(e);Bn[0].add(a);arm.push({a,e,s:k})}
 m.add(Bn[0]);m.bind(new T.Skeleton(Bn));m.frustumCulled=false;m.castShadow=m.receiveShadow=true;G.add(m);const bk=std('#17181c',.6);
 // garrafa na mão de quem ficou em 2º e 3º
 if(lead>1){const s=lead==2?1:-1,h=arm.find(a=>a.s==s),bt=new T.Group(),gm=own[own.push(new T.MeshStandardMaterial({color:'#0f3a1c',roughness:.12,metalness:.1,envMapIntensity:1.8}))-1],pf=[[0,0],[.041,0],[.043,.01],[.043,.16],[.036,.20],[.017,.245],[.0145,.30],[.017,.305],[.017,.32],[0,.32]];const l=mesh(new T.LatheGeometry(pf.map(a=>new T.Vector2(...a)),24),gm,0,0,0,bt);own.push(l.geometry);mesh(new T.CylinderGeometry(.0438,.0438,.075,24,1,true),std('#f3e9cf',.6),0,.085,0,bt);mesh(new T.CylinderGeometry(.0185,.019,.075,16),std('#d8a52c',.3,.8),0,.285,0,bt);bt.position.set(.075,-.245,.222*s);bt.rotation.x=s*2.25;h.e.add(bt);G.bt=bt}
"""+s[j:]
# --- pose: braço sobe menos, sem torcer o ombro
r("const hi=L==1?1.98:(L==2?A.s>0:A.s<0)?1.78+b*.16:-.36;","const hi=L==1?1.86:(L==2?A.s>0:A.s<0)?1.42+b*.16:-.46;")
r("A.e.rotation.x=-A.s*(L==1?.72:hi>1?.12+b*.18:.12)*e}","A.e.rotation.x=-A.s*(L==1?.80:hi>1?.42+b*.16:.10)*e}")
# --- palco
r("{const c=mesh(new T.PlaneGeometry(5.2,9.6),red,-1.6,.012,0,G);c.rotation.x=-PI/2;c.receiveShadow=true}","""{const c=mesh(new T.PlaneGeometry(6.6,3.4),red,-5.3,.014,0,G);c.rotation.x=-PI/2;c.receiveShadow=true;const pt=std('#08080a',.5,.1),b=mesh(box(4.4,.34,8.6),pt,.2,.17,0,G);b.receiveShadow=true;const t=mesh(new T.PlaneGeometry(4.3,8.5),red,.2,.345,0,G);t.rotation.x=-PI/2;t.receiveShadow=true;for(const y of[.05,.30])mesh(box(.02,.035,8.6),new T.MeshBasicMaterial({color:new T.Color('#fff2d8').multiplyScalar(TRK==1?1.4:2.6)}),-2.01,y,0,G);mesh(box(.5,.17,3),pt,-2.25,.085,0,G)}""")
r("b=mesh(box(1.15,h,1.24),wd,0,h/2,Z_[i],G)","b=mesh(box(1.15,h,1.24),wd,0,h/2+.34,Z_[i],G)");r("-.578,h/2,Z_[i],G);f.rotation.y=-PI/2;","-.578,h/2+.34,Z_[i],G);f.rotation.y=-PI/2;")
r("q.y0=H_[i]+.002;","q.y0=H_[i]+.342;")
i=s.index(" {const N=ADS.length,t=tex(cv(2048,1024,(g,w,h)=>{g.fillStyle='#101116'");j=s.index(" const tp=rk.filter(p=>!p.s.dead||rk.length<4)",i)
s=s[:i]+""" // telão, treliça e refletores
 {const N=ADS.length,t=tex(cv(2048,1024,(g,w,h)=>{const q=g.createLinearGradient(0,0,0,h);q.addColorStop(0,'#0b0c11');q.addColorStop(1,'#1a1b22');g.fillStyle=q;g.fillRect(0,0,w,h);for(let y=0;y<4;y++)for(let x=-1;x<6;x++){const X_=x*400+(y&1?200:0)+22,Y=250+y*196;adDraw(g,X_,Y,356,156,ad((x+y*2+8)%N))}g.fillStyle='#c4161c';g.fillRect(0,0,w,214);g.fillStyle='#fff';g.font='900 180px '+FNT;g.textAlign='center';g.textBaseline='middle';g.fillText('ARRANCADA GROWSE',w/2,116,w-120)})),f=mesh(new T.PlaneGeometry(9.6,4.8),new T.MeshBasicMaterial({map:t,color:new T.Color().setScalar(TRK==1?.62:.8)}),2.0,2.86,0,G);f.rotation.y=-PI/2;mesh(box(.2,5,9.8),std('#15161a',.6,.3),2.12,2.84,0,G).castShadow=true;fr.push(()=>t.dispose());
  const st=std('#b9bec4',.35,.8),tb=(x0,y0,z0,x1,y1,z1,k=.03)=>{const a=V(x0,y0,z0),d=V(x1,y1,z1).sub(a),l=d.length(),m=mesh(new T.CylinderGeometry(k,k,l,6),st,0,0,0,G);m.position.copy(a).addScaledVector(d,.5);m.quaternion.setFromUnitVectors(V(0,1,0),d.normalize())};
  for(const s of[1,-1]){for(const o of[-.17,.17])for(const u of[-.17,.17])tb(1.5+o,0,s*5.2+u,1.5+o,5.9,s*5.2+u);for(let y=.2;y<5.7;y+=.42){tb(1.33,y,s*5.2-.17,1.33,y+.42,s*5.2+.17,.014);tb(1.33,y,s*5.2-.17,1.67,y+.42,s*5.2-.17,.014)}}for(const o of[-.17,.17])for(const u of[5.55,5.9])tb(1.5+o,u,-5.4,1.5+o,u,5.4);for(let z=-5.2;z<5.2;z+=.42)tb(1.33,5.55,z,1.33,5.9,z+.42,.014);
  const cn=new T.MeshBasicMaterial({map:glowT,transparent:true,opacity:.13,blending:T.AdditiveBlending,depthWrite:false,color:'#ffe9c4',...DS}),lm=new T.MeshBasicMaterial({color:new T.Color('#fff4dc').multiplyScalar(TRK==1?2:5)});for(const z of[-4.2,-2.5,-.8,.8,2.5,4.2]){const c=mesh(new T.CylinderGeometry(.12,.15,.26,14),std('#1a1b20',.5,.4),1.2,5.45,z,G);c.rotation.z=-.7;const d=mesh(new T.CircleGeometry(.11,16),lm,1.11,5.34,z,G);d.rotation.y=-PI/2;d.rotation.x=0}
  if(TRK!=1)for(const z of[-3.4,0,3.4]){const q=mesh(new T.PlaneGeometry(2.6,5.4),cn,.2,2.9,z,G);q.rotation.y=-PI/2;q.layers.set(1);q.renderOrder=5}}
"""+s[j:]
r("p.car.position.set(X-.6-i*.2,0,[4.6,-4.6,99][i])","p.car.position.set(X-4.7-i*.3,0,[4.55,-4.55,99][i])")
r("p.car.rotation.y=PI+[-.42,.42,0][i]","p.car.rotation.y=PI+[-.5,.5,0][i]")
# --- câmera e espumante
r("c=[X-lp(13,7.6,k),lp(3.4,1.9,k),lp(-5,-1.2,k)];l=[X,pt?1.0:1.25,0];f=pt?70:46}","c=[X-lp(15,8.6,k),lp(4.2,1.7,k),lp(-4.4,-1.0,k)];l=[X,pt?1.5:lp(1.5,2.05,k),0];f=pt?66:46}")
r("c=[X-lp(2.5,2.0,k)*w1,g.y0+lp(1.15,1.62,k),g.position.z+lp(-.55,.35,k)];l=[X,g.y0+lp(1.18,1.42,k)-(pt?.18:.1)+(i==0&&!pt?.08:0),g.position.z];f=pt?54:36}","c=[X-lp(2.7,2.15,k)*w1,g.y0+lp(1.02,1.50,k),g.position.z+lp(-.75,.45,k)];l=[X,g.y0+lp(1.12,1.40,k)-(pt?.18:.06)+(i==0&&!pt?.06:0),g.position.z];f=pt?54:36}")
r("c=[X-Math.cos(a)*7.4,1.9,Math.sin(a)*7.4];l=[X,pt?.85:1.05,0];f=pt?72:44;","c=[X-Math.cos(a)*7.6,1.75+.25*Math.sin(k*.21),Math.sin(a)*7.6];l=[X,pt?1.35:1.95,0];f=pt?70:44;if(k>.2&&k<7&&!calm)for(const g of r.pil)if(g.bt&&Math.random()<.75){g.updateMatrixWorld(true);const o=g.bt.localToWorld(V(0,.33,0)),d=g.bt.localToWorld(V(0,1.33,0)).sub(o);for(let i=0;i<2;i++)puff(o.x,o.y,o.z,d.x*5+rnd(-.5,.5)-.6,d.y*4+rnd(1,2.4),d.z*3+rnd(-.5,.5),rnd(.5,.9),.10,rnd(.5,1.1),'#fff6e2',0,.75)}")

r("red=std('#8e0f14',.85)","red=std('#4d0508',.9)")
r(" for(const P of r.pl){const p=P.s,i=r.pl.indexOf(P);\n"," for(const P of r.pl){if(r.pd)break;const p=P.s,i=r.pl.indexOf(P);\n")
r("body.tv.cor:not(.mv) #tvx{","body.tv.cor #tvx{bottom:auto;top:2.4vmin}body.tv.cor:not(.mv) #tvx{")
r("W.ar.f.color.setScalar([.5,1,.42][t])","W.ar.f.color.setScalar([.42,.74,.36][t])")

r("setInterval(()=>{if(mode!='tvl'||!tm.tv)return;xTx();","setInterval(()=>{if(!tm.tv||!tm.rm)return;xTx();if(mode!='tvl')return;")
# --- turma: botão de nitro que sumia na sala online, diferença de tempo e vácuo na tela
r("$('bNos').disabled=false;$('bNos').nl=null}","$('bNos').hidden=false;$('bNos').disabled=false;$('bNos').nl=null}")
r("const t=fx(p.et+P.rt)+' s';E.tm.textContent=t}","const ld=rk[0],gp=ps>1&&!p.fin&&p.v>12&&ld.s.x>p.x?' · +'+fx((ld.s.x-p.x)/p.v):'',t=fx(p.et+P.rt)+' s'+gp;if(E.tm.textContent!=t)E.tm.textContent=t}")
r("const m=P.mt>0?P.msg:p.dead?'Motor explodiu':'';if(E.mg.textContent!=m){E.mg.textContent=m;E.mg.style.color=P.mc||'#fff'}","const vc=!(P.mt>0)&&p.dr>.4&&!p.fin,m=P.mt>0?P.msg:p.dead?'Motor explodiu':vc?'Vácuo':'';if(E.mg.textContent!=m){E.mg.textContent=m;E.mg.style.color=vc?'#7cc4ff':P.mc||'#fff'}")
r("const t=rk+'º de '+r.n;if(e.textContent!=t){e.textContent=t;e.style.background=rk==1?'#1f9d4dcc':'#c42a12cc'}","const vc=p.dr>.4&&!p.fin,t=rk+'º de '+r.n+(vc?' · vácuo':'');if(e.textContent!=t){e.textContent=t;e.style.background=rk==1?'#1f9d4dcc':vc?'#1d5fd0dd':'#c42a12cc'}")
r("$('tSm').onclick=()=>{","$('tRd').addEventListener('click',()=>{if(IOS)giro()});$('tSm').onclick=()=>{")
