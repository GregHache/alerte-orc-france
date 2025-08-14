# 3. app.js - Script principal de l'application
app_js = """// Alerte Orc France - Application JavaScript

class AlerteOrcApp {
    constructor() {
        this.config = {
            franceCenter: { lat: 46.603354, lng: 1.888334 },
            parisCenter: { lat: 48.8566, lng: 2.3522 },
            threatTypes: {
                groupe: { 
                    icon: '🧌👥', 
                    color: '#8B0000',
                    name: 'Bande d\\'Orcs',
                    description: 'Plusieurs Orcs en formation - Danger mortel!'
                },
                solitaire: { 
                    icon: '🧌', 
                    color: '#2F4F2F',
                    name: 'Orc Solitaire',
                    description: 'Orc isolé - Vigilance requise'
                },
                pillard: { 
                    icon: '🧌⚔️', 
                    color: '#B8860B',
                    name: 'Orc Pillard',
                    description: 'Orc armé en maraude - Très dangereux'
                },
                lembas: {
                    icon: '🍪💊',
                    color: '#3B82F6',
                    name: 'Planque de Lembas Suspecte',
                    description: 'Point de deal de douceurs douteuses'
                }
            },
            expirationTime: 2 * 60 * 60 * 1000, // 2 heures
        };

        this.state = {
            reports: [],
            nextId: 1001,
            guardName: 'Guetteur_' + Math.floor(Math.random() * 1000),
            markers: new Map(),
            groupPaths: new Map()
        };

        this.map = null;
        this.markersLayer = null;
        this.pathsLayer = null;

        this.init();
    }

    init() {
        console.log('🏰 Initialisation d\\'Alerte Orc France');
        this.initMap();
        this.bindEvents();
        this.loadDemoData();
        this.updateThreatCounter();
        
        // Nettoyage automatique toutes les 5 minutes
        setInterval(() => this.cleanupExpiredReports(), 5 * 60 * 1000);
    }

    initMap() {
        // Initialiser la carte Leaflet
        this.map = L.map('map', {
            center: [this.config.parisCenter.lat, this.config.parisCenter.lng],
            zoom: 12,
            zoomControl: true
        });

        // Ajouter les tuiles OpenStreetMap
        L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png', {
            attribution: '© OpenStreetMap contributors',
            maxZoom: 18
        }).addTo(this.map);

        // Créer les layers pour markers et chemins
        this.markersLayer = L.layerGroup().addTo(this.map);
        this.pathsLayer = L.layerGroup().addTo(this.map);

        // Ajouter marqueur du guetteur
        this.addGuardMarker();
    }

    addGuardMarker() {
        const guardIcon = L.divIcon({
            className: 'guard-marker',
            html: '<div style="font-size:24px;text-shadow:2px 2px 4px rgba(0,0,0,0.5);">🛡️</div>',
            iconSize: [30, 30],
            iconAnchor: [15, 15]
        });

        L.marker([this.config.parisCenter.lat, this.config.parisCenter.lng], { 
            icon: guardIcon 
        }).addTo(this.map).bindPopup(`
            <div style="text-align:center;">
                <strong>🛡️ ${this.state.guardName}</strong><br>
                <span>Votre position de guet</span>
            </div>
        `);
    }

    bindEvents() {
        // Boutons de signalement
        document.querySelectorAll('.threat-btn').forEach(btn => {
            btn.addEventListener('click', (e) => {
                const threatType = e.currentTarget.getAttribute('data-type');
                this.showReportModal(threatType);
            });
        });

        // Bouton de recentrage
        document.getElementById('centerBtn').addEventListener('click', () => {
            this.map.setView([this.config.parisCenter.lat, this.config.parisCenter.lng], 15);
        });

        // Modal
        document.getElementById('confirmBtn').addEventListener('click', () => {
            this.confirmReport();
        });

        document.getElementById('cancelBtn').addEventListener('click', () => {
            this.hideReportModal();
        });
    }

    loadDemoData() {
        const demoReports = [
            {
                id: 301,
                type: 'groupe',
                lat: 48.8530,
                lng: 2.3499,
                timestamp: new Date(Date.now() - 30 * 60 * 1000).toISOString(),
                reporter: 'GuetteurParis1',
                comment: 'Groupe aperçu près de Notre-Dame'
            },
            {
                id: 302,
                type: 'groupe',
                lat: 48.8545,
                lng: 2.3520,
                timestamp: new Date(Date.now() - 15 * 60 * 1000).toISOString(),
                reporter: 'GuetteurParis2',
                comment: 'Même groupe se dirigeant vers l\\'île'
            },
            {
                id: 401,
                type: 'solitaire',
                lat: 48.8584,
                lng: 2.2945,
                timestamp: new Date(Date.now() - 45 * 60 * 1000).toISOString(),
                reporter: 'GuetteurTourEiffel',
                comment: 'Orc isolé près de la Tour Eiffel'
            },
            {
                id: 501,
                type: 'lembas',
                lat: 48.8606,
                lng: 2.3376,
                timestamp: new Date(Date.now() - 20 * 60 * 1000).toISOString(),
                reporter: 'GuetteurLouvre',
                comment: 'Activité suspecte près du Louvre'
            }
        ];

        demoReports.forEach(report => {
            this.addReport(report, false);
        });

        this.updateGroupPaths();
        console.log(`📊 ${demoReports.length} signalements de démo ajoutés`);
    }

    showReportModal(threatType) {
        const threat = this.config.threatTypes[threatType];
        if (!threat) return;

        document.getElementById('modalThreatIcon').textContent = threat.icon;
        document.getElementById('modalThreatName').textContent = threat.name;
        document.getElementById('modalThreatDesc').textContent = threat.description;
        document.getElementById('commentInput').value = '';

        this.pendingReportType = threatType;
        document.getElementById('confirmModal').classList.remove('hidden');
    }

    hideReportModal() {
        document.getElementById('confirmModal').classList.add('hidden');
        this.pendingReportType = null;
    }

    async confirmReport() {
        if (!this.pendingReportType) return;

        const comment = document.getElementById('commentInput').value.trim();
        
        const newReport = {
            id: this.state.nextId++,
            type: this.pendingReportType,
            lat: this.config.parisCenter.lat + (Math.random() - 0.5) * 0.01,
            lng: this.config.parisCenter.lng + (Math.random() - 0.5) * 0.01,
            timestamp: new Date().toISOString(),
            reporter: this.state.guardName,
            comment: comment || ''
        };

        this.addReport(newReport);
        this.showNotification('Par la barbe de Gimli, votre avis est enregistré!', 'success');
        this.hideReportModal();
    }

    addReport(report, showNotification = true) {
        this.state.reports.push(report);
        this.addReportMarker(report);
        
        if (report.type === 'groupe') {
            this.updateGroupPaths();
        }
        
        this.updateThreatCounter();
        
        if (showNotification) {
            const threat = this.config.threatTypes[report.type];
            this.showNotification(`Nouveau ${threat.name} signalé!`, 'info');
        }
    }

    async addReportMarker(report) {
        const threat = this.config.threatTypes[report.type];
        if (!threat) return;

        const markerIcon = L.divIcon({
            className: 'threat-marker',
            html: `<div style="background-color: ${threat.color}; color: white; border-radius: 50%; width: 30px; height: 30px; display: flex; align-items: center; justify-content: center; font-size: 16px; border: 2px solid white; box-shadow: 0 2px 8px rgba(0,0,0,0.3);">${threat.icon}</div>`,
            iconSize: [30, 30],
            iconAnchor: [15, 15]
        });

        const marker = L.marker([report.lat, report.lng], { icon: markerIcon });
        
        const address = await this.getAddress(report.lat, report.lng);
        const timeStr = this.formatTime(new Date(report.timestamp));
        
        const popupContent = `
            <div style="text-align: center;">
                <div style="font-size: 20px; margin-bottom: 8px;">${threat.icon}</div>
                <strong>${threat.name}</strong><br>
                <div style="margin: 8px 0;">
                    <div>📍 ${address}</div>
                    <div>🕒 ${timeStr}</div>
                    <div>👤 ${report.reporter}</div>
                    ${report.comment ? `<div>💬 ${report.comment}</div>` : ''}
                </div>
                <div style="font-size: 12px; color: #666;">
                    ⏱️ Expire dans ${this.getTimeToExpiry(report.timestamp)}
                </div>
            </div>
        `;

        marker.bindPopup(popupContent);
        marker.addTo(this.markersLayer);
        this.state.markers.set(report.id, marker);
    }

    async getAddress(lat, lng) {
        try {
            const response = await fetch(
                `https://nominatim.openstreetmap.org/reverse?format=json&lat=${lat}&lon=${lng}&addressdetails=1&accept-language=fr`
            );
            
            if (response.ok) {
                const data = await response.json();
                const addr = data.address || {};
                
                const road = addr.road || addr.pedestrian || '';
                const houseNumber = addr.house_number || '';
                const city = addr.city || addr.town || addr.village || 'Paris';
                
                return `${houseNumber} ${road}, ${city}`.trim().replace(/^,/, '');
            }
        } catch (error) {
            console.log('Erreur geocoding:', error);
        }
        
        return 'Adresse non disponible';
    }

    updateGroupPaths() {
        this.pathsLayer.clearLayers();
        this.state.groupPaths.clear();

        const groupReports = this.state.reports
            .filter(r => r.type === 'groupe')
            .sort((a, b) => new Date(a.timestamp) - new Date(b.timestamp));

        if (groupReports.length > 1) {
            const coordinates = groupReports.map(r => [r.lat, r.lng]);
            const polyline = L.polyline(coordinates, {
                color: '#8B0000',
                weight: 4,
                opacity: 0.8,
                dashArray: '10, 5'
            });

            polyline.bindPopup(`
                <div style="text-align: center;">
                    <strong>🧌👥 Trajet de Bande d'Orcs</strong><br>
                    ${groupReports.length} signalements reliés<br>
                    <small>Du ${this.formatTime(new Date(groupReports[0].timestamp))} au ${this.formatTime(new Date(groupReports[groupReports.length - 1].timestamp))}</small>
                </div>
            `);

            polyline.addTo(this.pathsLayer);
        }
    }

    cleanupExpiredReports() {
        const now = new Date();
        let removedCount = 0;

        this.state.reports = this.state.reports.filter(report => {
            const reportTime = new Date(report.timestamp);
            const isExpired = (now - reportTime) > this.config.expirationTime;

            if (isExpired) {
                const marker = this.state.markers.get(report.id);
                if (marker) {
                    this.markersLayer.removeLayer(marker);
                    this.state.markers.delete(report.id);
                }
                removedCount++;
            }

            return !isExpired;
        });

        if (removedCount > 0) {
            this.updateGroupPaths();
            this.updateThreatCounter();
            console.log(`🧹 ${removedCount} signalement(s) expiré(s) supprimé(s)`);
        }
    }

    updateThreatCounter() {
        const activeCount = this.state.reports.length;
        document.getElementById('activeThreats').textContent = activeCount;
    }

    formatTime(date) {
        return date.toLocaleTimeString('fr-FR', {
            hour: '2-digit',
            minute: '2-digit'
        });
    }

    getTimeToExpiry(timestamp) {
        const now = new Date();
        const reportTime = new Date(timestamp);
        const timeLeft = this.config.expirationTime - (now - reportTime);
        
        if (timeLeft <= 0) return 'Expiré';
        
        const hours = Math.floor(timeLeft / (60 * 60 * 1000));
        const minutes = Math.floor((timeLeft % (60 * 60 * 1000)) / (60 * 1000));
        
        if (hours > 0) {
            return `${hours}h ${minutes}min`;
        } else {
            return `${minutes}min`;
        }
    }

    showNotification(message, type = 'info') {
        const notification = document.createElement('div');
        notification.style.cssText = `
            position: fixed;
            top: 20px;
            right: 20px;
            background: white;
            border-radius: 8px;
            padding: 1rem;
            box-shadow: 0 4px 12px rgba(0,0,0,0.2);
            z-index: 10000;
            max-width: 300px;
            border-left: 4px solid ${type === 'success' ? '#10B981' : type === 'warning' ? '#F59E0B' : '#3B82F6'};
            transform: translateX(100%);
            transition: transform 0.3s ease;
        `;
        
        const icons = {
            success: '✅',
            warning: '⚠️',
            error: '❌',
            info: 'ℹ️'
        };
        
        notification.innerHTML = `
            <div style="display: flex; align-items: center; gap: 8px;">
                <span style="font-size: 1.2rem;">${icons[type] || icons.info}</span>
                <span>${message}</span>
            </div>
        `;
        
        document.body.appendChild(notification);
        
        setTimeout(() => notification.style.transform = 'translateX(0)', 100);
        
        setTimeout(() => {
            notification.style.transform = 'translateX(100%)';
            setTimeout(() => {
                if (notification.parentNode) {
                    notification.parentNode.removeChild(notification);
                }
            }, 300);
        }, 4000);
    }
}

// Initialiser l'application
document.addEventListener('DOMContentLoaded', () => {
    new AlerteOrcApp();
});"""

with open('app.js', 'w', encoding='utf-8') as f:
    f.write(app_js)

print("✅ app.js créé")