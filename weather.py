import requests
from typing import Optional, Dict, Any
from config import config


class WeatherAPI:
    BASE_URL = "https://api.openweathermap.org/data/2.5"
    
    def __init__(self):
        self.api_key = config.OPENWEATHER_API_KEY
    
    def get_weather_by_coords(self, lat: float, lon: float) -> Optional[Dict[str, Any]]:
        """Get weather by latitude and longitude."""
        try:
            url = f"{self.BASE_URL}/weather"
            params = {
                "lat": lat,
                "lon": lon,
                "appid": self.api_key,
                "units": "metric",
                "lang": "uz"
            }
            response = requests.get(url, params=params, timeout=10)
            response.raise_for_status()
            return response.json()
        except requests.RequestException as e:
            print(f"Error fetching weather: {e}")
            return None
    
    def get_weather_by_city(self, city: str) -> Optional[Dict[str, Any]]:
        """Get weather by city name."""
        try:
            url = f"{self.BASE_URL}/weather"
            params = {
                "q": city,
                "appid": self.api_key,
                "units": "metric",
                "lang": "uz"
            }
            response = requests.get(url, params=params, timeout=10)
            response.raise_for_status()
            return response.json()
        except requests.RequestException as e:
            print(f"Error fetching weather: {e}")
            return None
    
    def format_weather(self, data: Dict[str, Any]) -> str:
        """Format weather data into readable text."""
        if not data:
            return "❌ Ob-havo ma'lumotini olishda xatolik yuz berdi."
        
        city_name = data.get("name", "Noma'lum")
        main = data.get("main", {})
        weather = data.get("weather", [{}])[0]
        wind = data.get("wind", {})
        
        temp = main.get("temp", "N/A")
        feels_like = main.get("feels_like", "N/A")
        humidity = main.get("humidity", "N/A")
        description = weather.get("description", "Noma'lum")
        wind_speed = wind.get("speed", "N/A")
        
        # Weather condition icons
        weather_icons = {
            "clear": "☀️",
            "clouds": "☁️",
            "rain": "🌧️",
            "drizzle": "🌦️",
            "thunderstorm": "⛈️",
            "snow": "❄️",
            "mist": "🌫️",
            "fog": "🌫️",
            "haze": "🌫️"
        }
        
        weather_id = weather.get("main", "").lower()
        icon = weather_icons.get(weather_id, "🌤️")
        
        message = f"""
{icon} **{city_name}** shahridagi ob-havo:

🌡️ **Harorat:** {temp}°C
🤔 **His qilinish:** {feels_like}°C
💧 **Namlik:** {humidity}%
🌬️ **Shamol tezligi:** {wind_speed} m/s
📝 **Holat:** {description.title()}
        """.strip()
        
        return message
    
    def get_weather_emoji(self, data: Dict[str, Any]) -> str:
        """Get weather emoji based on conditions."""
        if not data:
            return "❓"
        
        weather = data.get("weather", [{}])[0]
        weather_id = weather.get("main", "").lower()
        
        weather_emojis = {
            "clear": "☀️",
            "clouds": "☁️",
            "rain": "🌧️",
            "drizzle": "🌦️",
            "thunderstorm": "⛈️",
            "snow": "❄️",
            "mist": "🌫️",
            "fog": "🌫️",
            "haze": "🌫️"
        }
        
        return weather_emojis.get(weather_id, "🌤️")


weather_api = WeatherAPI()
