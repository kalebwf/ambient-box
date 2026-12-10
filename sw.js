// Ambient Box: works offline. The cache is named after the build (build.sh fills it in), so a new build
// replaces the old files the next time the app is opened online.
const V = "ambient-box-2561d6ff47";
const FILES = ["./", "index.html", "manifest.webmanifest", "icon-180.png", "icon-512.png"];
self.addEventListener("install", (e) => {
  e.waitUntil(caches.open(V).then((c) => c.addAll(FILES)).then(() => self.skipWaiting()));
});
self.addEventListener("activate", (e) => {
  e.waitUntil(caches.keys().then((ks) => Promise.all(ks.filter((k) => k !== V).map((k) => caches.delete(k)))).then(() => self.clients.claim()));
});
self.addEventListener("fetch", (e) => {
  const req = e.request;
  if (req.method !== "GET" || new URL(req.url).origin !== location.origin) return;
  const key = req.mode === "navigate" ? "index.html" : req;
  // this build's cached copy first; the network only for what is not cached
  e.respondWith(caches.open(V).then(async (c) => (await c.match(key, { ignoreSearch: true })) || fetch(req)));
});
