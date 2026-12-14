// Owner 9 Dec 2026: lets the phone install the map as an app. Network first, saved copy when offline.
const C="fm-v3"; // owner 13 Dec: v2 = the page itself always fetched fresh; review 14 Dec: v3 = URLs with ?query are never stored (build checks piled up)
self.addEventListener("install",e=>{self.skipWaiting();e.waitUntil(caches.open(C).then(c=>c.addAll(["./","icon-192.png"])).catch(()=>{}))});
self.addEventListener("activate",e=>e.waitUntil(caches.keys().then(ks=>Promise.all(ks.filter(k=>k!==C).map(k=>caches.delete(k)))).then(()=>self.clients.claim())));
self.addEventListener("fetch",e=>{const u=new URL(e.request.url);if(e.request.method!=="GET"||u.origin!==location.origin||u.search)return;
  e.respondWith(fetch(e.request.mode==="navigate"?e.request.url:e.request,e.request.mode==="navigate"?{cache:"no-store"}:undefined).then(r=>{const k=r.clone();caches.open(C).then(c=>c.put(e.request,k)).catch(()=>{});return r}).catch(()=>caches.match(e.request).then(r=>r||caches.match("./"))))});
