
# Dashboard Météo Interactif

Cette application Streamlit permet de visualiser la météo d'un lieu de votre choix sur une carte interactive. Cliquez sur la carte et obtenez :
- Les infos météo live (température, humidité, conditions)
- Des animations météo
- Des détails et images du lieu dans un popup/expander

## Installation et lancement

```
git clone <repo_github>
cd TEST3
pip install -r requirements.txt
streamlit run app.py
```

**Pour la météo live, renseignez une clé API Visual Crossing dans `.streamlit/secrets.toml`** :

```toml
weather_api_key = "VOTRE_CLE_API_VISUAL_CROSSING"
```

## Fonctionnement technique
- Carte interactive (folium)
- Données météo live (Visual Crossing API)
- Images du lieu (OpenStreetMap/Yandex Static Map)
- Popup animé via expander et Streamlit

## Auteur
Jean-Baptiste ASTRUZ
