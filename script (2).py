# 4. manifest.json - Configuration PWA
manifest_json = """{
  "name": "Alerte Orc France - Signalement Fantastique",
  "short_name": "Alerte Orc",
  "description": "Application de signalement d'orcs pour la sécurité communautaire en France",
  "start_url": "./index.html",
  "display": "standalone",
  "background_color": "#8B4513",
  "theme_color": "#8B4513",
  "orientation": "portrait",
  "scope": "./",
  "lang": "fr-FR",
  "categories": ["social", "safety", "games"],
  "icons": [
    {
      "src": "icons/orc-logo-192.png",
      "sizes": "192x192",
      "type": "image/png",
      "purpose": "any maskable"
    },
    {
      "src": "icons/orc-logo-512.png",
      "sizes": "512x512",
      "type": "image/png",
      "purpose": "any maskable"
    }
  ],
  "shortcuts": [
    {
      "name": "Signaler Bande d'Orcs",
      "short_name": "Bande",
      "description": "Signaler rapidement une bande d'orcs",
      "url": "./index.html?action=groupe",
      "icons": [
        {
          "src": "icons/orc-logo-192.png",
          "sizes": "192x192"
        }
      ]
    },
    {
      "name": "Voir la Carte",
      "short_name": "Carte",
      "description": "Consulter la carte des menaces",
      "url": "./index.html?view=map",
      "icons": [
        {
          "src": "icons/orc-logo-192.png",
          "sizes": "192x192"
        }
      ]
    }
  ]
}"""

with open('manifest.json', 'w', encoding='utf-8') as f:
    f.write(manifest_json)

print("✅ manifest.json créé")