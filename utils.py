import pandas as pd
import requests
import streamlit as st

mock = pd.read_csv("/Users/sourodipbiswas/Desktop/SmartSprayAI_UI/Data/AI_Rover_Training_Data_1000.csv")

API_KEY = "e5aa92b3760c0b47c2c54c4ac22b5a16"

@st.cache_data(ttl=600)  # cache for 10 mins / 600 seconds 
def get_weather(city="Dhaka", units="metric"):
    url = "https://api.openweathermap.org/data/2.5/weather"
    params = {
        "q": city,
        "appid": API_KEY,
        "units": units
    }
    try:
        response = requests.get(url, params=params)
        response.raise_for_status()
        data = response.json()
        weather_info = {
            "temp": data["main"]["temp"],
            "humidity": data["main"]["humidity"],
            "description": data["weather"][0]["description"].capitalize(),
            "icon": data["weather"][0]["icon"]
        }
        return weather_info
    except Exception:
        return {"error": str("There might be an error. Check city name and try again. ")}



rover_status = {
    "Battery Level (%)": 87,
    "Location (GPS)": "23.8103° N, 90.4125° E",
    "Speed (m/s)": 0.47,
    "Connectivity": "LAN - Stable",
    "Alert": "✅ All systems normal",
    "Water Tank (%)": 80, 
    "Solar Panel": "Good - Functional",
    "Task Status" : "Spraying",
    "AI" : "Active"
}

def metric_tile(title, value, blur=10, opacity=0.15):
    st.markdown(f"""
        <div style="
            background: rgba(255, 255, 255, {opacity});
            backdrop-filter: blur({blur}px);
            -webkit-backdrop-filter: blur({blur}px);
            border-radius: 16px;
            border: 1px solid rgba(255, 255, 255, 0.2);
            padding: 20px 30px;
            margin-bottom: 16px;
            box-shadow: 0 8px 24px rgba(0,0,0,0.25);
            text-align: center;
        ">
            <h5 style="color: #ffffff; margin-bottom: 8px; font-size: 18px; font-weight: 600;">
                {title}
            </h5>
            <h2 style="color: #ffffff; margin-top: 0px; font-size: 32px; font-weight: bold;">
                {value}
            </h2>
        </div>
    """, unsafe_allow_html=True)





