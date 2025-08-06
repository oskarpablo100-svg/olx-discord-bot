
# OLX Discord Bot

Ten bot sprawdza oferty OLX (np. "iphone") i wysyła powiadomienia na kanał Discord, jeśli cena jest niższa niż określona.

## 🔧 Konfiguracja

1. Skopiuj `.env.example` jako `.env` i uzupełnij swoje dane.
2. Zainstaluj zależności:

```bash
pip install -r requirements.txt
```

3. Uruchom bota:

```bash
python bot.py
```

## ☁️ Railway

1. Utwórz projekt Railway i wrzuć ten kod.
2. Dodaj zmienne środowiskowe:
   - `DISCORD_TOKEN`
   - `DISCORD_CHANNEL_ID`
   - `SEARCH_QUERY`
   - `MAX_PRICE`
   - `CHECK_INTERVAL`

Gotowe! Bot działa 24/7.
