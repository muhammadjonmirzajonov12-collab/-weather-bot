import os
from dataclasses import dataclass
from dotenv import load_dotenv

load_dotenv(override=True)


@dataclass
class Config:
    # Telegram Bot Token (from @BotFather)
    BOT_TOKEN: str = os.getenv("BOT_TOKEN", "YOUR_BOT_TOKEN_HERE")
    
    # OpenWeatherMap API Key (from openweathermap.org)
    OPENWEATHER_API_KEY: str = os.getenv("OPENWEATHER_API_KEY", "YOUR_API_KEY_HERE")
    
    # Update interval in seconds (default: 3 hours = 10800 seconds)
    UPDATE_INTERVAL: int = int(os.getenv("UPDATE_INTERVAL", "10800"))
    
    # Default city if no location provided
    DEFAULT_CITY: str = os.getenv("DEFAULT_CITY", "Tashkent")


config = Config()
