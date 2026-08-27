import os
import requests
import streamlit as st
from dotenv import load_dotenv


# ============================================================
# LOAD ENVIRONMENT VARIABLES
# ============================================================

load_dotenv()

OPENWEATHER_API_KEY = os.getenv("OPENWEATHER_API_KEY")


# ============================================================
# PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="Flood Risk Prediction System",
    page_icon="🌊",
    layout="wide"
)


# ============================================================
# CUSTOM CSS
# ============================================================

st.markdown(
    """
    <style>

    .main-title {
        font-size: 42px;
        font-weight: bold;
        text-align: center;
        margin-bottom: 10px;
    }

    .subtitle {
        text-align: center;
        font-size: 18px;
        color: #666;
        margin-bottom: 30px;
    }

    .risk-high {
        background-color: #ff4b4b;
        color: white;
        padding: 20px;
        border-radius: 10px;
        text-align: center;
        font-size: 30px;
        font-weight: bold;
    }

    .risk-medium {
        background-color: #ffa500;
        color: white;
        padding: 20px;
        border-radius: 10px;
        text-align: center;
        font-size: 30px;
        font-weight: bold;
    }

    .risk-low {
        background-color: #2e8b57;
        color: white;
        padding: 20px;
        border-radius: 10px;
        text-align: center;
        font-size: 30px;
        font-weight: bold;
    }

    </style>
    """,
    unsafe_allow_html=True
)


# ============================================================
# TITLE
# ============================================================

st.markdown(
    '<div class="main-title">🌊 Flood Risk Prediction System</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'Weather + River + Geographic Data for Flood Risk Assessment'
    '</div>',
    unsafe_allow_html=True
)


# ============================================================
# WEATHER FUNCTION
# ============================================================

def get_weather(latitude, longitude):

    if not OPENWEATHER_API_KEY:
        return {
            "error": "OPENWEATHER_API_KEY is not configured."
        }

    url = "https://api.openweathermap.org/data/2.5/weather"

    params = {
        "lat": latitude,
        "lon": longitude,
        "appid": OPENWEATHER_API_KEY,
        "units": "metric"
    }

    try:

        response = requests.get(
            url,
            params=params,
            timeout=10
        )

        if response.status_code != 200:
            return {
                "error": f"Weather API error: {response.status_code}"
            }

        data = response.json()

        return {
            "temperature": data["main"]["temp"],
            "humidity": data["main"]["humidity"],
            "pressure": data["main"]["pressure"],
            "rainfall": data.get("rain", {}).get("1h", 0),
            "weather": data["weather"][0]["description"],
            "wind_speed": data["wind"]["speed"]
        }

    except requests.RequestException as e:

        return {
            "error": f"Weather request failed: {str(e)}"
        }


# ============================================================
# RIVER DATABASE
# ============================================================

RIVER_DATABASE = {

    "Bagmati": {
        "current_level": 4.2,
        "danger_level": 5.0,
        "warning_level": 4.0,
        "discharge": 620
    },

    "Koshi": {
        "current_level": 5.8,
        "danger_level": 6.5,
        "warning_level": 5.5,
        "discharge": 1200
    },

    "Narayani": {
        "current_level": 4.7,
        "danger_level": 5.5,
        "warning_level": 4.5,
        "discharge": 850
    }
}


# ============================================================
# RIVER ANALYSIS
# ============================================================

def get_river_data(river_name):

    data = RIVER_DATABASE[river_name]

    current = data["current_level"]
    warning = data["warning_level"]
    danger = data["danger_level"]

    if current >= danger:
        risk = "HIGH"

    elif current >= warning:
        risk = "MEDIUM"

    else:
        risk = "LOW"

    return {
        "river": river_name,
        "current_level": current,
        "warning_level": warning,
        "danger_level": danger,
        "discharge": data["discharge"],
        "risk": risk
    }


# ============================================================
# SATELLITE / GIS PLACEHOLDER
# ============================================================

def get_gis_data(latitude, longitude):

    # Placeholder values.
    # Replace these later with DEM / Sentinel / Earth Engine data.

    return {
        "elevation": 1320,
        "land_cover": "urban",
        "impervious_surface": 68,
        "soil_moisture": 70,
        "flood_detected": False,
        "flooded_area": 0.0
    }


# ============================================================
# FLOOD PREDICTION
# ============================================================

def calculate_flood_risk(
    rainfall,
    river_level,
    river_discharge,
    humidity,
    elevation,
    soil_moisture,
    land_cover
):

    risk_score = 0

    # --------------------------------------------------------
    # Rainfall
    # --------------------------------------------------------

    if rainfall > 20:
        risk_score += 30

    elif rainfall > 10:
        risk_score += 15

    # --------------------------------------------------------
    # River Level
    # --------------------------------------------------------

    if river_level > 5:
        risk_score += 30

    elif river_level > 4:
        risk_score += 15

    # --------------------------------------------------------
    # River Discharge
    # --------------------------------------------------------

    if river_discharge > 1000:
        risk_score += 20

    # --------------------------------------------------------
    # Humidity
    # --------------------------------------------------------

    if humidity > 85:
        risk_score += 10

    # --------------------------------------------------------
    # Soil Moisture
    # --------------------------------------------------------

    if soil_moisture > 80:
        risk_score += 10

    # --------------------------------------------------------
    # Risk Classification
    # --------------------------------------------------------

    if risk_score >= 60:

        risk = "HIGH"

    elif risk_score >= 30:

        risk = "MEDIUM"

    else:

        risk = "LOW"

    probability = min(
        risk_score / 100,
        0.99
    )

    return {
        "risk_score": risk_score,
        "flood_probability": probability,
        "risk_level": risk
    }


# ============================================================
# SIDEBAR
# ============================================================

st.sidebar.header("📍 Location")

latitude = st.sidebar.number_input(
    "Latitude",
    value=27.7172,
    format="%.4f"
)

longitude = st.sidebar.number_input(
    "Longitude",
    value=85.3240,
    format="%.4f"
)

st.sidebar.header("🌊 River")

river_name = st.sidebar.selectbox(
    "Select River",
    list(RIVER_DATABASE.keys())
)


# ============================================================
# PREDICT BUTTON
# ============================================================

predict_button = st.sidebar.button(
    "🔍 Predict Flood Risk",
    use_container_width=True
)


# ============================================================
# MAIN APPLICATION
# ============================================================

if predict_button:

    with st.spinner("Collecting environmental data..."):

        # ----------------------------------------------------
        # WEATHER
        # ----------------------------------------------------

        weather = get_weather(
            latitude,
            longitude
        )

        if "error" in weather:

            st.error(weather["error"])
            st.stop()

        # ----------------------------------------------------
        # RIVER
        # ----------------------------------------------------

        river = get_river_data(
            river_name
        )

        # ----------------------------------------------------
        # GIS / SATELLITE
        # ----------------------------------------------------

        gis = get_gis_data(
            latitude,
            longitude
        )

        # ----------------------------------------------------
        # FLOOD PREDICTION
        # ----------------------------------------------------

        prediction = calculate_flood_risk(

            rainfall=weather["rainfall"],

            river_level=river["current_level"],

            river_discharge=river["discharge"],

            humidity=weather["humidity"],

            elevation=gis["elevation"],

            soil_moisture=gis["soil_moisture"],

            land_cover=gis["land_cover"]
        )

    # ========================================================
    # LOCATION
    # ========================================================

    st.subheader("📍 Location")

    location_col1, location_col2 = st.columns(2)

    with location_col1:

        st.metric(
            "Latitude",
            f"{latitude:.4f}"
        )

    with location_col2:

        st.metric(
            "Longitude",
            f"{longitude:.4f}"
        )

    # ========================================================
    # WEATHER
    # ========================================================

    st.subheader("🌤️ Weather Information")

    col1, col2, col3, col4 = st.columns(4)

    with col1:

        st.metric(
            "Temperature",
            f"{weather['temperature']:.1f} °C"
        )

    with col2:

        st.metric(
            "Humidity",
            f"{weather['humidity']} %"
        )

    with col3:

        st.metric(
            "Rainfall",
            f"{weather['rainfall']} mm/h"
        )

    with col4:

        st.metric(
            "Wind Speed",
            f"{weather['wind_speed']} m/s"
        )

    st.info(
        f"Current weather: {weather['weather'].title()}"
    )

    # ========================================================
    # RIVER INFORMATION
    # ========================================================

    st.subheader(
        f"🌊 {river_name} River Information"
    )

    col1, col2, col3, col4 = st.columns(4)

    with col1:

        st.metric(
            "Current Level",
            f"{river['current_level']} m"
        )

    with col2:

        st.metric(
            "Warning Level",
            f"{river['warning_level']} m"
        )

    with col3:

        st.metric(
            "Danger Level",
            f"{river['danger_level']} m"
        )

    with col4:

        st.metric(
            "Discharge",
            f"{river['discharge']} m³/s"
        )

    if river["risk"] == "HIGH":

        st.error(
            "⚠️ River level is at HIGH flood risk."
        )

    elif river["risk"] == "MEDIUM":

        st.warning(
            "⚠️ River level indicates MEDIUM flood risk."
        )

    else:

        st.success(
            "✅ River level is currently LOW risk."
        )

    # ========================================================
    # GIS / SATELLITE
    # ========================================================

    st.subheader("🛰️ Geographic & Satellite Information")

    col1, col2, col3, col4 = st.columns(4)

    with col1:

        st.metric(
            "Elevation",
            f"{gis['elevation']} m"
        )

    with col2:

        st.metric(
            "Soil Moisture",
            f"{gis['soil_moisture']} %"
        )

    with col3:

        st.metric(
            "Flooded Area",
            f"{gis['flooded_area']} km²"
        )

    with col4:

        st.metric(
            "Impervious Surface",
            f"{gis['impervious_surface']} %"
        )

    st.write(
        f"**Land Cover:** {gis['land_cover'].title()}"
    )

    # ========================================================
    # FINAL FLOOD PREDICTION
    # ========================================================

    st.subheader("🚨 Flood Risk Prediction")

    risk = prediction["risk_level"]

    probability = prediction["flood_probability"]

    score = prediction["risk_score"]

    if risk == "HIGH":

        st.markdown(
            '<div class="risk-high">'
            '🚨 HIGH FLOOD RISK'
            '</div>',
            unsafe_allow_html=True
        )

    elif risk == "MEDIUM":

        st.markdown(
            '<div class="risk-medium">'
            '⚠️ MEDIUM FLOOD RISK'
            '</div>',
            unsafe_allow_html=True
        )

    else:

        st.markdown(
            '<div class="risk-low">'
            '✅ LOW FLOOD RISK'
            '</div>',
            unsafe_allow_html=True
        )

    st.write("")

    col1, col2 = st.columns(2)

    with col1:

        st.metric(
            "Risk Score",
            f"{score}/100"
        )

    with col2:

        st.metric(
            "Flood Probability",
            f"{probability * 100:.1f}%"
        )

    st.progress(
        probability
    )

    # ========================================================
    # DATA SUMMARY
    # ========================================================

    st.subheader("📊 Prediction Data")

    summary = {
        "Rainfall (mm/h)": weather["rainfall"],
        "Humidity (%)": weather["humidity"],
        "River Level (m)": river["current_level"],
        "River Discharge (m³/s)": river["discharge"],
        "Elevation (m)": gis["elevation"],
        "Soil Moisture (%)": gis["soil_moisture"],
        "Land Cover": gis["land_cover"],
    }

    st.table(summary)


# ============================================================
# INITIAL MESSAGE
# ============================================================

else:

    st.info(
        "👈 Enter the location and select a river, "
        "then click **Predict Flood Risk**."
    )

    st.markdown(
        """
        ### How this system works

        **1. Weather Agent**
        - Temperature
        - Rainfall
        - Humidity
        - Wind speed

        **2. River Agent**
        - River level
        - Warning level
        - Danger level
        - River discharge

        **3. Satellite/GIS Agent**
        - Elevation
        - Land cover
        - Soil moisture
        - Flooded area

        **4. Flood Prediction Agent**
        - Combines environmental information
        - Calculates a flood risk score
        - Produces LOW / MEDIUM / HIGH risk

        **Note:** The current application uses a temporary
        rule-based prediction system. Your Random Forest model
        can replace this once you train it with your flood dataset.
        """
    )