/* v253 · Service Worker：只做一件事 —— 把 11295 张立绘（art/NNNN.webp）落到本地缓存。
   为什么只接管立绘：
   - 立绘是「滚动图鉴 / 反复开详情 / 十连开卡」的主要请求量，缓存后基本零网络；
   - index.html 与 14MB 档案数据仍走浏览器原生 HTTP 缓存，套一层 SW 只会多一次内存拷贝，
     实测反而更慢，所以不接管；
   - 跨域图床（kivo / weserv 等外部直链）原样放行，不占本地配额。
*/
const CACHE = 'gacha-art-v210';
const KEEP_MAX = 11800; /* v253：覆盖当前全部 11295 张立绘，给后续扩充留余量并避免滚动图鉴时反复淘汰重下 */

self.addEventListener('install', () => {
  self.skipWaiting();
});

self.addEventListener('activate', (e) => {
  e.waitUntil((async () => {
    const keys = await caches.keys();
    await Promise.all(keys.filter((k) => k !== CACHE).map((k) => caches.delete(k)));
    await self.clients.claim();
  })());
});

async function cacheFirst(req) {
  const cache = await caches.open(CACHE);
  const hit = await cache.match(req);
  if (hit) return hit;
  const res = await fetch(req);
  if (res && res.ok) {
    try {
      const keys = await cache.keys();
      if (keys.length >= KEEP_MAX) {
        const drop = keys.slice(0, keys.length - KEEP_MAX + 1);
        await Promise.all(drop.map((k) => cache.delete(k)));
      }
    } catch (err) { /* 配额清理失败不影响播放 */ }
    cache.put(req, res.clone()).catch(() => {});
  }
  return res;
}

self.addEventListener('fetch', (e) => {
  const req = e.request;
  if (req.method !== 'GET') return;
  let url;
  try { url = new URL(req.url); } catch (err) { return; }
  if (url.origin !== self.location.origin) return;
  if (/\/art\/\d+\.webp$/.test(url.pathname)) e.respondWith(cacheFirst(req));
});
