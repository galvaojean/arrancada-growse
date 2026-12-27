// Salas do site público: sinalização por MQTT (servidores públicos em paralelo, um deles na porta 443) e ligação direta WebRTC entre os celulares.
// Só passam apelido, configuração do carro e posição na corrida.
(()=>{const BROKERS=window.__BROKERS||['wss://mqtt.eclipseprojects.io:443/mqtt','wss://broker.emqx.io:8084/mqtt','wss://broker.hivemq.com:8884/mqtt','wss://test.mosquitto.org:8081/mqtt'],ICE=[{urls:'stun:stun.l.google.com:19302'},{urls:'stun:stun.cloudflare.com:3478'}];
const rid=()=>Array.from(crypto.getRandomValues(new Uint8Array(8)),b=>b.toString(16).padStart(2,'0')).join('');
// Caminho extra na porta 443: o servidor de encontro do PeerJS, com duas vagas por sala. Só apresenta os celulares; a corrida vai pela ligação direta.
const PJ=window.__PJ||'wss://0.peerjs.com/peerjs';
function pjClient(name){const H={},c={connected:false,on:(e,f)=>((H[e]=H[e]||[]).push(f),c)},em=(e,...a)=>(H[e]||[]).forEach(f=>f(...a)),base='growse-arrancada-'+name+'-';let ws,slot=0,hb,end=0,lt=0,tok=rid();
 const go=()=>{if(end)return;try{ws=new WebSocket(PJ+'?key=peerjs&id='+base+slot+'&token='+tok+'&version=1.5.4')}catch(e){return}
  ws.onmessage=e=>{let m;try{m=JSON.parse(e.data)}catch(x){return}if(m.type!='CANDIDATE')(window.__pj=window.__pj||[]).push([slot,m.type,Math.round(performance.now()),JSON.stringify(m.payload||'').slice(0,60)].join(' '));if(m.type=='OPEN'){c.connected=true;clearInterval(hb);hb=setInterval(()=>ws.readyState==1&&ws.send('{"type":"HEARTBEAT"}'),5000);em('connect')}else if(m.type=='ID-TAKEN'){slot^=1;tok=rid()}else if(m.type=='CANDIDATE'&&m.payload&&m.src==base+(slot^1))em('message',0,JSON.stringify(m.payload))};
  ws.onclose=e=>{(window.__pj=window.__pj||[]).push([slot,e.code,e.reason,Math.round(performance.now()),c.sent|0].join(' '));c.connected=false;clearInterval(hb);em('close');if(!end)setTimeout(go,900+Math.random()*900)};ws.onerror=()=>{}};
 c.subscribe=(t,o,f)=>f(null);c.publish=(t,m)=>{const n=Date.now(),o=JSON.parse(m);if(!o.to&&!o.bye&&n-lt<300)return;if(!o.to)lt=n;c.sent=(c.sent|0)+1;if(ws.readyState==1)ws.send(JSON.stringify({type:'CANDIDATE',dst:base+(slot^1),payload:o}))};c.end=()=>{end=1;clearInterval(hb);ws&&ws.close()};go();return c}
function join(name){return new Promise((ok,no)=>{const id=rid(),topic='growse-arrancada/v1/'+name,st={},P=new Map(),L=new Set(),C=[];let q=Date.now(),dirty=0,tM=0,done=0,dead=0;
 const snap=()=>[{peer:id,presence:{...st},sameTab:true,isMe:true,kind:'viewer'},...[...P].filter(([,p])=>p.presence).map(([k,p])=>({peer:k,presence:p.presence,sameTab:false,isMe:false,kind:'viewer'}))];
 const fire=()=>{const peers=snap();L.forEach(f=>f({peers}))};
 const pub=o=>{const m=JSON.stringify(o);C.forEach(c=>c.connected&&c.publish(topic,m,{qos:0}))};
 const drop=k=>{const p=P.get(k);if(!p)return;p.pc&&p.pc.close();P.delete(k);fire()};
 const link=(k,first)=>{const p=P.get(k);if(p.pc||!window.RTCPeerConnection)return p.pc;const pc=p.pc=new RTCPeerConnection({iceServers:ICE});p.ice=[];
  pc.onicecandidate=e=>e.candidate&&pub({i:id,to:k,ice:e.candidate.toJSON()});pc.onconnectionstatechange=()=>{if(/failed|closed/.test(pc.connectionState)){p.dc=null;if(p.pc==pc)p.pc=null}};
  const wire=d=>{d.onopen=()=>{p.dc=d;window.__p2p=1;dirty=1};d.onclose=()=>{if(p.dc==d)p.dc=null};d.onmessage=e=>recv(e.data)};
  if(first){wire(pc.createDataChannel('g',{ordered:false,maxRetransmits:0}));pc.createOffer().then(o=>pc.setLocalDescription(o)).then(()=>pub({i:id,to:k,sdp:pc.localDescription})).catch(()=>{})}else pc.ondatachannel=e=>wire(e.channel);return pc};
 async function signal(p,k,m){try{if(m.sdp){if(m.sdp.type=='offer'){if(p.pc){p.pc.close();p.pc=null}link(k,false);await p.pc.setRemoteDescription(m.sdp);await p.pc.setLocalDescription(await p.pc.createAnswer());pub({i:id,to:k,sdp:p.pc.localDescription})}else if(p.pc&&p.pc.signalingState=='have-local-offer')await p.pc.setRemoteDescription(m.sdp);if(p.pc)for(const c of p.ice.splice(0))await p.pc.addIceCandidate(c)}else if(m.ice&&p.pc){if(p.pc.remoteDescription)await p.pc.addIceCandidate(m.ice);else p.ice.push(m.ice)}}catch(e){}}
 const seen=new Set();
 function recv(t){let m;try{if(t.length>9000)return;m=JSON.parse(t)}catch(e){return}if(!m||typeof m.i!='string'||m.i==id||dead)return;if(m.bye){drop(m.i);return}
  let p=P.get(m.i),nw=!p;if(nw){if(P.size>5)return;p={q:0,ice:[]};P.set(m.i,p)}p.last=Date.now();if(nw){tM=0;dirty=1}
  if(m.to){if(m.to!=id)return;const key=m.i+(m.sdp?m.sdp.type+m.sdp.sdp:JSON.stringify(m.ice));if(seen.has(key))return;seen.add(key);signal(p,m.i,m);return}
  if(m.s&&typeof m.s=='object'&&m.q>p.q){p.q=m.q;p.presence=m.s;fire();if(id<m.i&&!p.pc&&(!p.try||Date.now()-p.try>9000)){p.try=Date.now();link(m.i,true)}}}
 const tick=setInterval(()=>{const n=Date.now();for(const[k,p]of P)if(n-p.last>9000)drop(k);const beat=n-tM>1500;if(!dirty&&!beat)return;if(dirty)q++;const o={i:id,q,s:st},m=JSON.stringify(o);let all=P.size>0;for(const p of P.values()){if(p.dc&&p.dc.readyState=='open'){try{p.dc.send(m)}catch(e){all=false}}else all=false}if(beat||(!all&&n-tM>75)){pub(o);tM=n}else if(!all)return;dirty=0},33);
 const bye=()=>{const o={i:id,bye:1};pub(o);for(const p of P.values())try{p.dc&&p.dc.send(JSON.stringify(o))}catch(e){}};addEventListener('pagehide',bye);
 const room={name,presence:async p=>{for(const k in p)p[k]===null?delete st[k]:st[k]=p[k];dirty=1;setTimeout(fire,0)},peers:snap,onPeers:f=>{L.add(f);setTimeout(fire,0);return()=>L.delete(f)},leave:async()=>{bye();dead=1;clearInterval(tick);L.clear();removeEventListener('pagehide',bye);for(const p of P.values())p.pc&&p.pc.close();setTimeout(()=>C.forEach(c=>c.end()),300)}};
 for(const b of['pj://0.peerjs.com',...BROKERS]){try{const c=b.startsWith('pj:')?pjClient(name):mqtt.connect(b,{clientId:'growse_'+id+'_'+C.length,connectTimeout:9000,reconnectPeriod:2500,keepalive:25,clean:true});c.on('connect',()=>c.subscribe(topic,{qos:0},e=>{if(!e){dirty=1;tM=0;if(!done){done=1;ok(room)}}}));c.on('message',(_,m)=>recv(m.toString()));c.on('error',()=>{});c.on('connect',()=>{(window.__br=window.__br||{})[b]='conectado'});c.on('close',()=>{(window.__br=window.__br||{})[b]='sem conexão'});C.push(c)}catch(e){}}
 setTimeout(()=>{if(!done){done=1;dead=1;clearInterval(tick);C.forEach(c=>c.end(true));no({code:'upstream_error'})}},14000)})}
window.PUB=1;window.claude={use:async n=>n=='room'?{join}:null}})();
