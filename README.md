# 🌤️ Gujarat Weather Dashboard

A real-time weather dashboard built with Python and Streamlit that shows current weather and 5-day forecast for all major cities across Gujarat, India.


## 🚀 Features

- 🌡️ Real-time current weather for 70+ Gujarat cities
- 📅 5-day forecast with 3-hour intervals
- 📊 Interactive charts — Temperature, Humidity, Wind Speed, Condition Breakdown
- 🗺️ City selection from a complete Gujarat cities dictionary with lat/lon coordinates
- ☀️ Daytime sky-themed UI with glowing metric cards
- 📋 Detailed forecast table with all weather parameters

## 🛠️ Tech Stack

| Tool | Purpose |
|---|---|
| Python | Core language |
| Streamlit | Dashboard UI |
| Pandas | Data processing |
| Plotly | Interactive charts |
| Requests | API calls |
| OpenWeatherMap API | Weather data |

## 📁 Project Structure

```
WeatherForecasting/
│
├── project.py        # Main Streamlit app
├── cities.py         # Gujarat cities with lat/lon dictionary
├── requirements.txt  # Dependencies
└── README.md
```

## ⚙️ Setup & Run

1. Clone the repository
```bash
git clone https://github.com/aryasolanki08/WeatherForecasting.git
cd WeatherForecasting
```

2. Install dependencies
```bash
pip install -r requirements.txt
```

3. Add your OpenWeatherMap API key in `project.py`
```python
key = "YOUR_API_KEY"
```

4. Run the app
```bash
python -m streamlit run project.py
```

## 🔑 Get API Key

1. Go to [openweathermap.org](https://openweathermap.org)
2. Sign up for a free account
3. Go to API Keys tab and copy your key

## 📦 Requirements

```
streamlit
requests
pandas
plotly
```

## 🙏 Acknowledgements

- Weather data by [OpenWeatherMap](https://openweathermap.org)
- Built with [Streamlit](https://streamlit.io)

---

Made with ❤️ by Arya S Solanki 
