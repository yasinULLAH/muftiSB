const APP_VERSION = '1.0.22';
const PRECACHE_URLS = [
  "index.html",
  "manifest.json",
  "offline.html",
  "pwa-register.js",
  "vendor/tailwind.css",
  "fonts/fonts.css",
  "favicon.ico",
  "apple-touch-icon.png",
  "icon-192.png",
  "icon-512.png"
];
const CACHE_NAME = 'pwa-cache-' + APP_VERSION;
const RUNTIME_CACHE = 'pwa-runtime-v1';
const OFFLINE_URL = './offline.html';
const MAX_RUNTIME_ENTRIES = 600;

self.addEventListener('install', (event) => {
  event.waitUntil((async () => {
    const cache = await caches.open(CACHE_NAME);
    const batchSize = 4;
    for (let i = 0; i < PRECACHE_URLS.length; i += batchSize) {
      const slice = PRECACHE_URLS.slice(i, i + batchSize);
      await Promise.all(slice.map(async (url) => {
        try {
          const response = await fetch(new Request(url, { cache: 'reload' }));
          if (response && (response.ok || response.type === 'opaque')) {
            await cache.put(new Request(url), response);
          }
        } catch (error) {}
      }));
    }
    const indexCached = await cache.match(new Request('index.html'), { ignoreSearch: true });
    if (!indexCached) {
      throw new Error('Critical shell index.html not cached');
    }
    await self.skipWaiting();
  })());
});

self.addEventListener('activate', (event) => {
  event.waitUntil((async () => {
    const cache = await caches.open(CACHE_NAME);
    const hasShell = await cache.match(new Request('index.html'), { ignoreSearch: true });
    if (hasShell) {
      const keys = await caches.keys();
      await Promise.all(keys
        .filter((key) => key.startsWith('pwa-cache-') && key !== CACHE_NAME)
        .map((key) => caches.delete(key)));
    }
    await self.clients.claim();
  })());
});

self.addEventListener('message', (event) => {
  if (event.data && event.data.type === 'SKIP_WAITING') self.skipWaiting();
});

async function offlineFallback() {
  const cache = await caches.open(CACHE_NAME);
  return (await cache.match(OFFLINE_URL)) || new Response('Offline', { status: 503, headers: { 'Content-Type': 'text/plain; charset=utf-8' } });
}

async function matchAny(request) {
  const shellCache = await caches.open(CACHE_NAME);
  const direct = await shellCache.match(request, { ignoreSearch: true });
  if (direct) return direct;
  const rtCache = await caches.open(RUNTIME_CACHE);
  const rt = await rtCache.match(request, { ignoreSearch: true });
  if (rt) return rt;
  let indexUrl = null;
  try {
    const url = new URL(request.url);
    if (url.pathname.endsWith('/')) {
      indexUrl = url.origin + url.pathname + 'index.html';
      const idx = await shellCache.match(indexUrl, { ignoreSearch: true });
      if (idx) return idx;
    }
  } catch (error) {}
  try {
    const keys = await caches.keys();
    for (const key of keys) {
      if (key.startsWith('pwa-cache-') && key !== CACHE_NAME) {
        const oldCache = await caches.open(key);
        const hit = await oldCache.match(request, { ignoreSearch: true });
        if (hit) return hit;
        if (indexUrl) {
          const oldIdx = await oldCache.match(indexUrl, { ignoreSearch: true });
          if (oldIdx) return oldIdx;
        }
      }
    }
  } catch (error) {}
  return null;
}

async function trimRuntimeCache(cache) {
  try {
    const keys = await cache.keys();
    if (keys.length > MAX_RUNTIME_ENTRIES) {
      const drop = keys.length - MAX_RUNTIME_ENTRIES;
      for (let i = 0; i < drop; i++) {
        await cache.delete(keys[i]);
      }
    }
  } catch (error) {}
}

function isImmutableAsset(pathname) {
  return /\.(woff2?|webp|png|jpg|jpeg|svg|ico|gz)$/i.test(pathname) || pathname.endsWith('/app_data.js') || pathname.includes('/vendor/');
}

function isNetworkFirstAsset(pathname) {
  return /(version\.json|catalog\.json)$/i.test(pathname);
}

self.addEventListener('fetch', (event) => {
  const request = event.request;
  if (request.method !== 'GET') return;

  const url = new URL(request.url);
  if (url.origin !== self.location.origin) return;
  if (url.pathname.endsWith('/sw.js')) return;
  if (url.pathname.includes('/downloads/') && /\.zip$/i.test(url.pathname)) return;

  if (request.mode === 'navigate') {
    event.respondWith((async () => {
      const cache = await caches.open(CACHE_NAME);
      const cached = await matchAny(request);
      const refresh = fetch(request).then((response) => {
        if (response && response.ok) {
          cache.put(request, response.clone()).catch(() => {});
        }
        return response;
      }).catch(() => null);
      if (cached) {
        event.waitUntil(refresh);
        return cached;
      }
      const response = await refresh;
      if (response && response.ok) return response;
      const scopeIndex = new URL('index.html', self.registration.scope).toString();
      return (await matchAny(new Request(scopeIndex))) || (await offlineFallback());
    })());
    return;
  }

  if (isNetworkFirstAsset(url.pathname)) {
    event.respondWith((async () => {
      const cache = await caches.open(RUNTIME_CACHE);
      try {
        const response = await fetch(request);
        if (response && response.ok) {
          cache.put(request, response.clone()).catch(() => {});
        }
        return response;
      } catch (error) {
        return (await matchAny(request)) || Response.error();
      }
    })());
    return;
  }

  if (isImmutableAsset(url.pathname)) {
    event.respondWith((async () => {
      const cached = await matchAny(request);
      if (cached) return cached;
      try {
        const response = await fetch(request);
        if (response && response.ok) {
          const cache = await caches.open(RUNTIME_CACHE);
          cache.put(request, response.clone()).then(() => {
            if (!url.pathname.includes('/fonts/')) trimRuntimeCache(cache);
          }).catch(() => {});
        }
        return response;
      } catch (error) {
        return Response.error();
      }
    })());
    return;
  }

  event.respondWith((async () => {
    const cached = await matchAny(request);
    if (cached) return cached;
    try {
      const response = await fetch(request);
      if (response && response.ok) {
        const cache = await caches.open(RUNTIME_CACHE);
        cache.put(request, response.clone()).catch(() => {});
      }
      return response;
    } catch (error) {
      return Response.error();
    }
  })());
});
