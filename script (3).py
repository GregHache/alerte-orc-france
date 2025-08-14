# 5. service-worker.js - Service Worker pour PWA
service_worker_js = """// Service Worker pour Alerte Orc France PWA
// Version 1.0

const CACHE_NAME = 'alerte-orc-france-v1.0';
const STATIC_CACHE = 'alerte-orc-static-v1.0';
const DYNAMIC_CACHE = 'alerte-orc-dynamic-v1.0';

// Ressources à mettre en cache lors de l'installation
const STATIC_RESOURCES = [
  './',
  './index.html',
  './style.css',
  './app.js',
  './manifest.json',
  './icons/orc-logo-192.png',
  './icons/orc-logo-512.png',
  'https://unpkg.com/leaflet@1.9.4/dist/leaflet.css',
  'https://unpkg.com/leaflet@1.9.4/dist/leaflet.js',
  'https://fonts.googleapis.com/css2?family=Cinzel:wght@400;500;600;700&display=swap'
];

// URLs à gérer dynamiquement
const DYNAMIC_URLS = [
  'https://tile.openstreetmap.org',
  'https://nominatim.openstreetmap.org'
];

// Installation du Service Worker
self.addEventListener('install', (event) => {
  console.log('[SW] 🏰 Installation d\\'Alerte Orc France démarrée');
  
  event.waitUntil(
    Promise.all([
      // Cache des ressources statiques
      caches.open(STATIC_CACHE).then((cache) => {
        console.log('[SW] 📦 Mise en cache des ressources statiques');
        return cache.addAll(STATIC_RESOURCES.map(url => new Request(url, {mode: 'cors'})));
      }).catch(err => {
        console.warn('[SW] ⚠️ Erreur mise en cache:', err);
        return Promise.resolve();
      }),
      // Préparation du cache dynamique
      caches.open(DYNAMIC_CACHE)
    ]).then(() => {
      console.log('[SW] ✅ Installation terminée');
      return self.skipWaiting();
    })
  );
});

// Activation du Service Worker
self.addEventListener('activate', (event) => {
  console.log('[SW] 🚀 Activation démarrée');
  
  event.waitUntil(
    caches.keys().then((cacheNames) => {
      return Promise.all(
        cacheNames.map((cacheName) => {
          // Suppression des anciens caches
          if (cacheName !== STATIC_CACHE && cacheName !== DYNAMIC_CACHE) {
            console.log('[SW] 🗑️ Suppression cache obsolète:', cacheName);
            return caches.delete(cacheName);
          }
        })
      );
    }).then(() => {
      console.log('[SW] ✅ Activation terminée');
      return self.clients.claim();
    })
  );
});

// Interception des requêtes
self.addEventListener('fetch', (event) => {
  const { request } = event;
  const url = new URL(request.url);
  
  // Ignorer les requêtes non-GET
  if (request.method !== 'GET') {
    return;
  }
  
  // Gestion spéciale pour les ressources OpenStreetMap
  if (url.hostname === 'tile.openstreetmap.org') {
    event.respondWith(handleTileRequest(request));
    return;
  }
  
  // Gestion pour Nominatim (geocoding)
  if (url.hostname === 'nominatim.openstreetmap.org') {
    event.respondWith(handleNominatimRequest(request));
    return;
  }
  
  // Gestion pour les ressources statiques
  event.respondWith(handleStaticRequest(request));
});

// Gestion des tuiles de carte (cache avec expiration)
async function handleTileRequest(request) {
  const cache = await caches.open(DYNAMIC_CACHE);
  const cachedResponse = await cache.match(request);
  
  if (cachedResponse) {
    // Vérifier l'âge du cache (7 jours)
    const cacheDate = new Date(cachedResponse.headers.get('sw-cache-date') || 0);
    const now = new Date();
    const maxAge = 7 * 24 * 60 * 60 * 1000; // 7 jours
    
    if (now - cacheDate < maxAge) {
      return cachedResponse;
    }
  }
  
  try {
    const networkResponse = await fetch(request);
    if (networkResponse.ok) {
      const responseClone = networkResponse.clone();
      const headers = new Headers(responseClone.headers);
      headers.set('sw-cache-date', new Date().toISOString());
      
      const modifiedResponse = new Response(responseClone.body, {
        status: responseClone.status,
        statusText: responseClone.statusText,
        headers: headers
      });
      
      cache.put(request, modifiedResponse);
    }
    return networkResponse;
  } catch (error) {
    console.log('[SW] 🌐 Échec réseau pour tuile, utilisation cache:', error);
    return cachedResponse || new Response('Tuile indisponible hors-ligne', {
      status: 503,
      statusText: 'Service Unavailable'
    });
  }
}

// Gestion des requêtes Nominatim (geocoding)
async function handleNominatimRequest(request) {
  try {
    // Toujours essayer le réseau en premier pour les données fraîches
    const networkResponse = await fetch(request);
    if (networkResponse.ok) {
      const cache = await caches.open(DYNAMIC_CACHE);
      cache.put(request, networkResponse.clone());
      return networkResponse;
    }
  } catch (error) {
    console.log('[SW] 🌐 Échec réseau pour Nominatim, tentative cache:', error);
  }
  
  // Fallback vers le cache
  const cache = await caches.open(DYNAMIC_CACHE);
  const cachedResponse = await cache.match(request);
  
  if (cachedResponse) {
    return cachedResponse;
  }
  
  // Réponse de secours
  return new Response(JSON.stringify({
    display_name: 'Position (hors-ligne)',
    address: {
      road: 'Adresse indisponible',
      city: 'Ville inconnue',
      country: 'France'
    }
  }), {
    headers: { 'Content-Type': 'application/json' }
  });
}

// Gestion des ressources statiques (Cache First)
async function handleStaticRequest(request) {
  const cache = await caches.open(STATIC_CACHE);
  const cachedResponse = await cache.match(request);
  
  if (cachedResponse) {
    return cachedResponse;
  }
  
  try {
    const networkResponse = await fetch(request);
    if (networkResponse.ok) {
      cache.put(request, networkResponse.clone());
    }
    return networkResponse;
  } catch (error) {
    console.log('[SW] 🌐 Échec réseau pour ressource statique:', error);
    
    // Page de fallback pour la navigation
    if (request.mode === 'navigate') {
      const fallbackCache = await caches.open(STATIC_CACHE);
      return fallbackCache.match('./index.html') || new Response(`
        <!DOCTYPE html>
        <html lang="fr">
        <head>
          <meta charset="UTF-8">
          <meta name="viewport" content="width=device-width, initial-scale=1.0">
          <title>Alerte Orc - Hors ligne</title>
          <style>
            body { 
              font-family: 'Cinzel', serif; 
              text-align: center; 
              padding: 50px;
              background: linear-gradient(135deg, #8B4513, #D2691E);
              color: white;
            }
            .offline-container {
              background: rgba(255,255,255,0.1);
              padding: 30px;
              border-radius: 15px;
              max-width: 400px;
              margin: 0 auto;
            }
            .offline-icon { font-size: 64px; margin-bottom: 20px; }
            .retry-btn {
              background: #654321;
              color: white;
              border: none;
              padding: 12px 24px;
              border-radius: 8px;
              margin-top: 20px;
              cursor: pointer;
            }
          </style>
        </head>
        <body>
          <div class="offline-container">
            <div class="offline-icon">🏰</div>
            <h1>Alerte Orc France</h1>
            <h2>Mode Hors-ligne</h2>
            <p>Vous êtes hors-ligne, mais la garde continue !</p>
            <p>Vos signalements seront envoyés dès le retour de la connexion.</p>
            <button class="retry-btn" onclick="window.location.reload()">Réessayer</button>
          </div>
        </body>
        </html>
      `, {
        headers: { 'Content-Type': 'text/html' }
      });
    }
    
    return new Response('Ressource indisponible hors-ligne', {
      status: 503,
      statusText: 'Service Unavailable'
    });
  }
}

// Gestion des messages du client
self.addEventListener('message', (event) => {
  if (event.data && event.data.type === 'SKIP_WAITING') {
    self.skipWaiting();
  }
  
  if (event.data && event.data.type === 'GET_VERSION') {
    event.ports[0].postMessage({ version: CACHE_NAME });
  }
});

console.log('[SW] 🏰 Service Worker Alerte Orc France chargé - Version:', CACHE_NAME);"""

with open('service-worker.js', 'w', encoding='utf-8') as f:
    f.write(service_worker_js)

print("✅ service-worker.js créé")