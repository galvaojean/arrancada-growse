// Salas do site público: sinalização por MQTT (servidores públicos em paralelo, um deles na porta 443) e ligação direta WebRTC entre os celulares.
// Só passam apelido, configuração do carro e posição na corrida.
(()=>{const BROKERS=window.__BROKERS||['wss://mqtt.eclipseprojects.io:443/mqtt','wss://broker.emqx.io:8084/mqtt','wss://broker.hivemq.com:8884/mqtt','wss://test.mosquitto.org:8081/mqtt'],ICE=[{urls:'stun:stun.l.google.com:19302'},{urls:'stun:stun.cloudflare.com:3478'},{urls:['turn:eu-0.turn.peerjs.com:3478','turn:us-0.turn.peerjs.com:3478'],username:'peerjs',credential:'peerjsp'}];
const rid=()=>Array.from(crypto.getRandomValues(new Uint8Array(8)),b=>b.toString(16).padStart(2,'0')).join('');
// Caminho extra na porta 443: o servidor de encontro do PeerJS, com duas vagas por sala. Só apresenta os celulares; a corrida vai pela ligação direta.
const PJ=window.__PJ||'wss://0.peerjs.com/peerjs';
function pjMeet(name,H){const base='growse-arrancada-'+name+'-';let ws,slot=0,hb,end=0,tok=rid(),pc=null,try_=0,wait=900;
 const ice=p=>new Promise(o=>{if(p.iceGatheringState=='complete')return o();const t=setTimeout(o,2500);p.onicegatheringstatechange=()=>{if(p.iceGatheringState=='complete'){clearTimeout(t);o()}}});
 const mk=()=>{if(pc)pc.close();pc=new RTCPeerConnection({iceServers:ICE});return pc};
 const send=(type,p)=>ws&&ws.readyState==1&&ws.send(JSON.stringify({type,dst:base+(slot^1),payload:{sdp:p.localDescription,type:'data',connectionId:'dc_'+tok,serialization:'json',reliable:false}}));
 const offer=async()=>{if(end||slot!=1||H.open()||!ws||ws.readyState!=1||Date.now()-try_<7500)return;try_=Date.now();try{const p=mk();H.wire(p.createDataChannel('g',{ordered:false,maxRetransmits:0}));await p.setLocalDescription(await p.createOffer());await ice(p);send('OFFER',p)}catch(e){}};
 const go=()=>{if(end)return;if(H.open()){setTimeout(go,3000);return}try{ws=new WebSocket(PJ+'?key=peerjs&id='+base+slot+'&token='+tok+'&version=1.5.4')}catch(e){return}
  ws.onmessage=async e=>{let m;try{m=JSON.parse(e.data)}catch(x){return}
   if(m.type=='OPEN'){wait=900;H.up();clearInterval(hb);hb=setInterval(()=>{if(ws.readyState==1){if(H.open()){ws.close();return}ws.send('{"type":"HEARTBEAT"}')}offer()},5000);offer()}
   else if(m.type=='ID-TAKEN'){slot^=1;tok=rid()}
   else if(m.src==base+(slot^1)&&m.payload&&m.payload.sdp)try{if(m.type=='OFFER'&&!H.open()){const p=mk();p.ondatachannel=v=>H.wire(v.channel);await p.setRemoteDescription(m.payload.sdp);await p.setLocalDescription(await p.createAnswer());await ice(p);send('ANSWER',p)}else if(m.type=='ANSWER'&&pc&&pc.signalingState=='have-local-offer')await pc.setRemoteDescription(m.payload.sdp)}catch(x){}};
  ws.onclose=()=>{clearInterval(hb);H.down();if(!end)setTimeout(go,wait=Math.min(8000,wait*1.4))};ws.onerror=()=>{}};
 go();return{end:()=>{end=1;clearInterval(hb);ws&&ws.close();pc&&pc.close()}}}
// Modo TV: a TV é o centro. Cada celular liga direto nela.
function pjStar(name,H,host){const base='growse-turma-'+name+'-',me=base+(host?'tv':'c'+rid()),tok=rid(),PC=new Map();let ws,hb,end=0,try_=0,wait=900;
 const ice=p=>new Promise(o=>{if(p.iceGatheringState=='complete')return o();const t=setTimeout(o,2500);p.onicegatheringstatechange=()=>{if(p.iceGatheringState=='complete'){clearTimeout(t);o()}}}),mk=k=>{const a=PC.get(k);if(a)a.close();const p=new RTCPeerConnection({iceServers:ICE});PC.set(k,p);return p},send=(type,p,dst)=>ws&&ws.readyState==1&&ws.send(JSON.stringify({type,dst,payload:{sdp:p.localDescription,type:'data',connectionId:'dc_'+tok,serialization:'json',reliable:false}}));
 const offer=async()=>{if(end||host||H.open()||!ws||ws.readyState!=1||Date.now()-try_<6000)return;try_=Date.now();try{const p=mk('tv');H.wire(p.createDataChannel('g',{ordered:false,maxRetransmits:0}));await p.setLocalDescription(await p.createOffer());await ice(p);send('OFFER',p,base+'tv')}catch(e){}};
 const go=()=>{if(end)return;if(!host&&H.open()){setTimeout(go,3000);return}try{ws=new WebSocket(PJ+'?key=peerjs&id='+me+'&token='+tok+'&version=1.5.4')}catch(e){return}
  ws.onmessage=async e=>{let m;try{m=JSON.parse(e.data)}catch(x){return}if(m.type=='OPEN'){wait=900;H.up();clearInterval(hb);hb=setInterval(()=>{if(ws.readyState==1){if(!host&&H.open()){ws.close();return}ws.send('{"type":"HEARTBEAT"}')}offer()},5000);offer()}
   else if(m.src&&m.payload&&m.payload.sdp)try{if(m.type=='OFFER'&&host){const p=mk(m.src);p.ondatachannel=v=>H.wire(v.channel);await p.setRemoteDescription(m.payload.sdp);await p.setLocalDescription(await p.createAnswer());await ice(p);send('ANSWER',p,m.src)}else if(m.type=='ANSWER'){const p=PC.get('tv');if(p&&p.signalingState=='have-local-offer')await p.setRemoteDescription(m.payload.sdp)}}catch(x){}};
  ws.onclose=()=>{clearInterval(hb);H.down();if(!end)setTimeout(go,wait=Math.min(8000,wait*1.4))};ws.onerror=()=>{}};
 go();return{end:()=>{end=1;clearInterval(hb);ws&&ws.close();for(const p of PC.values())p.close()}}}
// Terceiro caminho, HTTPS comum na porta 443 (ntfy.sh): só entra em cena se ninguém achou a sala pelos outros. Apresenta os aparelhos; a corrida segue pela ligação direta.
const NT=window.__NT||'https://ntfy.sh/';
function busNt(name,H,me,opt){const url=NT+'growse-arrancada-'+name.replace(/[^\w-]/g,'')+'-v1',PC=new Map(),said=new Set(),tr=new Map();let es,end=0,n=0,tm;
 const ice=p=>new Promise(o=>{if(p.iceGatheringState=='complete')return o();const t=setTimeout(o,2500);p.onicegatheringstatechange=()=>{if(p.iceGatheringState=='complete'){clearTimeout(t);o()}}});
 const post=o=>{if(end||n>40)return;n++;fetch(url,{method:'POST',body:JSON.stringify(o)}).catch(()=>{})},mk=k=>{const a=PC.get(k);if(a)a.close();const p=new RTCPeerConnection({iceServers:ICE});PC.set(k,p);return p};
 const offer=async k=>{if(H.linked(k)||Date.now()-(tr.get(k)||0)<9000)return;tr.set(k,Date.now());const p=mk(k);H.wire(p.createDataChannel('g',{ordered:false,maxRetransmits:0}));await p.setLocalDescription(await p.createOffer());await ice(p);post({i:me,to:k,h:opt.host?1:0,sdp:p.localDescription})};
 const got=async m=>{if(!m||m.i==me||end||H.linked(m.i)||m.to&&m.to!=me)return;try{if(m.sdp){if(m.sdp.type=='offer'){const p=mk(m.i);p.ondatachannel=v=>H.wire(v.channel);await p.setRemoteDescription(m.sdp);await p.setLocalDescription(await p.createAnswer());await ice(p);post({i:me,to:m.i,sdp:p.localDescription})}else{const p=PC.get(m.i);if(p&&p.signalingState=='have-local-offer')await p.setRemoteDescription(m.sdp)}return}
  if(!m.oi||opt.star&&!opt.host&&!m.h)return;if(m.r&&!said.has(m.i)){said.add(m.i);post({i:me,oi:1,h:opt.host?1:0,to:m.i})}if(opt.host?0:m.h?1:me<m.i)offer(m.i)}catch(e){}};
 const oi=()=>{if(!end&&!H.open()&&!H.mq())post({i:me,oi:1,r:1,h:opt.host?1:0})};
 try{es=new EventSource(url+'/sse');es.onopen=()=>{H.up();clearTimeout(tm);tm=setTimeout(function f(){oi();if(n<9)tm=setTimeout(f,14000)},2500)};es.onmessage=e=>{try{const d=JSON.parse(e.data);if(d.event=='message')got(JSON.parse(d.message))}catch(x){}};es.onerror=()=>H.down()}catch(e){}
 return{end:()=>{end=1;clearTimeout(tm);es&&es.close();for(const p of PC.values())p.close()}}}
function join(name,opt={}){return new Promise((ok,no)=>{const id=rid(),topic='growse-arrancada/v1/'+name,st={},P=new Map(),L=new Set(),C=[];let q=Date.now(),dirty=0,tM=0,done=0,dead=0;
 const snap=()=>[{peer:id,presence:{...st},sameTab:true,isMe:true,kind:'viewer'},...[...P].filter(([,p])=>p.presence).map(([k,p])=>({peer:k,presence:p.presence,sameTab:false,isMe:false,kind:'viewer'}))];
 const fire=()=>{const peers=snap();L.forEach(f=>f({peers}))};
 const pub=o=>{const m=JSON.stringify(o);C.forEach(c=>c.connected&&c.publish(topic,m,{qos:0}))};
 const say=()=>JSON.stringify({i:id,q,s:st});
 const wire=d=>{const hi=()=>{window.__p2p=1;try{d.send(say())}catch(e){}};if(d.readyState=='open')hi();d.onopen=hi;d.onclose=()=>{for(const p of P.values())if(p.dc==d)p.dc=null};d.onmessage=e=>recv(e.data,d)};
 const open=()=>[...P.values()].some(p=>p.dc&&p.dc.readyState=='open');
 const drop=k=>{const p=P.get(k);if(!p)return;p.pc&&p.pc.close();P.delete(k);fire()};
 const link=(k,first)=>{const p=P.get(k);if(p.pc||!window.RTCPeerConnection)return p.pc;const pc=p.pc=new RTCPeerConnection({iceServers:ICE});p.ice=[];
  pc.onicecandidate=e=>e.candidate&&pub({i:id,to:k,ice:e.candidate.toJSON()});pc.onconnectionstatechange=()=>{if(/failed|closed/.test(pc.connectionState)){p.dc=null;if(p.pc==pc)p.pc=null}};
  
  if(first){wire(pc.createDataChannel('g',{ordered:false,maxRetransmits:0}));pc.createOffer().then(o=>pc.setLocalDescription(o)).then(()=>pub({i:id,to:k,sdp:pc.localDescription})).catch(()=>{})}else pc.ondatachannel=e=>wire(e.channel);return pc};
 async function signal(p,k,m){try{if(m.sdp){if(m.sdp.type=='offer'){if(p.pc){p.pc.close();p.pc=null}link(k,false);await p.pc.setRemoteDescription(m.sdp);await p.pc.setLocalDescription(await p.pc.createAnswer());pub({i:id,to:k,sdp:p.pc.localDescription})}else if(p.pc&&p.pc.signalingState=='have-local-offer')await p.pc.setRemoteDescription(m.sdp);if(p.pc)for(const c of p.ice.splice(0))await p.pc.addIceCandidate(c)}else if(m.ice&&p.pc){if(p.pc.remoteDescription)await p.pc.addIceCandidate(m.ice);else p.ice.push(m.ice)}}catch(e){}}
 const seen=new Set();
 function passa(m,d){if(!d||!opt.host||opt.star||m.rl||m.to)return;let t='';for(const[k,p]of P)if(k!=m.i&&p.dc&&p.dc!=d&&p.dc.readyState=='open'&&!(p.k&&p.k.includes(m.i)))try{p.dc.send(t=t||JSON.stringify({i:m.i,q:m.q,s:m.s,bye:m.bye,rl:1}))}catch(e){}}
 function recv(t,d){let m;try{if(t.length>9000)return;m=JSON.parse(t)}catch(e){return}if(!m||typeof m.i!='string'||m.i==id||dead)return;passa(m,d);if(m.rl)d=null;else if(Array.isArray(m.k)&&P.has(m.i))P.get(m.i).k=m.k;if(m.bye){drop(m.i);return}
  let p=P.get(m.i),nw=!p;if(nw){if(P.size>13)return;p={q:0,ice:[]};P.set(m.i,p)}p.last=Date.now();if(d&&(!p.dc||p.dc.readyState!='open')){p.dc=d;dirty=1}if(nw){tM=0;dirty=1}
  if(m.to){if(m.to!=id)return;const key=m.i+(m.sdp?m.sdp.type+m.sdp.sdp:JSON.stringify(m.ice));if(seen.has(key))return;seen.add(key);signal(p,m.i,m);return}
  if(m.s&&typeof m.s=='object'&&m.q>p.q){p.q=m.q;p.presence=m.s;fire();if(id<m.i&&(!opt.star||opt.host||m.s.h)&&!p.pc&&(!p.try||Date.now()-p.try>9000)){p.try=Date.now();link(m.i,true)}}}
 let fl=0;const flush=()=>{fl=0;const n=Date.now();for(const[k,p]of P)if(n-p.last>9000)drop(k);const beat=n-tM>1500;if(!dirty&&!beat)return;if(dirty)q++;const o={i:id,q,s:st,k:[...P].filter(([,p])=>p.dc&&p.dc.readyState=='open').map(([k])=>k)},m=JSON.stringify(o);let all=P.size>0;for(const p of P.values()){if(opt.star&&!opt.host&&!(p.presence&&p.presence.h))continue;if(p.dc&&p.dc.readyState=='open'){try{p.dc.send(m)}catch(e){all=false}}else all=false}if(beat||(!all&&n-tM>75)){pub(o);tM=n}else if(!all)return;dirty=0},tick=setInterval(flush,33);
 const bye=()=>{const o={i:id,bye:1};pub(o);for(const p of P.values())try{p.dc&&p.dc.send(JSON.stringify(o))}catch(e){}};addEventListener('pagehide',bye);
 const room={name,presence:async p=>{for(const k in p)p[k]===null?delete st[k]:st[k]=p[k];dirty=1;if(opt.star&&!fl){fl=1;setTimeout(flush,0)}setTimeout(fire,0)},peers:snap,mesh:h=>{opt.star=0;if(h&&!opt.host){opt.host=1;pj&&pj.end();pj=window.RTCPeerConnection?pjStar(name,pH,1):null}tM=0;dirty=1},onPeers:f=>{L.add(f);setTimeout(fire,0);return()=>L.delete(f)},leave:async()=>{bye();dead=1;clearInterval(tick);L.clear();removeEventListener('pagehide',bye);for(const p of P.values())p.pc&&p.pc.close();pj&&pj.end();nt&&nt.end();setTimeout(()=>C.forEach(c=>c.end()),300)}};
 for(const b of BROKERS){try{const c=mqtt.connect(b,{clientId:'growse_'+id+'_'+C.length,connectTimeout:9000,reconnectPeriod:2500,keepalive:25,clean:true});c.on('connect',()=>c.subscribe(topic,{qos:0},e=>{if(!e){dirty=1;tM=0;if(!done){done=1;ok(room)}}}));c.on('message',(_,m)=>recv(m.toString()));c.on('error',()=>{});c.on('connect',()=>{(window.__br=window.__br||{})[b]='conectado'});c.on('close',()=>{(window.__br=window.__br||{})[b]='sem conexão'});C.push(c)}catch(e){}}
 const br=(k,v)=>{(window.__br=window.__br||{})[k]=v},nt=window.RTCPeerConnection&&window.EventSource?busNt(name,{wire,open,linked:k=>{const p=P.get(k);return!!(p&&p.dc&&p.dc.readyState=='open')},mq:()=>C.some(c=>c.connected),up:()=>{br('https://ntfy.sh','conectado');if(!done){done=1;ok(room)}},down:()=>br('https://ntfy.sh','sem conexão')},id,opt):null;
 const pH={wire,open,up:()=>{(window.__br=window.__br||{})['pj://encontro']='conectado';if(!done){done=1;ok(room)}},down:()=>{(window.__br=window.__br||{})['pj://encontro']=open()?'dispensado, já em ligação direta':'reconectando'}};let pj=window.RTCPeerConnection?(opt.star||opt.host?pjStar(name,pH,opt.host):pjMeet(name,pH)):null;
 setTimeout(()=>{if(!done){done=1;dead=1;clearInterval(tick);C.forEach(c=>c.end(true));pj&&pj.end();nt&&nt.end();no({code:'upstream_error'})}},14000)})}
window.PUB=1;window.claude={use:async n=>n=='room'?{join}:null}})();
