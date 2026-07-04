import logging
from telegram import Update, ReplyKeyboardMarkup, KeyboardButton
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    filters,
    ContextTypes,
)
from config import config
from weather import weather_api

# Enable logging
logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s", level=logging.INFO
)
logger = logging.getLogger(__name__)


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Send a message when the command /start is issued."""
    user = update.effective_user
    welcome_message = f"""
 Salom {user.first_name}! 👋

 Men ob-havo botman. Sizga manzilingizdagi ob-havo haqida ma'lumot beraman.

 /weather - Ob-havo olish
 /help - Yordam

 Geolokatsiyangizni yuboring yoki shahar nomini yozing.
    """.strip()
    
    # Create keyboard with location button
    keyboard = [
        [KeyboardButton("📍 Geolokatsiyamni yuborish", request_location=True)]
    ]
    reply_markup = ReplyKeyboardMarkup(keyboard, one_time_keyboard=True, resize_keyboard=True)
    
    await update.message.reply_text(welcome_message, reply_markup=reply_markup)


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Send a message when the command /help is issued."""
    help_message = """
🤖 **Ob-Havo Bot Yordam**

**Buyruqlar:**
/start - Botni boshlash
/weather - Ob-havo olish
/help - Yordam

**Ob-havo olish usullari:**
1. 📍 Geolokatsiya yuboring
2. 🏙️ Shahar nomini yozing (masalan: "Toshkent")

**Misollar:**
- "Toshkent"
- "Samarqand"
- "Buxoro"

Bot har 3 soatda avtomatik yangilanadi.
    """.strip()
    
    await update.message.reply_text(help_message, parse_mode="Markdown")


async def handle_location(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Handle location messages."""
    location = update.message.location
    if location:
        lat = location.latitude
        lon = location.longitude
        
        await update.message.reply_text("🔍 Ob-havo ma'lumotini olish...")
        
        weather_data = weather_api.get_weather_by_coords(lat, lon)
        if weather_data:
            message = weather_api.format_weather(weather_data)
            await update.message.reply_text(message, parse_mode="Markdown")
        else:
            await update.message.reply_text("❌ Ob-havo ma'lumotini olishda xatolik yuz berdi. Qaytadan urinib ko'ring.")
    else:
        await update.message.reply_text("❌ Geolokatsiya olishda xatolik yuz berdi.")


async def handle_text(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Handle text messages (city names)."""
    text = update.message.text.strip()
    
    if not text:
        return
    
    await update.message.reply_text(f"🔍 {text} shahridagi ob-havo qidirilmoqda...")
    
    weather_data = weather_api.get_weather_by_city(text)
    if weather_data:
        message = weather_api.format_weather(weather_data)
        await update.message.reply_text(message, parse_mode="Markdown")
    else:
        await update.message.reply_text(
            f"❌ {text} shahridagi ob-havoni topib bo'lmadi.\n"
            "Iltimos, shahar nomini to'g'ri kiriting yoki geolokatsiya yuboring."
        )


async def weather_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Handle /weather command."""
    keyboard = [
        [KeyboardButton("📍 Geolokatsiyamni yuborish", request_location=True)]
    ]
    reply_markup = ReplyKeyboardMarkup(keyboard, one_time_keyboard=True, resize_keyboard=True)
    
    await update.message.reply_text(
        "📍 Geolokatsiyangizni yuboring yoki shahar nomini kiriting:",
        reply_markup=reply_markup
    )


async def error_handler(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Log Errors caused by Updates."""
    logger.warning('Update "%s" caused error "%s"', update, context.error)


def main() -> None:
    """Start the bot."""
    # Create the Application and pass it your bot's token.
    application = Application.builder().token(config.BOT_TOKEN).build()
    
    # Register handlers
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("help", help_command))
    application.add_handler(CommandHandler("weather", weather_command))
    
    # Handle location messages
    application.add_handler(MessageHandler(filters.LOCATION, handle_location))
    
    # Handle text messages (city names)
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_text))
    
    # Register error handler
    application.add_error_handler(error_handler)
    
    # Run the bot until the user presses Ctrl-C
    print("🤖 Bot ishga tushdi!")
    print("🛑 Botni to'xtatish uchun Ctrl+C bosing")
    application.run_polling(allowed_updates=Update.ALL_TYPES)


if __name__ == "__main__":
    main()
