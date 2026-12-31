# reflexo nítido das barras de luz da garagem na lataria
r("""  outgoingLight+=cl_*fr*${k.toFixed(2)};}
 #include <output_fragment>`)};""","""  outgoingLight+=cl_*fr*${k.toFixed(2)};}
 if(cOn<-.5){vec3 wn=inverseTransformDirection(geometryNormal,viewMatrix),wv=normalize(vCw-cameraPosition),rr=reflect(wv,wn);float fr=.055+.945*pow(1.-clamp(dot(-wv,wn),0.,1.),5.),cl_=0.;
  float ty=max(rr.y,.03),tt=(4.75-vCw.y)/ty;vec2 hp=vCw.xz+rr.xz*tt-vec2(0.,.4);float fw=.03+fwidth(hp.y)*.9,fx=.04+fwidth(hp.x)*.9,dz=abs(mod(hp.y+1.05,2.1)-1.05);
  float ln=(1.-smoothstep(.20-fw*.4,.20+fw,dz))*step(abs(hp.y),5.4)*(1.-smoothstep(4.6-fx,4.6+fx,abs(hp.x)));cl_+=ln*5.2*smoothstep(.03,.14,rr.y);
  cl_+=(1.-smoothstep(3.6,7.,abs(hp.x)))*(1.-smoothstep(3.,6.5,abs(hp.y)))*smoothstep(.05,.3,rr.y)*.35;
  float sx=rr.x>0.?1.:-1.,ts=(sx*11.9-vCw.x)/(abs(rr.x)<.001?.001*sx:rr.x);vec2 q=vCw.yz+rr.yz*ts;float zz=mod(q.y+5.+1.75,3.5)-1.75,fq=.06+fwidth(q.y)*.8;cl_+=(1.-smoothstep(fq*.5,fq*1.6,abs(zz)))*step(-6.,q.y)*step(q.y,7.)*smoothstep(.3,.5,q.x)*(1.-smoothstep(4.8,5.,q.x))*3.;
  if(rr.z>.02){float tz=(9.8-vCw.z)/rr.z;vec2 hw=vCw.xy+rr.xy*tz;float fy=.05+fwidth(hw.y);cl_+=(1.-smoothstep(5.5,7.,abs(hw.x)))*(smoothstep(1.5-fy,1.5+fy,hw.y)*(1.-smoothstep(2.1-fy,2.1+fy,hw.y))*4.2+smoothstep(2.1,2.6,hw.y)*(1.-smoothstep(3.2,4.4,hw.y))*.6);}
  outgoingLight+=vec3(.95,.975,1.)*cl_*fr*${k.toFixed(2)};}
 #include <output_fragment>`)};""")
r("function draw(sc){if(sc===W){","function draw(sc){if(sc===GS)CU.on.value=-1;else if(CU.on.value<0)CU.on.value=0;if(sc===W){")
i=s.index("{const L=[],R1=1.05,e=new Set()");j=s.index("GS.led=L}",i)+9
s=s[:i]+"for(let i=-2;i<3;i++)A(box(9.2,.045,.4),emi('#eef4ff',3.2),0,4.75,.4+i*2.1);"+s[j:]

r("for(let i=-2;i<3;i++)A(box(9.2,.045,.4)","A(box(12,.6,.05),emi('#eef4ff',2.6),0,1.8,9.9);for(let i=-2;i<3;i++)A(box(9.2,.045,.4)")
# torcida da arquibancada: gente de verdade fotografada num atlas, em vez de pinos
i=s.index("bd.push([X,y+.42,z+s*.12");j=s.index("}}",i)
s=s[:i]+"const k_=bd.length;bd.push([X,y+.2,z+s*.05,[.92+(k_*37%16)/100,.92+(k_*37%16)/100,1],0,new T.Color((k_*7+(k_>>4))%16/16+.01,.78+(k_*13%10)/28,(k_*29%64)/64)])"+s[j:]
r("inst(new T.CylinderGeometry(.2,.14,.62,7),std('#fff',.9),bd,1,330);inst(new T.SphereGeometry(.115,7,5),std('#fff',.7),hdz,1,330);","inst((()=>{const g=new T.PlaneGeometry(1.1,2.2);g.translate(0,1.02,0);return g})(),fansM(cg,parts3),bd,1,420);")
r("function mkSky(){","""function fansM(cg,parts3){const N=8,CW=112,CH_=224,rt=new T.WebGLRenderTarget(CW*N,CH_*2,{type:T.HalfFloatType,generateMipmaps:true,minFilter:T.LinearMipmapLinearFilter}),sc=new T.Scene(),cm=new T.OrthographicCamera(-.55,.55,2.12,-.08,.1,20);
 sc.add(new T.HemisphereLight('#dfe6f5','#7a6a55',.72));const d=new T.DirectionalLight('#ffd9ab',1.5);d.position.set(-3,4,3);sc.add(d);const SH=['#c4281a','#f2efe8','#22365f','#d8a02a','#1f5b43','#2b2c31','#7d2f86','#e4703a','#5c86b8','#e9e4da','#9c1f24','#3b6b8c'],PN=['#1d2430','#2b3a55','#26221f','#4a4238','#5b6a7d'],SK=['#8d5a3c','#c08a64','#e0b08c','#5e3a28'],HR=['#15100e','#2c1a10','#0e0c0c','#5a3a1e','#8a6a3a'];
 const PS=cg.map(parts3),oc=new T.Color(),oa=R.getClearAlpha(),ot=R.getRenderTarget();R.getClearColor(oc);R.setClearColor('#8a6a58',0);R.setRenderTarget(rt);R.clear();cm.position.set(0,0,8);cm.layers.enable(1);rt.scissorTest=true;
 for(let i=0;i<N*2;i++){const G=new T.Group();PS[i%5<3?1:0].forEach((g,p)=>G.add(new T.Mesh(g,new T.MeshStandardMaterial({color:[SH[(i*5+1)%12],PN[(i*3)%5],SK[(i*7+(i>>2))%4],HR[(i*3+1)%5]][p],roughness:p==2?.6:.88,...DS}))));G.rotation.y=-PI/2+((i*53)%11-5)*.16;if(i%3==1)G.scale.z=-1;sc.add(G);const x=(i%N)*CW,y=(i/N|0)*CH_;rt.viewport.set(x,y,CW,CH_);rt.scissor.set(x+1,y+1,CW-2,CH_-2);R.setRenderTarget(rt);R.render(sc,cm);sc.remove(G);G.children.forEach(m=>m.material.dispose())}
 rt.scissorTest=false;rt.viewport.set(0,0,CW*N,CH_*2);R.setRenderTarget(ot);R.setClearColor(oc,oa);rt.texture.anisotropy=4;
 const m=new T.MeshBasicMaterial({map:rt.texture,alphaTest:.45,side:T.DoubleSide});m.onBeforeCompile=q=>{q.uniforms.uT=CU.t;q.vertexShader='uniform float uT;\\n'+q.vertexShader.replace('#include <uv_vertex>','#include <uv_vertex>\\nfloat ci=floor(instanceColor.x*16.);vUv=vec2((mod(ci,8.)+uv.x)/8.,(floor(ci/8.)+uv.y)/2.);').replace('#include <color_vertex>','vColor=vec3(instanceColor.y);').replace('#include <project_vertex>','vec4 mvPosition=modelViewMatrix*instanceMatrix*vec4(0.,position.y,0.,1.);float jp=abs(sin(uT*(4.6+instanceColor.z*2.)+instanceColor.z*40.));mvPosition.xyz+=vec3(position.x,0.,0.);mvPosition.y+=jp*jp*.09*step(.35,fract(instanceColor.z*7.3));gl_Position=projectionMatrix*mvPosition;')};m.customProgramCacheKey=()=>'fans';return m}
function mkSky(){""")
r("function draw(sc){if(sc===GS)","function draw(sc){CU.t.value=performance.now()%6e5/1e3;if(sc===GS)")
# TV: desenha acima da resolução da tela e só baixa se o aparelho não aguentar
r("let top_=2;function setQ(){","let top_=2;function tvHQ(on){const k=W.key.shadow,n=on&&!S.qy?2048:1024;if(k.mapSize.x!=n){k.mapSize.set(n,n);if(k.map){k.map.dispose();k.map=null}}if(!on||S.qy)return setQ();const d=devicePixelRatio||1;Q=2;PR=Math.max(Math.min(d,2),Math.sqrt(2560*1440/(innerWidth*innerHeight)));PR=Math.min(2,PR);top_=PR;slow=16;fc=0;size()}function setQ(){")
r("if(slow>21.5){fc=0;good=0;if(PR>1.45)","if(slow>21.5){fc=0;good=0;if(document.body.classList.contains('tv')&&PR>1.05){top_=PR-.05;PR=Math.max(1,PR-.17)}else if(PR>1.45)")
r("else if(slow<17.6&&mode!='race'&&Q>1","else if(slow<17.6&&mode!='race'&&mode!='mr'&&Q>1")
r("document.body.classList.remove('tv');$('tvl')","if(document.body.classList.contains('tv')){document.body.classList.remove('tv');tvHQ(0)}$('tvl')")
r("document.body.classList.add('tv');show('');","if(!document.body.classList.contains('tv')){document.body.classList.add('tv');tvHQ(1)}show('');")
r(".st .cel .nm{top:auto;bottom:12vmin}",".st .cel .nm{top:auto;bottom:12vmin}.st .cel{left:calc(var(--i)*100%/var(--n))!important;top:0!important;width:calc(100%/var(--n))!important;height:100%!important}.st .cel .wp{width:auto;right:1.6vmin}")
# Fagulha: o molde de origem tem três bancos e volante no meio; troca pela cabine de dois lugares
r("for(const k of REAL)o[k]=bend(AS[k],f);return RG[c.id]=o}","for(const k of REAL)o[k]=bend(AS[k],f);const cut=(g,t)=>{const p=g.attributes.position,ix=g.index?g.index.array:Array.from({length:p.count},(_,i)=>i),q=[];for(let i=0;i<ix.length;i+=3){const a=ix[i],b=ix[i+1],d=ix[i+2],m=k=>(p[k](a)+p[k](b)+p[k](d))/3;if(!t(m('getX'),m('getY'),Math.abs(m('getZ'))))q.push(a,b,d)}const n=g.clone();n.setIndex(q);return n},it=interno({gw1:.66,dois:1,dr:.86,yb:.78,ride:.12,xs:.11,ys:.19,zs:.37,yc:.8,cowl:[1.2,.8]},[1,1,1]);const old=cut(o.inB,(x,y,z)=>x>-.55&&x<1.45&&z<.8),jn=(a,b)=>{const g=new T.BufferGeometry(),na=a.attributes.position.count;for(const k of['position','normal','color']){const v=[];for(const q of[a,b]){const t=q.attributes[k],n=q.attributes.position.count;for(let i=0;i<n;i++)t?v.push(t.getX(i),t.getY(i),t.getZ(i)):v.push(1,1,1)}g.setAttribute(k,new T.Float32BufferAttribute(v,3))}g.setIndex([...a.index.array,...Array.from(b.index.array,i=>i+na)]);return g};o.inB=jn(it.inB,old);o.inA=it.inA;o.dash=cut(o.dash,()=>1);return RG[c.id]=o}")
