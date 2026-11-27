const PREFIX='francais-plus-de-b1:' + self.registration.scope + ':';
const CACHE=PREFIX+'1';
const ASSETS=['./','./index.html','./style.css','./app.js','./data.js','./manifest.webmanifest','./icon-192.png','./icon-512.png','./icon-maskable.png'];
const urls=new Set(ASSETS.map(a=>new URL(a,self.registration.scope).href));
self.addEventListener('install',e=>e.waitUntil(caches.open(CACHE).then(c=>c.addAll(ASSETS)).then(()=>self.skipWaiting())));
self.addEventListener('activate',e=>e.waitUntil(caches.keys().then(keys=>Promise.all(keys.filter(k=>k.startsWith(PREFIX)&&k!==CACHE).map(k=>caches.delete(k)))).then(()=>self.clients.claim())));
self.addEventListener('fetch',e=>{if(e.request.method!=='GET'||!e.request.url.startsWith(self.registration.scope))return;if(!urls.has(e.request.url)&&e.request.mode!=='navigate')return;e.respondWith((async()=>{const c=await caches.open(CACHE);try{const r=await fetch(e.request);if(r.ok&&urls.has(e.request.url))await c.put(e.request,r.clone());return r}catch{return await c.match(e.request)|| (e.request.mode==='navigate'?await c.match('./index.html'):null)||Response.error()}})())});
