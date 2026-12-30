// keeps the site working without internet. A new version of the site replaces the old copy.
const V='zaker-d2e2da53',Q='?d2e2da53';
const CORE=['index.html','plan.html','play.html','me.html','mobile.html','energy.html','cv.html','manifest.webmanifest','assets/katex/katex.min.css','assets/katex/katex.min.js','assets/font.woff2','assets/ar.woff2','assets/icon.svg',...['style.css','plan.js','app.js','home.js','practice.js','apps.js','solve.js','play.js','me.js','mcq.js','search.js'].map(f=>'assets/'+f+Q)];
addEventListener('install',e=>{skipWaiting();e.waitUntil(caches.open(V).then(c=>Promise.allSettled(CORE.map(u=>c.add(new Request(u,{cache:'reload'}))))))});
addEventListener('activate',e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x.startsWith('zaker-')&&x!==V).map(x=>caches.delete(x)))).then(()=>clients.claim())));
addEventListener('fetch',e=>{const r=e.request,u=new URL(r.url);if(r.method!=='GET'||u.origin!==location.origin||!u.pathname.startsWith(new URL('./',location.href).pathname))return;
 const fixed=u.search===Q||/\.woff2$|\/katex\//.test(u.pathname),keep=p=>{if(p.ok&&p.status===200){const c=p.clone();caches.open(V).then(x=>x.put(r,c))}return p};
 e.respondWith(fixed?caches.match(r).then(m=>m||fetch(r).then(keep)):fetch(r).then(keep).catch(()=>caches.match(r,{ignoreSearch:true}).then(m=>m||(r.mode==='navigate'?caches.match('index.html'):Response.error()))))});
