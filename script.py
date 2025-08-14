# 2. style.css - Feuille de style
style_css = """/* Alerte Orc France - Styles */
* {
    margin: 0;
    padding: 0;
    box-sizing: border-box;
}

body {
    font-family: 'Cinzel', serif;
    background: linear-gradient(135deg, #f3f1ea, #e8e4d3);
    color: #333;
    line-height: 1.6;
}

/* Header médiéval */
.medieval-header {
    background: linear-gradient(135deg, #8B4513, #D2691E);
    color: white;
    padding: 1rem;
    box-shadow: 0 4px 8px rgba(0,0,0,0.3);
}

.header-content {
    display: flex;
    align-items: center;
    justify-content: center;
    gap: 1rem;
    margin-bottom: 1rem;
}

.header-logo {
    width: 64px;
    height: 64px;
    border-radius: 50%;
    border: 3px solid gold;
}

.title-section {
    text-align: center;
}

.app-title {
    font-size: 2rem;
    font-weight: bold;
    text-shadow: 2px 2px 4px rgba(0,0,0,0.5);
}

.app-subtitle {
    font-size: 1.2rem;
    opacity: 0.9;
}

.alert-banner {
    background: rgba(255,255,255,0.1);
    padding: 0.5rem;
    border-radius: 8px;
    text-align: center;
    border: 2px solid gold;
}

.flame-icon {
    font-size: 1.2rem;
    animation: flicker 2s infinite;
}

@keyframes flicker {
    0%, 100% { opacity: 1; }
    50% { opacity: 0.7; }
}

/* Sections principales */
.app-container {
    max-width: 1200px;
    margin: 0 auto;
    padding: 1rem;
    display: grid;
    grid-template-columns: 1fr;
    gap: 2rem;
}

.section-header {
    background: linear-gradient(90deg, #8B4513, #D2691E);
    color: white;
    padding: 1rem;
    border-radius: 8px 8px 0 0;
    text-align: center;
}

.section-header h2 {
    font-size: 1.5rem;
    text-shadow: 2px 2px 4px rgba(0,0,0,0.5);
}

/* Carte */
.map-section {
    background: white;
    border-radius: 8px;
    box-shadow: 0 4px 12px rgba(0,0,0,0.1);
    overflow: hidden;
}

.map-container {
    position: relative;
    height: 400px;
}

#map {
    width: 100%;
    height: 100%;
    border-radius: 0 0 8px 8px;
}

.map-controls {
    position: absolute;
    top: 10px;
    right: 10px;
    z-index: 1000;
}

.control-btn {
    background: #8B4513;
    border: none;
    color: white;
    width: 40px;
    height: 40px;
    border-radius: 50%;
    font-size: 1.2rem;
    cursor: pointer;
    box-shadow: 0 2px 8px rgba(0,0,0,0.3);
}

.control-btn:hover {
    background: #A0522D;
}

/* Boutons de signalement */
.report-section {
    background: white;
    border-radius: 8px;
    box-shadow: 0 4px 12px rgba(0,0,0,0.1);
    overflow: hidden;
}

.threat-buttons {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
    gap: 1rem;
    padding: 1rem;
}

.threat-btn {
    display: flex;
    align-items: center;
    gap: 1rem;
    padding: 1rem;
    border: 2px solid #ddd;
    border-radius: 8px;
    background: white;
    cursor: pointer;
    transition: all 0.3s ease;
}

.threat-btn:hover {
    transform: translateY(-2px);
    box-shadow: 0 4px 12px rgba(0,0,0,0.2);
}

.threat-btn--groupe:hover { border-color: #8B0000; }
.threat-btn--solitaire:hover { border-color: #2F4F2F; }
.threat-btn--pillard:hover { border-color: #B8860B; }
.threat-btn--lembas:hover { border-color: #3B82F6; }

.threat-icon {
    font-size: 2rem;
}

.threat-content {
    display: flex;
    flex-direction: column;
    gap: 0.25rem;
}

.threat-label {
    font-weight: bold;
    font-size: 1.1rem;
}

.threat-desc {
    font-size: 0.9rem;
    color: #666;
}

/* Légende */
.map-legend {
    position: fixed;
    bottom: 20px;
    right: 20px;
    background: white;
    padding: 1rem;
    border-radius: 8px;
    box-shadow: 0 4px 12px rgba(0,0,0,0.2);
    min-width: 200px;
    z-index: 1000;
}

.map-legend h3 {
    margin-bottom: 0.5rem;
    color: #8B4513;
    text-align: center;
}

.legend-items {
    display: flex;
    flex-direction: column;
    gap: 0.5rem;
}

.legend-item {
    display: flex;
    align-items: center;
    gap: 0.5rem;
    font-size: 0.9rem;
}

.legend-icon {
    font-size: 1.2rem;
}

.legend-line {
    width: 20px;
    height: 2px;
    background: #8B0000;
}

/* Modal */
.modal {
    position: fixed;
    top: 0;
    left: 0;
    width: 100%;
    height: 100%;
    background: rgba(0,0,0,0.5);
    z-index: 2000;
    display: flex;
    align-items: center;
    justify-content: center;
}

.modal.hidden {
    display: none;
}

.modal-content {
    background: white;
    padding: 2rem;
    border-radius: 12px;
    max-width: 400px;
    width: 90%;
}

.modal-content h3 {
    text-align: center;
    color: #8B4513;
    margin-bottom: 1rem;
}

.threat-preview {
    display: flex;
    align-items: center;
    gap: 1rem;
    margin-bottom: 1rem;
    padding: 1rem;
    background: #f8f8f8;
    border-radius: 8px;
}

#commentInput {
    width: 100%;
    height: 80px;
    padding: 0.5rem;
    border: 2px solid #ddd;
    border-radius: 8px;
    font-family: inherit;
    margin-bottom: 1rem;
}

.modal-actions {
    display: flex;
    gap: 1rem;
    justify-content: center;
}

.confirm-btn, .cancel-btn {
    padding: 0.75rem 1.5rem;
    border: none;
    border-radius: 8px;
    font-size: 1rem;
    cursor: pointer;
    transition: all 0.3s ease;
}

.confirm-btn {
    background: #8B4513;
    color: white;
}

.confirm-btn:hover {
    background: #A0522D;
}

.cancel-btn {
    background: #ccc;
    color: #333;
}

.cancel-btn:hover {
    background: #bbb;
}

/* Footer */
footer {
    text-align: center;
    padding: 2rem;
    color: #666;
    font-size: 0.9rem;
}

/* Responsive */
@media (max-width: 768px) {
    .app-title {
        font-size: 1.5rem;
    }
    
    .threat-buttons {
        grid-template-columns: 1fr;
    }
    
    .map-legend {
        position: static;
        margin-top: 1rem;
    }
    
    .header-content {
        flex-direction: column;
        gap: 0.5rem;
    }
    
    .header-logo {
        width: 48px;
        height: 48px;
    }
}"""

with open('style.css', 'w', encoding='utf-8') as f:
    f.write(style_css)

print("✅ style.css créé")