# 🌦️ Weather App

A simple command-line Weather App built using Python. It fetches real-time weather information for any city using the OpenWeather API.

## Features

- 🌍 Search weather by city name
- 🌡️ Current temperature (°C)
- 🤗 Feels like temperature
- 💧 Humidity
- 🌬️ Wind speed
- 🌤️ Weather condition and description
- 🏳️ Country information
- ❌ Handles invalid city names
- 🚪 Exit option

## Technologies Used

- Python 3
- Requests Library
- OpenWeather API
- VS Code

## Installation

1. Clone the repository:

```bash
git clone https://github.com/your-username/Weather-App.git
```

2. Install the required library:

```bash
pip3 install requests
```

3. Get a free API key from OpenWeather.

4. Open `weather.py` and replace:

```python
API_KEY = "YOUR_API_KEY"
```

with your own API key.

## Run the Project

```bash
python3 weather.py
```

## Example

```
========== WEATHER APP ==========

Enter city name (or type 'exit' to quit): Kolkata

========== WEATHER REPORT ==========
City         : Kolkata
Country      : IN
Temperature  : 31.5 °C
Feels Like   : 36.1 °C
Humidity     : 78 %
Pressure     : 1002 hPa
Weather      : Clouds
Description  : scattered clouds
Wind Speed   : 3.5 m/s
====================================
```

## Future Improvements

- 🖥️ GUI using Tkinter
- 📍 Current location weather
- 📅 5-day weather forecast
- 🌅 Sunrise and sunset times
- ⭐ Favorite cities
- 🌙 Dark mode
- 🌤️ Weather icons

## Author

**Sarika Misra**