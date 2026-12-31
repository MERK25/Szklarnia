// Cache only the explicitly requested simulator. Never replay live telemetry or actions.
const demo = new URL('./index.html?demo',self.registration.scope).href;
const cacheName = 'szklarnia-demo-v1:'+self.registration.scope;
self.addEventListener('fetch',event=>{
  if(event.request.method!=='GET'||event.request.url!==demo)return;
  event.respondWith((async()=>{
    const cache=await caches.open(cacheName);
    try {
      const result=await fetch(event.request);
      if(result.ok)await cache.put(demo,result.clone());
      return result;
    } catch(error) {
      return (await cache.match(demo))||Response.error();
    }
  })());
});
