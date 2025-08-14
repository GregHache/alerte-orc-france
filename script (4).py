# 6. README.md - Documentation du projet
readme_md = """# 🏰 Alerte Orc France

Application PWA (Progressive Web App) de signalement humoristique d'orcs pour la sécurité communautaire en France.

## 🎮 Concept

**Alerte Orc France** est une application fantastique et humoristique qui transforme le concept de signalement citoyen en jeu de rôle médiéval. Les utilisateurs deviennent des "Guetteurs" qui signalent différents types de "menaces orques" sur une carte interactive de la France.

### Types de menaces :
- 🧌👥 **Bande d'Orcs** - Plusieurs orcs en formation (danger élevé)
- 🧌 **Orc Solitaire** - Orc isolé (vigilance requise) 
- 🧌⚔️ **Orc Pillard** - Orc armé et dangereux
- 🍪💊 **Planque de Lembas Suspecte** - Point de deal humoristique

## 🚀 Fonctionnalités

### ✨ Interface
- **Thème médiéval** avec références au Seigneur des Anneaux
- **Carte interactive** utilisant OpenStreetMap et Leaflet
- **Géolocalisation** avec adresses précises
- **Design responsive** optimisé mobile et desktop

### 📱 PWA (Progressive Web App)
- **Installation sur écran d'accueil** (Android/iOS)
- **Fonctionnement hors-ligne** grâce au Service Worker
- **Cache intelligent** des cartes et ressources
- **Notifications natives**

### 🗺️ Cartographie Avancée
- **Tags précis** avec adresse et heure de détection
- **Expiration automatique** des signalements après 2 heures
- **Trajets des Bandes d'Orcs** - polylines reliant les signalements multiples
- **Légende interactive** expliquant les icônes

### 🛡️ Sécurité & Confidentialité
- **Aucune donnée personnelle** stockée
- **Signalements anonymisés** 
- **Références fantasy** pour éviter toute discrimination
- **Approche humoristique** et bienveillante

## 🛠️ Installation et Déploiement

### Prérequis
- Serveur web avec HTTPS (obligatoire pour PWA)
- Navigateurs modernes supportant les Service Workers

### Structure des fichiers
```
alerte-orc-france/
├── index.html              # Page principale
├── style.css               # Styles CSS
├── app.js                  # Application JavaScript
├── manifest.json           # Configuration PWA  
├── service-worker.js       # Service Worker (cache/offline)
├── icons/
│   ├── orc-logo-192.png   # Icône 192x192
│   └── orc-logo-512.png   # Icône 512x512
└── README.md              # Documentation
```

### Déploiement GitHub Pages

1. **Créer un dépôt GitHub**
   ```bash
   # Créer un nouveau dépôt sur github.com
   # Nommer par exemple : "alerte-orc-france"
   ```

2. **Uploader les fichiers**
   - Glisser-déposer tous les fichiers dans le dépôt
   - Respecter l'arborescence (dossier icons/)

3. **Activer GitHub Pages**
   - Aller dans Settings > Pages
   - Source: "Deploy from a branch"
   - Branch: main, folder: / (root)

4. **Accéder à l'application**
   ```
   https://votrenom.github.io/alerte-orc-france/
   ```

## 📱 Utilisation

### Installation Mobile
1. Ouvrir l'URL dans Chrome/Safari
2. "Ajouter à l'écran d'accueil" apparaît automatiquement
3. L'app s'installe comme une app native

### Signalement
1. Choisir le type de menace (4 boutons disponibles)
2. Ajouter un commentaire optionnel
3. Confirmer - le signalement apparaît sur la carte
4. Les autres utilisateurs voient le signalement en temps réel

### Carte Interactive
- **Clic sur marqueurs** : voir détails (adresse, heure, utilisateur)
- **Trajets rouges** : chemins des Bandes d'Orcs
- **Bouton 📍** : recentrer sur votre position
- **Expiration auto** : signalements disparaissent après 2h

## 🎨 Personnalisation

### Couleurs de menaces
```css
--color-groupe: #8B0000;     /* Rouge - Bande d'Orcs */
--color-solitaire: #2F4F2F;  /* Vert - Orc Solitaire */  
--color-pillard: #B8860B;    /* Or - Orc Pillard */
--color-lembas: #3B82F6;     /* Bleu - Planque Lembas */
```

### Ajout de nouveaux types
Modifier `app.js` section `threatTypes` :
```javascript
nouveauType: {
    icon: '🆕',
    color: '#FF6B6B', 
    name: 'Nouveau Type',
    description: 'Description du nouveau type'
}
```

## 🔧 Technologies Utilisées

- **HTML5** + **CSS3** (design responsive)
- **JavaScript ES6+** (logique applicative)
- **Leaflet.js** (cartographie interactive)
- **OpenStreetMap** (tuiles de carte gratuites)
- **Nominatim** (géocodage inverse/adresses)
- **PWA APIs** (Service Worker, Web App Manifest)

## 🌟 Fonctionnalités Avancées

### Mode Hors-ligne
- Cache automatique des ressources critiques
- Tuiles de carte sauvegardées (7 jours)
- Signalements stockés localement si pas de réseau
- Synchronisation automatique au retour de connexion

### Performances
- **Chargement initial** < 3 secondes
- **Installation PWA** < 2 MB total
- **Cache intelligent** évite rechargements inutiles
- **Optimisation mobile** (touch, responsive)

## 🎭 Philosophie du Projet

**Alerte Orc France** utilise l'humour et les références fantasy pour créer un espace sécurisé de signalement communautaire, évitant :

- ❌ Profilage ou discrimination
- ❌ Tensions sociales 
- ❌ Stigmatisation de groupes
- ✅ Approche ludique et fédératrice
- ✅ Références culturelles partagées (Tolkien)
- ✅ Communauté bienveillante

## 📄 Licence

Projet open-source à des fins éducatives et de démonstration technique.

## 🤝 Contribution

Les améliorations sont bienvenues ! Suggestions d'évolutions :

- 🌐 **Multilingue étendu** (allemand, italien, chinois...)
- 🎮 **Gamification** (niveaux, badges, points)  
- 💬 **Chat** entre guetteurs
- 📊 **Statistiques** anonymisées
- 🤖 **IA** de détection de patterns
- 🔔 **Notifications push** serveur

---

*Développé avec ⚔️ pour la défense humoristique de la Terre du Milieu - France* 🏰"""

with open('README.md', 'w', encoding='utf-8') as f:
    f.write(readme_md)

print("✅ README.md créé")

# Liste tous les fichiers créés
import os
files_created = [f for f in os.listdir('.') if f.endswith(('.html', '.css', '.js', '.json', '.md'))]
print(f"\n🎉 Tous les fichiers sont prêts pour GitHub :")
for i, file in enumerate(files_created, 1):
    print(f"   {i}. {file}")
    
print(f"\n📁 Structure du projet :")
print(f"   alerte-orc-france/")
for file in sorted(files_created):
    print(f"   ├── {file}")
print(f"   └── icons/")
print(f"       ├── orc-logo-192.png")
print(f"       └── orc-logo-512.png")

print(f"\n🚀 Prochaines étapes :")
print(f"   1. Créer le dossier 'icons' et y mettre les 2 images")
print(f"   2. Télécharger/copier tous ces fichiers")
print(f"   3. Les uploader sur GitHub")
print(f"   4. Activer GitHub Pages")
print(f"   5. Votre app sera en ligne ! 🎉")