# ===== 01/01 tarde: 1ª já engatada em todos os modos; o carro sai sozinho no verde com o acelerador pisado =====
r("if(p.g==0){const tg=gas?1.13:.14;","if(p.g==0){const tg=gas?.93:.14;")   # limitador de largada: parado, o motor não passa do ponto
r("const p=race.me;if(race.ph=='end'||p.dead||p.fin||p.cut>.03)return;if(p.g==0){if(race.t<race.green){if(race.green-race.t>1.2){say('Espere o verde','#ffcf5c');return}race.foul=1;race.rt=race.t-race.green;race.went=1;lights(-1);say('Queimou a largada','#ff8a70')}else{race.rt=race.t-race.green;race.went=1}}",
  "const p=race.me;if(race.ph=='end'||p.dead||p.fin||p.cut>.03)return;if(p.g==0){say(race.t<race.green?'A 1ª já está engatada':'Pise no Acelera','#ffcf5c');return}")
r("function doDown(){","function larga(go){const p=race.me;race.rt=go;race.went=1;const q=shift(p);if(q)shiftFx(p,q)}\nfunction doDown(){")
r(" const was=p.dead;{const n=Math.max(2,Math.ceil(dt/.009));for(let i=0;i<n;i++)step(p,dt/n,gas&&"," if(go>=0&&!p.g&&gas&&!p.dead&&!p.fin)larga(go);\n const was=p.dead;{const n=Math.max(2,Math.ceil(dt/.009));for(let i=0;i<n;i++)step(p,dt/n,gas&&")
r("if(!p.g){if(r.t<r.green){if(r.green-r.t>1.2){mrSay(P,'Espere o verde','#ffcf5c');return}P.foul=1;P.rt=r.t-r.green;mrSay(P,'Queimou a largada','#ff8a70')}else P.rt=r.t-r.green}let q=shift(p);",
  "if(!p.g&&!auto){mrSay(P,r.t<r.green?'A 1ª já está engatada':'Pise no Acelera','#ffcf5c');return}if(!p.g)P.rt=r.t-r.green;let q=shift(p);")
r("function mrUp(P){","function mrUp(P,auto){")
r("  if(P.loc)P.st=volV();dirige(","  if(!P.bot&&go>=0&&!p.g&&P.gas&&!p.dead&&!p.fin)mrUp(P,1);\n  if(P.loc)P.st=volV();dirige(")
# rivais reagem mais depressa, porque o jogador agora sai junto com a luz
r("rnd(...[[.45,.7],[.28,.45],[.17,.28]][o.diff])","rnd(...[[.26,.42],[.12,.24],[.03,.10]][o.diff])")
# textos
r("nx=p.g==0?'Engata 1ª':p.g>=p.s.n?'Última marcha':S.cl==1?(p.clu?'Solta no azul':'Embreagem '+(p.g+1)+'ª'):(p.g+1)+'ª marcha'","nx=p.g>=p.s.n?'Última marcha':S.cl==1&&p.g?(p.clu?'Solta no azul':'Embreagem '+(p.g+1)+'ª'):(p.g||1)+1+'ª marcha'")
r("ut=p.g==0?'Engata 1ª':p.g>=p.s.n?'Última':(p.g+1)+'ª'","ut=p.g>=p.s.n?'Última':(p.g||1)+1+'ª'",2)
r("z=p.g==0?(go>=0&&p.r>.58?'now':''):p.g<p.s.n?","z=p.g&&p.g<p.s.n?",2)
r("'Engata 1ª':t.g>=t.n?'Última':(t.g+1)+'ª'","'2ª':t.g>=t.n?'Última':(t.g+1)+'ª'")
r("z=t.g==0?(t.lk==4&&t.r>.58?'now':''):t.g<t.n?","z=t.g&&t.g<t.n?")
r("t.lk==4&&!t.g?'Vai! Engate a 1ª':t.ph==1?(t.lk?['','3','2','1'][t.lk]:'Segure o giro no verde')","t.lk==4&&!t.g?'Vai! Pise no Acelera':t.ph==1?(t.lk?['','3','2','Pise agora'][t.lk]:'1ª engatada. Pise na última luz amarela')")
r('<span id="cUt">Engata 1ª</span>','<span id="cUt">2ª</span>');r('<button id="bShift">Engata 1ª</button>','<button id="bShift">2ª marcha</button>')
r("'Segure Acelera até a faixa verde. Na luz verde, toque em '+(S.cl==2?'+.':'Engata 1ª.')","'1ª engatada. Pise na última luz amarela: o carro sai sozinho no verde.'")
r("g.fillText(p.dead?'×':p.g||'N',0,w*.012)","g.fillText(p.dead?'×':p.g||1,0,w*.012)")
r("row(['Reação',a.foul?'queimou':a.rt?fx(a.rt)+' s':'–',o.foul?'queimou':o.rt?fx(o.rt)+' s':'–']);","row(['Saída',a.rt?fx(Math.max(0,a.rt))+' s':'–',o.rt?fx(Math.max(0,o.rt))+' s':'–']);")
r("VER=9","VER=10")
# --- nitidez: a cena pode ser calculada menor, mas a tela final sai sempre na resolução da TV, com ampliação bicúbica e realce
r("function size(){const w=innerWidth,h=innerHeight;R.setPixelRatio(PR);","const saida=()=>{const a=innerWidth*innerHeight,d=devicePixelRatio||1,tv=innerWidth>1000&&!('ontouchstart'in window);return S.qy||SOFT||Q<1?PR:Math.max(PR,Math.min(d,tv?9:PR*1.45,Math.sqrt((lv>6?1.3:lv>5?2.1:8.3)*1e6/a)))};\nfunction size(){const w=innerWidth,h=innerHeight,PO=saida();R.setPixelRatio(PO);mFi.uniforms.up.value=PO>PR*1.04?1:0;")
r("const ESC=[[2,3.7,4],","const ESC=[[2,6.2,4],[2,3.7,4],")
r("v!=null?v:SOFT?7:k=='l'?(b?lv:innerWidth>1000?1:2):Math.max(lv,k=='r1'?1:3)","v!=null?v:SOFT?8:k=='l'?(b?lv:innerWidth>1000?1:3):Math.max(lv,k=='r1'?2:k=='r2'?3:4)")
r("S.lv&&S.lv.l>3)?2048","S.lv&&S.lv.l>4)?2048")
i=s.index("// [reflexos, milhões de pontos");s=s[:i]+"if(S.lq!=2){S.lq=2;delete S.lv;delete S.lf}\n"+s[i:]
# um engasgo isolado (carregando) não derruba a qualidade; corrida lisa tenta um nível acima na próxima
r("if(lvC>0){lvC--;return}d=Math.min(d,900);","if(lvC>0){lvC--;return}if(d>170&&lvH<5){lvH++;return}if(d<120)lvH=0;d=Math.min(d,900);")
r("const m=lvS/lvN;lvN=lvS=0;\n if(m>21&&lv<ESC.length-1){","const m=lvS/lvN;lvN=lvS=0;lvR.n++;if(m>18.4)lvR.s++;\n if(m>21&&lv<ESC.length-1){if(k!='l'){lvR.d=1;(S.lf=S.lf||{})[k]=[lv,5]}")
r("function regula(d){","let lvH=0,lvR={n:0,s:0,d:0};\nfunction sobe(){const k=lvM;if(S.qy||SOFT||!k||k=='l'||lv<1)return;const f=S.lf&&S.lf[k];if(f)f[1]--;if(!lvR.d&&lvR.n>7&&lvR.s<lvR.n*.12&&(!f||lv-1>f[0]||f[1]<=0)){(S.lv=S.lv||{})[k]=lv-1}lvR={n:0,s:0,d:0};save()}\nfunction regula(d){")
r("function podio(){const r=mr;if(!r||r.pd)return;r.pd=1;","function podio(){const r=mr;if(!r||r.pd)return;r.pd=1;sobe();")
r("function result(){const r=race,p=r.me;","function result(){sobe();const r=race,p=r.me;")
r("mk('ref',w*.4,h*.4,{stencilBuffer:true})","mk('ref',w*(lv<3?.5:.4),h*(lv<3?.5:.4),{stencilBuffer:true})")
r("px:{value:new T.Vector2(.001,.001)}},`uniform sampler2D t,b1,b2;uniform vec2 px;uniform float sp,ti,ex,nz,sa;uniform vec2 ce;","px:{value:new T.Vector2(.001,.001)},up:{value:0}},`uniform sampler2D t,b1,b2;uniform vec2 px;uniform float sp,ti,ex,nz,sa,up;uniform vec2 ce;\n vec3 bic(vec2 u){vec2 q=u/px-.5,f=fract(q),b=floor(q)+.5,w0=f*(-.5+f*(1.-.5*f)),w1=1.+f*f*(-2.5+1.5*f),w2=f*(.5+f*(2.-1.5*f)),w3=f*f*(-.5+.5*f),w=w1+w2,m=(b+w2/w)*px,l=(b-1.)*px,h=(b+2.)*px;float a=w.x*w0.y,d=w0.x*w.y,e=w.x*w.y,g=w3.x*w.y,k=w.x*w3.y;return max((min(texture2D(t,vec2(m.x,l.y)).rgb,vec3(9.))*a+min(texture2D(t,vec2(l.x,m.y)).rgb,vec3(9.))*d+min(texture2D(t,m).rgb,vec3(9.))*e+min(texture2D(t,vec2(h.x,m.y)).rgb,vec3(9.))*g+min(texture2D(t,vec2(m.x,h.y)).rgb,vec3(9.))*k)/(a+d+e+g+k),vec3(0.));}")
r("c/=8.;}else c=texture2D(t,v).rgb;","c/=8.;}else c=up>.5?bic(v):texture2D(t,v).rgb;")
r("smoothstep(.34,.98,r)*.075;","smoothstep(.42,1.02,r)*.055;")
r("*.25)*.75;c=mix(clamp(z,min(mn,c)*.92,max(mx,c)*1.08)","*.25)*(.75+up*.35);c=mix(clamp(z,min(mn,c)*.92,max(mx,c)*1.08)")
r("c/=8.;}else c=up>.5?bic(v):texture2D(t,v).rgb;","c/=8.;if(up>.5&&r<.5)c=mix(bic(v),c,smoothstep(.40,.5,r));}else c=up>.5?bic(v):texture2D(t,v).rgb;")
# imagem com mais contraste e menos névoa atrás do carro
r("c=mix(vec3(lu),c,.9*sa);","c=mix(vec3(lu),c,.97*sa);")
r("c=mix(c,c*c*(3.-2.*c),.22+(sa-1.)*1.3);","c=mix(c,c*c*(3.-2.*c),.29+(sa-1.)*1.3);")
r("Math.random()<dt*(10+p.v*.35))puff(","Math.random()<dt*(6+p.v*.2))puff(")
r("'#aeb6c2',0,cl(p.v/300,.05,.17))","'#aeb6c2',0,cl(p.v/480,.03,.09))")
