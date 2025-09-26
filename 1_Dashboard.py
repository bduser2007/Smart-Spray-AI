import streamlit as st
import pandas as pd
import utils as utils
from PIL import Image

#For navigation Bar
st.markdown("# Dashboard 🛖")
st.sidebar.markdown("# Dashboard 🛖 ")

st.set_page_config(layout="wide", page_title = "Dashboard Page")

data_status = True 
try:
    data = utils.mock.copy()
except Exception:
    data_status = False

#Openning and saving images using Pillow library
dis_img = Image.open("/Users/sourodipbiswas/Desktop/SmartSprayAI_UI/Images/Rover_Image.png")
plot_image = Image.open("/Users/sourodipbiswas/Desktop/SmartSprayAI_UI/Images/Plot_Map.jpeg")

#Dividing my page
col1, col2, col3 = st.columns([2, 3, 2])

e = "Check for the file."
# Images / Visual Sugar 
with col1:
    if data_status== True:
        st.success("✅ Data loaded!")
        st.subheader("The Rover", divider= True)
    else:
        st.error(f"Failed to load mock data: {e}")
        st.stop()

    #Showcasing Images 
    st.image(dis_img, caption="AI Rover", use_container_width=True)
    st.image(plot_image, caption="Plot Map", use_container_width=True)


# 
with col2:

    # Alert message separately
    alert = utils.rover_status['Alert']
    if "normal" not in alert.lower():
        st.error(f"🚨 {alert}")
    else:
        st.success(alert)
    st.subheader("🚜 Rover Status", divider=True)
    rcol1, rcol2 = st.columns(2)
    with rcol1:
        utils.metric_tile("Task Status", utils.rover_status["Task Status"])
        utils.metric_tile("🔋 Battery", f"{utils.rover_status['Battery Level (%)']}%")
        utils.metric_tile("📍 Location", utils.rover_status['Location (GPS)'])
        utils.metric_tile("🚿 Water Tank", f"{utils.rover_status['Water Tank (%)']}%")

    with rcol2:
        utils.metric_tile("🏎️ Speed", f"{utils.rover_status['Speed (m/s)']} m/s")
        utils.metric_tile("📶 Connectivity", utils.rover_status['Connectivity'])
        utils.metric_tile("🔆 Solar Panel", utils.rover_status['Solar Panel'])
        utils.metric_tile("AI Optimization", utils.rover_status['AI'])



from datetime import datetime

with col3:
    st.success("✅ Weather Functional")
    st.subheader("Live Weather Data", divider=True)

    city_name = st.text_input("🌍 Type your city name", placeholder="Eg. Chittagong")

    if city_name.strip():  # only run if city name entered
        try:
            weather = utils.get_weather(city=city_name)

            if not weather or "error" in weather:
                raise ValueError(weather.get("error", "Unknown error fetching weather"))

            # Display weather icon if you want, uncomment and fix URL if needed
            # icon_url = f"http://openweathermap.org/img/wn/{weather['icon']}@2x.png"
            # st.image(icon_url, width=80)

            # Show metrics
            utils.metric_tile("🌡️ Temperature", f"{weather['temp']} °C")
            utils.metric_tile("💦 Humidity", f"{weather['humidity']}%")
            utils.metric_tile("📄 Description", weather['description'])

            # Timestamp
            st.caption(f"Last updated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')} for {city_name}")

        except Exception as e:
            st.error(f"❌ Failed to load weather details: {e}")

    else:
        st.info("Please enter a city name to fetch weather data.")



# streamlit run ./pages/1_Dashboard.py