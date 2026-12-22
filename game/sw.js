const CACHE='es-cache-v1';
const PRE=["./", "./index.html", "./assets/anim.png", "./assets/bars.png", "./assets/fx.png", "./assets/icon180.png", "./assets/icon32.png", "./assets/icon512.png", "./assets/icons.png", "./assets/items.png", "./assets/k0.png", "./assets/k0g.png", "./assets/k0m.png", "./assets/k0s.png", "./assets/sfx.png", "./assets/sfx2.png", "./assets/tiles.png", "./assets/snd/hit_a.mp3", "./assets/snd/hit_a_retro.mp3", "./assets/snd/hit_b_retro.mp3", "./assets/snd/hit_c_retro.mp3", "./assets/snd/rattle.mp3"];
self.addEventListener('install',e=>{e.waitUntil(caches.open(CACHE).then(c=>Promise.all(PRE.map(u=>fetch(u,{cache:'reload'}).then(r=>{if(r.ok)return c.put(u,r)}).catch(()=>{})))).then(()=>self.skipWaiting()))});
self.addEventListener('activate',e=>{e.waitUntil(caches.keys().then(ks=>Promise.all(ks.filter(k=>k!==CACHE).map(k=>caches.delete(k)))).then(()=>self.clients.claim()))});
async function putClean(c,req,res){await c.put(req,res);const u=new URL(req.url);for(const k of await c.keys()){const ku=new URL(k.url);if(ku.pathname===u.pathname&&ku.search!==u.search&&ku.search)await c.delete(k)}}
self.addEventListener('fetch',e=>{const req=e.request;if(req.method!=='GET')return;const u=new URL(req.url);if(u.origin!==location.origin)return;
 if(req.mode==='navigate'||u.pathname.endsWith('/')||u.pathname.endsWith('.html')){
  e.respondWith(fetch(req).then(r=>{if(r.ok){const cp=r.clone();caches.open(CACHE).then(c=>c.put('./index.html',cp))}return r}).catch(()=>caches.open(CACHE).then(c=>c.match('./index.html').then(m=>m||c.match(req,{ignoreSearch:true})))));return}
 e.respondWith(caches.open(CACHE).then(c=>c.match(req).then(m=>m||fetch(req).then(r=>{if(r.ok)putClean(c,req,r.clone());return r}).catch(()=>c.match(req,{ignoreSearch:true})))))});
