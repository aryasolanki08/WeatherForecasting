print(": Ganeshay Namah :")
import requests
import streamlit as st
import pandas as pd
import json
from cities import GUJARAT_CITIES
import plotly.express as px
import plotly.io as pio


st.set_page_config(page_title="Gujarat Weather", page_icon="🌤️", layout="wide")
st.markdown("""
    <style>
        .stApp {
            background: linear-gradient(160deg, #87CEEB 0%, #98D4E8 30%, #B0DEF0 60%, #E0F4FF 100%);
            color: #0a2540;
        }

        [data-testid="stSelectbox"] > div > div {
            background-color: #ffffff99 !important;
            border: 1px solid #4a90d9 !important;
            border-radius: 10px !important;
            color: #0a2540 !important;
        }

        [data-testid="stMetric"] {
            background: linear-gradient(135deg, #ffffffcc, #dff0facc);
            border: 1px solid #4a90d955;
            border-radius: 14px;
            padding: 16px 20px;
            box-shadow: 0 4px 16px #4a90d922;
        }
        [data-testid="stMetricLabel"] {
            color: #1a6fa8 !important;
            font-size: 0.78rem !important;
            letter-spacing: 0.06em;
            text-transform: uppercase;
        }
        [data-testid="stMetricValue"] {
            color: #0a2540 !important;
            font-size: 1.7rem !important;
            font-weight: 700 !important;
        }

        h1, h2, h3 {
            color: #0a4a7c !important;
            letter-spacing: 0.03em;
        }

        [data-testid="stDataFrame"] {
            border: 1px solid #4a90d944;
            border-radius: 12px;
        }

        ::-webkit-scrollbar { width: 6px; }
        ::-webkit-scrollbar-track { background: #dff0fa; }
        ::-webkit-scrollbar-thumb { background: #4a90d9; border-radius: 10px; }
            
        [data-testid="stMetric"] {
            background: linear-gradient(135deg, #ffffffcc, #dff0facc);
            border: 1px solid #4a90d977;
            border-radius: 14px;
            padding: 16px 20px;
            box-shadow: 0 0 12px #4a90d955, 0 0 24px #87ceeb33, 0 4px 16px #4a90d922;
            transition: box-shadow 0.3s ease;
        }
        [data-testid="stMetric"]:hover {
            box-shadow: 0 0 20px #4a90d999, 0 0 40px #87ceeb55;
        }
    </style>
""", unsafe_allow_html=True)

st.markdown("<h1 style='text-align:center;'>🌤️ Gujarat Weather Dashboard</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align:center; color:#1a6fa8; font-size:15px; font-weight:500;'>Real-time weather & 5-day forecast for cities across Gujarat</p>", unsafe_allow_html=True)
st.markdown("---")

left, mid, right = st.columns([1, 2, 1])
with mid:
    city = st.selectbox("📍 Select a City in Gujarat", list(GUJARAT_CITIES.keys()))

lat = GUJARAT_CITIES[city]["lat"]
lon = GUJARAT_CITIES[city]["lon"]
key = "232abe513708d05ca5ef6e0cbae153cc"
url = f"https://api.openweathermap.org/data/2.5/weather?lat={lat}&lon={lon}&appid={key}"

data = requests.get(url).json()

city_name = data["name"]
country = data["sys"]["country"]
temperature = round(data["main"]["temp"] - 273, 2)
feels_like = round(data["main"]["feels_like"] - 273, 2)
description = data["weather"][0]["description"]
humidity = data["main"]["humidity"]
pressure = data["main"]["pressure"]
wind_speed = round(data["wind"]["speed"] * 3.6, 2)
temp_min = round(data["main"]["temp_min"] - 273, 2)
temp_max = round(data["main"]["temp_max"] - 273, 2)
icon_code = data["weather"][0]["icon"]
icon_url = f"https://openweathermap.org/img/wn/{icon_code}@2x.png"

st.markdown("---")
st.markdown(f"<h3 style='text-align:center;'>📌 Current Weather — {city_name}, {country}</h3>", unsafe_allow_html=True)
st.markdown("<br>", unsafe_allow_html=True)


col1, col2, col3, col4 = st.columns(4)
col1.metric("🌡️ Temperature", f"{temperature} °C")
col2.metric("🤔 Feels Like", f"{feels_like} °C")
col3.metric("💧 Humidity", f"{humidity} %")
col4.metric("🔵 Pressure", f"{pressure} hPa")
col5, col6, col7, col8 = st.columns(4)
col5.metric("💨 Wind Speed", f"{wind_speed} km/h")
col6.metric("🌡️ Min Temp", f"{temp_min} °C")
col7.metric("🌡️ Max Temp", f"{temp_max} °C")
col8.metric("🌍 Country", f"{country}")

st.markdown("---")

url2 = f"https://api.openweathermap.org/data/2.5/forecast?lat={lat}&lon={lon}&appid={key}"
data2 = requests.get(url2).json()

st.markdown("<h3>📅 5-Day Forecast — Every 3 Hours</h3>", unsafe_allow_html=True)

values = []
for i in data2["list"]:
    tempr = round(i["main"]["temp"] - 273, 2)
    f_l = round(i["main"]["feels_like"] - 273, 2)
    des = i["weather"][0]["description"]
    date = i["dt_txt"].split(" ")[0]
    time = i["dt_txt"].split(" ")[1]
    humidity = i["main"]["humidity"]
    wind = round(i["wind"]["speed"] * 3.6, 2)
    clouds = i["clouds"]["all"]
    values.append({"Date": date, "Time": time, "Temperature (°C)": tempr, "Feels_like (°C)": f_l, "Description": des, "Humidity (%)": humidity, "Wind (km/h)": wind, "Cloud Cover (%)": clouds})

df = pd.DataFrame(values)
st.dataframe(df, height=300, use_container_width=True)

st.markdown("---")
st.markdown("<h3>📊 Forecast Charts</h3>", unsafe_allow_html=True)

df["DateTime"] = pd.to_datetime(df["Date"].astype(str) + " " + df["Time"].astype(str))

CHART_STYLE = dict(
    template="plotly_white",
    paper_bgcolor="rgba(255,255,255,0.4)",
    plot_bgcolor="rgba(223,240,250,0.6)",
    font=dict(color="#0a2540")
)
temp_chart = px.bar(df, x="DateTime", y="Temperature (°C)", title="5-Day Temperature Trend", labels={"Temperature (°C)": "Temp (°C)", "DateTime": "Date & Time"})
temp_chart.update_layout(**CHART_STYLE)

humidity_chart = px.bar(df, x="DateTime", y="Humidity (%)", title="Humidity Over 5 Days", labels={"Humidity (%)": "Humidity (%)", "DateTime": "Date & Time"})
humidity_chart.update_layout(**CHART_STYLE)

wind_chart = px.line(df, x="DateTime", y="Wind (km/h)", title="Wind Speed Over 5 Days", labels={"Wind (km/h)": "Speed (km/h)", "DateTime": "Date & Time"})
wind_chart.update_layout(**CHART_STYLE)

pie_chart = px.pie(df, names="Description", title="Weather Condition Breakdown (5 Days)")
pie_chart.update_layout(**CHART_STYLE)

col1, col2 = st.columns(2)
with col1:
    st.plotly_chart(temp_chart, use_container_width=True)
with col2:
    st.plotly_chart(humidity_chart, use_container_width=True)

col3, col4 = st.columns(2)
with col3:
    st.plotly_chart(wind_chart, use_container_width=True)
with col4:
    st.plotly_chart(pie_chart, use_container_width=True)

st.markdown("---")
st.markdown("<p style='text-align:center;color:#1e4d6b;font-size:13px;'>Built by Arya S Solanki ❤️</p>", unsafe_allow_html=True)