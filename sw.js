// Guarda no celular os arquivos pesados. Página e anúncios vêm sempre da internet; a cópia só entra se ela falhar.
const V='ag-d8f69a26';
self.addEventListener('install',e=>{self.skipWaiting();e.waitUntil(caches.open(V).then(c=>c.addAll(['assets/car.glb','assets/tread.png','assets/pessoas.bin','assets/carros.bin','lib/three.min.js','lib/mqtt.min.js'])).catch(()=>{}))});
self.addEventListener('activate',e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(n=>n.startsWith('ag-')&&n!==V).map(n=>caches.delete(n)))).then(()=>self.clients.claim())));
self.addEventListener('fetch',e=>{const r=e.request,u=new URL(r.url);if(r.method!=='GET'||u.origin!==location.origin)return;
  const put=x=>{if(x.ok&&x.status===200){const c=x.clone();e.waitUntil(caches.open(V).then(k=>k.put(u.pathname,c)))}return x};
  if(/\/(assets|lib)\//.test(u.pathname))e.respondWith(caches.open(V).then(c=>c.match(u.pathname)).then(h=>h||fetch(r).then(put)));
  else e.respondWith(fetch(r).then(put).catch(()=>caches.open(V).then(c=>c.match(u.pathname)).then(h=>h||Response.error())))});
