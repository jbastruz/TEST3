
import streamlit as st
from streamlit_folium import st_folium
import folium
import requests
from PIL import Image
from io import BytesIO
import time

st.set_page_config(layout="wide")
st.title("Dashboard Météo Interactif")

API_KEY = st.secrets["weather_api_key"] if "weather_api_key" in st.secrets else ""
BASE_URL = "https://weather.visualcrossing.com/VisualCrossingWebServices/rest/services/timeline/"

# Map par défaut centrée sur la Suisse
center = [46.8182, 8.2275]
map = folium.Map(location=center, zoom_start=6)

# Let user select a location on the map
def pick_location():
    st.write("Cliquez sur la carte pour choisir un emplacement.")
    m = folium.Map(location=center, zoom_start=6)
    loc = st_folium(m, width=800, height=500, returned_objects=["last_clicked"])
    if loc and loc["last_clicked"]:
        lat, lon = loc["last_clicked"]['lat'], loc["last_clicked"]['lng']
        return lat, lon
    return None, None

lat, lon = pick_location()

if lat and lon:
    st.subheader(f"Infos météo pour ({lat:.2f}, {lon:.2f})")
    city = None  # Option pour réverver la recherche de la ville
    url = f"{BASE_URL}{lat},{lon}?unitGroup=metric&lang=fr&key={API_KEY}&contentType=json"
    r = requests.get(url)
    if r.status_code == 200:
        data = r.json()
        current = data.get('currentConditions', {})
        st.write(f"**Température :** {current.get('temp', 'NA')}°C")
        st.write(f"**Humidité :** {current.get('humidity', 'NA')}%")
        st.write(f"**Conditions :** {current.get('conditions', '')}")

        # Petit delay anim
        st.progress(70, "Chargement des images et détails...")
        time.sleep(1)

        # Détail du lieu
        st.info(f"Coordonnées: {lat:.4f}, {lon:.4f}")

        # Image du lieu (staticmap.openstreetmap ou unsplash via requête)
        try:
            img_url = f"https://static-maps.yandex.ru/1.x/?ll={lon},{lat}&size=450,250&z=10&l=map"
            image = Image.open(BytesIO(requests.get(img_url).content))
            st.image(image, caption="Aperçu cartographique")
        except Exception:
            st.write("Impossible d'afficher la carte / image.")

        # Plus de détails dans un popup (simulateur)
        if st.button("Détails avancés / Animations météo"):
            with st.expander("Popup des détails et animations météo", expanded=True):
                st.write("**Température max :**", current.get("tempmax", "NA"), "°C")
                st.write("**Température min :**", current.get("tempmin", "NA"), "°C")
                st.write("**Vent :**", current.get("windspeed", "NA"), "km/h")
                st.write("Animation météo :")
                st.image("https://openweathermap.org/img/wn/" + current.get("icon", "01d") + "@4x.png", caption=current.get("conditions", ""))
                st.write("Lieu :", data.get("resolvedAddress", "inconnu"))
    else:
        st.error("Erreur d'accès à l'API Météo. Clé absente ou limite atteinte.")
else:
    st.info("Veuillez d'abord choisir un point sur la carte.")
