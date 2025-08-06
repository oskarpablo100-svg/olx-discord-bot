
import os
import discord
import requests
from bs4 import BeautifulSoup
import asyncio
from dotenv import load_dotenv

load_dotenv()

TOKEN = os.getenv("DISCORD_TOKEN")
CHANNEL_ID = int(os.getenv("DISCORD_CHANNEL_ID"))
SEARCH_QUERY = os.getenv("SEARCH_QUERY", "iphone")
MAX_PRICE = int(os.getenv("MAX_PRICE", 1000))
CHECK_INTERVAL = int(os.getenv("CHECK_INTERVAL", 60))

intents = discord.Intents.default()
client = discord.Client(intents=intents)

seen_links = set()

def get_offers():
    url = f"https://www.olx.pl/oferty/q-{SEARCH_QUERY}/?search%5Border%5D=created_at:desc"
    headers = {"User-Agent": "Mozilla/5.0"}
    r = requests.get(url, headers=headers)
    soup = BeautifulSoup(r.text, "html.parser")
    offers = []

    for item in soup.select('div[data-cy="l-card"]'):
        link_tag = item.find("a", href=True)
        title_tag = item.find("h6")
        price_tag = item.find("p", {"data-testid": "ad-price"})

        if not link_tag or not title_tag or not price_tag:
            continue

        link = "https://www.olx.pl" + link_tag["href"]
        title = title_tag.get_text(strip=True)
        price_text = price_tag.get_text(strip=True).replace("zł", "").replace(" ", "").replace(",", ".")

        try:
            price = float(price_text)
        except ValueError:
            continue

        if price <= MAX_PRICE and link not in seen_links:
            seen_links.add(link)
            offers.append((title, price, link))

    return offers

@client.event
async def on_ready():
    print(f"Zalogowano jako {client.user}")
    channel = client.get_channel(CHANNEL_ID)

    while True:
        offers = get_offers()
        for title, price, link in offers:
            msg = f"📱 **{title}**
💸 {price} zł
🔗 {link}"
            await channel.send(msg)
        await asyncio.sleep(CHECK_INTERVAL)

client.run(TOKEN)
