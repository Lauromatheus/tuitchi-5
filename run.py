import os
import pickle
import requests
import logging

from TwitchChannelPointsMiner import TwitchChannelPointsMiner
from TwitchChannelPointsMiner.logger import LoggerSettings
from TwitchChannelPointsMiner.classes.Chat import ChatPresence
from TwitchChannelPointsMiner.classes.Settings import Priority
from TwitchChannelPointsMiner.classes.entities.Bet import Strategy, BetSettings
from TwitchChannelPointsMiner.classes.entities.Streamer import StreamerSettings

# --- 1. SEU USUÁRIO DA TWITCH ---
USERNAME = "lauromatheus234666" 

# --- 2. GERADOR DE COOKIE (CORREÇÃO DO LOGIN) ---
auth_token = os.environ.get("ggrjbr694ktwgunxe8bg4an0qxx5um")

if auth_token:
    print("🔄 Gerando cookies a partir da Variavel de Ambiente...")
    os.makedirs("cookies", exist_ok=True)
    cookie_path = f"cookies/{USERNAME}.pkl"
    
    cookie_jar = requests.cookies.RequestsCookieJar()
    cookie_jar.set("auth-token", auth_token, domain=".twitch.tv", path="/")
    
    with open(cookie_path, "wb") as f:
        pickle.dump(cookie_jar, f)
    print("✅ Cookies gerados com sucesso!")
else:
    print("⚠️ TWITCH_AUTH_TOKEN não encontrado! O minerador fará login normal com senha/prompt.")

# --- 3. CONFIGURAÇÃO DO MINERADOR ---
twitch_miner = TwitchChannelPointsMiner(
    username=USERNAME,
    enable_analytics=True,  # <--- O ANALYTICS AGORA É ATIVADO AQUI!
    claim_drops_startup=False,
    priority=[Priority.STREAK, Priority.DROPS, Priority.ORDER],
    logger_settings=LoggerSettings(
        save=True,
        console_level=logging.INFO,
        emoji=True,
        colored=True,
    ),
    streamer_settings=StreamerSettings(
        make_predictions=True,
        follow_raid=True,
        claim_drops=True,
        watch_streak=True,
        chat=ChatPresence.ONLINE,
        bet=BetSettings(
            strategy=Strategy.SMART,
            percentage=5,
            stealth_mode=True
        )
    )
)

# --- 4. SERVIDOR DE ANALYTICS PRO CRONJOB ---
PORT = int(os.environ.get("PORT", 8080))
twitch_miner.analytics(host="0.0.0.0", port=PORT, refresh=15, days_ago=7)

# --- 5. LISTA DE STREAMERS ---
twitch_miner.mine(
    [
        "emitriz_",
        "allyciaria_",
        "caturteer",
        "mayayumebi",
        "nano_crimson",
        "hiiragiemuri",
        "laniisu"
    ],
    followers=False 
)