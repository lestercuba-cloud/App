// Red primero; si no hay conexión, usa la última copia (no guarda audios).
self.addEventListener('fetch',e=>{
  if(e.request.method!=='GET'||new URL(e.request.url).origin!==location.origin)return;
  e.respondWith(fetch(e.request).then(r=>{if(r.ok){const c=r.clone();caches.open('v1').then(k=>k.put(e.request,c))}return r}).catch(()=>caches.match(e.request)));
});
