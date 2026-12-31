# ===== 31/12: TV que sai, avisa e se ajusta ao computador; sala sem TV; prévia manda para o site =====
SITE='galvaojean.github.io/arrancada-growse'
# --- telas
r('<button id="tOut">Sair</button></div></section>','''<button id="tSm" hidden>Correr sem a TV</button><button id="tOut">Sair</button></div></section>''')
r('<label for="tNm">Seu nome</label>','''<div id="tWb" hidden><a class="go" id="tWa" href="https://'''+SITE+'''/" target="_blank" rel="noopener">Abrir o jogo no site</a><b>'''+SITE+'''</b></div><label for="tNm">Seu nome</label>''')
r('<div id="tvE" aria-live="polite"></div>','''<div id="tvE" aria-live="polite"></div><div id="tvx"><button id="xFs">Tela cheia</button><button id="xSa">Sair</button></div>''')
r("e toque em Jogar em turma</span></div>","e toque em Jogar em turma</span><small id=\"tvZ\" role=\"status\"></small></div>")
r("#gHr button{","""#tvx{display:none;position:fixed;right:2.2vw;bottom:2.4vmin;z-index:9;gap:10px}body.tv #tvx{display:flex}#tvx button{background:#16171bd9;border:1px solid #ffffff55;color:#fff;font-size:max(17px,2.3vmin);font-weight:700;padding:.5em 1.1em;min-height:44px}#tvx button:focus-visible,#tvx button:hover{background:#fff;color:#111}body.tv.cor:not(.mv) #tvx{opacity:0;pointer-events:none}body.tv:not(.mv){cursor:none}#tvZ{font-size:2.1vmin;font-weight:600;color:#9fe0b4;line-height:1.3}#tvZ.ruim{color:#ffc44d}
#tInv{text-align:center!important;align-content:center}#tur button:disabled{opacity:.4}#tCar,#tOut,#tSm{background:#3a2d31}#tWb{display:grid;gap:10px;text-align:center}#tWb[hidden]{display:none}#tWb a{display:grid;place-items:center;text-decoration:none;border-radius:8px}#tWb b{font-size:19px;overflow-wrap:anywhere;user-select:all;-webkit-user-select:all}#gHr button{""")
# --- prévia (claude.ai): a conexão entre aparelhos é bloqueada, então manda para o site
r("function turma(){mode='tur';race=null;show('tur');setShow();","function turma(){mode='tur';race=null;show('tur');setShow();if(!window.PUB){$('tHd').textContent='Jogue no site';$('tMsg').textContent='Aqui é só a prévia, e ela não conecta aparelhos. Abra o endereço abaixo na TV, no computador e em todos os celulares.';$('tWb').hidden=false;for(const e of['tIn','tOn','tNm','tSm'])$(e).hidden=true;document.querySelector('#tur label').hidden=true;return}")
r("$('bDuo').onclick=duo;","$('bDuo').onclick=()=>window.PUB?duo():turma();")
# --- sala sem TV
r("$('tPl').innerHTML=tm.ps.map(","{const s=h?0:Date.now()-(tm.nh=tm.nh||Date.now());if(h)tm.nh=0;const v=!h&&s>7000;$('tSm').hidden=!v;$('tSm').textContent=tm.ps.length>1?'Correr sem a TV':'Abrir a sala sem TV';if(v)$('tMsg').textContent='A TV não apareceu. Nela, abra "+SITE+", digite '+tm.code+' e toque em Esta tela é a TV.'}\n $('tPl').innerHTML=tm.ps.map(")
r("$('tOut').onclick=()=>tm.rm?tmLeave():home();","""$('tOut').onclick=()=>tm.rm?tmLeave():home();
$('tSm').onclick=()=>{if(!tm.rm||tm.hp)return;tm.host=1;tm.tv=0;tm.st='lobby';tm.go=0;tm.lastGo=0;tm.nh=0;tm.rm.mesh&&tm.rm.mesh(1);tmPub();tmUI()};
setInterval(()=>{if(mode=='tur'&&tm.rm&&!tm.host&&!tm.hp)tmUI()},1000);""")
r("const h=ot.filter(p=>p.presence.h).sort((a,b)=>(a.presence.j||0)-(b.presence.j||0))[0];tm.hp=h?h.presence:null;tm.hid=h?h.peer:'';if(h)tm.seenH=now}else for(const p of ot)if(!tm.tv&&p.presence.h&&(p.presence.j||0)<tm.j&&!p.presence.tv){tm.host=0;break}",
  "const h=ot.filter(p=>p.presence.h).sort((a,b)=>(b.presence.tv?1:0)-(a.presence.tv?1:0)||(a.presence.j||0)-(b.presence.j||0))[0];tm.hp=h?h.presence:null;tm.hid=h?h.peer:'';if(h){tm.seenH=now;if(!h.presence.tv&&tm.rm.mesh&&!tm.rm.ms){tm.rm.ms=1;tm.rm.mesh(0)}}}else for(const p of ot)if(!tm.tv&&tm.st=='lobby'&&p.presence.h&&(p.presence.tv||(p.presence.j||0)<tm.j)){tm.host=0;tm.rm.presence({h:null,st:null,go:null}).catch(()=>{});break}")
r("$('tTv').onclick=()=>{audio();tmJoin(newRoom(),{tv:1,host:1})}","$('tTv').onclick=()=>{audio();const c=$('tCd').value.replace(/[^a-z0-9]/gi,'');tmJoin(c.length>3?c:newRoom(),{tv:1,host:1})}")
r("if(Date.now()-(tm.seenH||0)>6000)$('cSt').textContent='Sem sinal da TV. Reconectando…';","if(Date.now()-(tm.seenH||0)>6000){$('cSt').textContent='Sem sinal da TV. Reconectando…';if(Date.now()-tm.seenH>16000){tm.rd=0;tmPub();tmLobby();return}}")
# --- TV: sair, tela cheia, estado da conexão, recarregar volta para a mesma sala
r("function tvEmo(p){","""const naUrl=c=>{if(window.PUB)try{history.replaceState(null,'',location.pathname+(c?'?tv='+c:''))}catch(e){}};
let xT=0,xA=0;const xOn=()=>{document.body.classList.add('mv');clearTimeout(xT);xT=setTimeout(()=>document.body.classList.remove('mv'),3500)},xTx=()=>{const l=mode=='tvl',t=!l?'Voltar para a sala':performance.now()-xA<3000?'Sair mesmo?':'Sair';if($('xSa').textContent!=t)$('xSa').textContent=t;document.body.classList.toggle('cor',!l);$('xFs').hidden=!!document.fullscreenElement||!document.documentElement.requestFullscreen};
for(const e of['pointermove','pointerdown','keydown'])addEventListener(e,()=>{if(tm.tv&&tm.rm){xOn();xTx();if(e!='pointermove')audio()}});
function xSai(){if(mode!='tvl'){tvLobby();xTx();return}if(tm.ps.length&&performance.now()-xA>3000){xA=performance.now();xTx();setTimeout(xTx,3100);return}naUrl('');tmLeave()}
$('xSa').onclick=xSai;$('xFs').onclick=()=>document.documentElement.requestFullscreen().catch(()=>{});document.addEventListener('fullscreenchange',xTx);
addEventListener('keydown',e=>{if(tm.tv&&tm.rm&&/^(Escape|GoBack|BrowserBack)$/.test(e.key)&&!e.repeat){e.preventDefault();xSai()}});
let zT=0;setInterval(()=>{if(mode!='tvl'||!tm.tv)return;xTx();zT++;const on=Object.values(window.__br||{}).some(v=>/^conectado/.test(v)),z=$('tvZ'),ru=SOFT||!on&&zT>12;z.className=ru?'ruim':'';z.textContent=!on?(zT>12?'Sem conexão. Confira a internet desta tela.':'Conectando…'):SOFT?'Vídeo lento: ligue a aceleração gráfica nas configurações do navegador.':tm.ps.length?'':'Pronta para receber os celulares'},1000);
function tvEmo(p){""")
r("qrDraw($('tvQ'),pubLink(),10);","xA=0;xTx();naUrl(tm.code);qrDraw($('tvQ'),pubLink(),10);")
r("loop();{const q=new URLSearchParams(location.search).get('turma');if(q){","loop();{const q=new URLSearchParams(location.search).get('turma'),tq=new URLSearchParams(location.search).get('tv');if(tq!=null&&window.PUB){document.body.classList.add('gde');turma();const go=()=>net.room?tmJoin(tq.length>3?tq:newRoom(),{tv:1,host:1}):setTimeout(go,200);go()}else if(q){")
# --- velocidade no computador e na TV: uma escada de qualidade em vez de imagem fixa em 1440p
r("function rtSize(){","""const SOFT=(()=>{try{const g=R.getContext(),x=g.getExtension('WEBGL_debug_renderer_info');return/swiftshader|basic render|llvmpipe|software/i.test(g.getParameter(x?x.UNMASKED_RENDERER_WEBGL:g.RENDERER)||'')}catch(e){return false}})();
// [reflexos, milhões de pontos, suavização das bordas]
const ESC=[[2,3.7,4],[2,2.1,4],[2,1.5,4],[1,1.5,4],[1,1.05,4],[1,.75,2],[1,.5,0],[1,.33,0]];let lv=-1,lvT=0,lvN=0,lvS=0,lvC=0,lvG=0,lvM=0,AA=4;
const grande=()=>!S.qy&&(innerWidth>1000&&innerHeight>560||document.body.classList.contains('tv'));
const lvK=()=>/^(mr|race)$/.test(mode)?'r'+(mr&&mr.tv?mr.pl.filter(p=>p.hu).length:1):'l';
function nivel(n,q){lv=Math.max(0,Math.min(ESC.length-1,n));const e=ESC[lv],a=innerWidth*innerHeight;Q=e[0];AA=e[2];PR=Math.min(Math.max(devicePixelRatio||1,1.34),Math.sqrt(e[1]*1e6/a));lvN=lvS=0;lvC=2;half=0;size();if(q){(S.lv=S.lv||{})[lvK()]=lv;save()}}
function regula(d){const k=lvK();if(k!=lvM){const v=S.lv&&S.lv[k],b=lvM;lvM=k;lvT=0;lvG=0;const n=v!=null?v:SOFT?7:k=='l'?(b?lv:1):Math.max(lv,k=='r1'?1:3);if(n!=lv)nivel(n)}
 if(lvC>0){lvC--;return}d=Math.min(d,900);lvN++;lvS+=d;if(lvS<700||lvN<8&&lvS<1200)return;const m=lvS/lvN;lvN=lvS=0;
 if(m>21&&lv<ESC.length-1){lvT=lv+1;lvG=0;nivel(lv+(m>70?4:m>42?2:1),1)}else if(m>21&&m<33){if(!half)half=31}else if(m<17.4&&k=='l'&&lv>lvT&&++lvG>6){lvG=0;nivel(lv-1,1)}else if(m>=17.4)lvG=0}
function rtSize(){""")
r("mk('main',w,h,{samples:4,stencilBuffer:true});","mk('main',w,h,{samples:grande()?AA:4,stencilBuffer:true});")
r("Q=2;PR=Math.max(Math.min(d,2),Math.sqrt(2560*1440/(innerWidth*innerHeight)));PR=Math.min(2,PR);top_=PR;slow=16;fc=0;size()}","slow=16;fc=0;lvM='';lv=-1;regula(16)}")
r("n=on&&!S.qy?2048:1024;","n=on&&!S.qy&&!SOFT&&!(S.lv&&S.lv.l>3)?2048:1024;")
r("if(d>200)return;\n","if(!S.qy&&grande()){regula(d);return}if(d>900)return;\n")
r("else{Q=2;PR=Math.min(d,1.9);top_=Math.min(d,2.5)}size();setUI()}","else if(grande()){lvM='';lv=-1;regula(16);setUI();return}else{Q=2;PR=Math.min(d,1.9);top_=Math.min(d,2.5)}size();setUI()}")
r("showCar=mkCar(k,p?{n:p.name.slice(0,12),h:p.hm}:undefined,1);","showCar=mkCar(k,p?{n:p.name.slice(0,12),h:p.hm}:undefined,lv<5?1:0);")
r("new T.WebGLRenderer({canvas:$('gl'),antialias:true,","new T.WebGLRenderer({canvas:$('gl'),antialias:!(innerWidth>1000&&innerHeight>560&&!S.qy),")
r("window.__g={GX,","window.__g={get lv(){return[lv,Q,+PR.toFixed(2),AA,half,SOFT]},get tm_(){return tm},GX,")
