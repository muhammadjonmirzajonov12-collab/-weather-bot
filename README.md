# 🌤️ Telegram Ob-Havo Bot

Telegram bot sizning geolokatsiyangizga qarab ob-havo ma'lumotini beradi.

## ✨ Xususiyatlar

- 📍 Geolokatsiya asosida ob-havo
- 🏙️ Shahar nomi bo'yicha ob-havo
- 🌡️ Harorat, namlik, shamol tezligi
- 🔄 Har 3 soatda yangilanish
- 🎨 Chiroyli emoji va formatlash

## 🚀 O'rnatish

### 1. Kerakli narsalar

- Python 3.9+
- Telegram Bot Token (from @BotFather)
- OpenWeatherMap API Key (from openweathermap.org)

### 2. API kalitlarini olish

#### Telegram Bot Token:
1. Telegram da @BotFather ni toping
2. `/newbot` buyrug'ini yuboring
3. Bot nomini kiriting
4. Bot username kiriting
5. Token ni kopyalang

#### OpenWeatherMap API Key:
1. https://openweathermap.org/api ga kiring
2. Ro'yxatdan o'ting
3. "My API Keys" bo'limiga kiring
4. API key ni kopyalang

### 3. O'rnatish

```bash
# Loyihani clone qiling
git clone <repository-url>
cd weather_bot

# Virtual environment yarating
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Kutubxonalarni o'rnating
pip install -r requirements.txt

# .env faylini yarating
cp .env.example .env
# .env faylini oching va API kalitlarini kiriting

# Botni ishga tushiring
python bot.py
```

## 🐳 Docker bilan ishga tushirish

```bash
# .env faylini yarating va to'ldiring
cp .env.example .env

# Docker compose bilan ishga tushiring
docker-compose up -d
```

## 📱 Botni ishlatish

1. Telegram da botni toping
2. `/start` buyrug'ini yuboring
3. "📍 Geolokatsiyamni yuborish" tugmasini bosing
4. Geolokatsiyangizni yuboring
5. Ob-havo ma'lumotini oling!

Yoki shahar nomini yozing:
- "Toshkent"
- "Samarqand"
- "Buxoro"

## ⚙️ Konfiguratsiya

`.env` faylidagi o'zgaruvchilar:

| O'zgaruvchi | Tavsif | Standart qiymat |
|------------|--------|-----------------|
| `BOT_TOKEN` | Telegram Bot Token | - |
| `OPENWEATHER_API_KEY` | OpenWeatherMap API Key | - |
| `UPDATE_INTERVAL` | Yangilanish intervali (soniyada) | 10800 (3 soat) |
| `DEFAULT_CITY` | Standart shahar | Tashkent |

## 🚀 Serverga qo'yish

### Variant 1: Railway.app (Tavsiya etiladi)

1. https://railway.app ga kiring
2. GitHub repository ni qo'shing
3. Environment variables ni kiriting
4. Deploy tugmasini bosing

### Variant 2: Render.com

1. https://render.com ga kiring
2. "New Web Service" ni tanlang
3. GitHub repository ni qo'shing
4. Environment variables ni kiriting
5. "Create Web Service" tugmasini bosing

### Variant 3: AWS EC2

1. AWS Console ga kiring
2. EC2 instance yarating
3. Docker o'rnating
4. Loyihani clone qiling
5. `docker-compose up -d` ishga tushiring

## 🔧 Muammolar

### Bot ishlamayapti?
1. API kalitlarni tekshiring
2. Internet ulanishini tekshiring
3. Loglarni tekshiring: `docker-compose logs`

### Ob-havo ma'lumot noto'g'ri?
1. Geolokatsiya to'g'ri yuborilganligini tekshiring
2. Shahar nomini to'g'ri kiriting
3. OpenWeatherMap API statusini tekshiring

## 📄 Litsenziya

MIT License
