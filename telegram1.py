import os
import requests
from apscheduler.schedulers.blocking import BlockingScheduler
from apscheduler.triggers.cron import CronTrigger

# Zona horaria
TIMEZONE = "Europe/Madrid"

# Variables de entorno (configúralas en Railway, no aquí)
BOT_TOKEN = os.environ.get("BOT_TOKEN")
CHAT_ID = os.environ.get("CHAT_ID")

if not BOT_TOKEN or not CHAT_ID:
    raise SystemExit("ERROR: Define las variables de entorno BOT_TOKEN y CHAT_ID en Railway.")

API_URL = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"

# Lista de recordatorios diarios
recordatorios = [
    {"hora": "06:00", "texto": "Estas Horas son las que nadie ve, solo tu y tu eres el unico que importa"},
    {"hora": "11:00", "texto": "No se te olvide hacia donde vas, aprovecha cada instante y se perspicaz, no desistas"},
    {"hora": "15:15", "texto": "No desperdicies esta tarde, Si lo haces lo perderas TODO contra alguien que si la aprovecho"},
    {"hora": "22:00", "texto": "puedes seguir desperdiciando noches sin rumbo y el RS7 e Irene se irán para siempre, o puedes hacer algo al respecto"}
]

def enviar_mensaje(texto):
    payload = {"chat_id": CHAT_ID, "text": texto}
    try:
        r = requests.post(API_URL, data=payload, timeout=10)
        r.raise_for_status()
        print("✅ Enviado:", texto[:40], "...")
    except Exception as e:
        print("❌ ERROR enviando mensaje:", e)

scheduler = BlockingScheduler(timezone=TIMEZONE)

for r in recordatorios:
    h, m = r["hora"].split(":")
    trigger = CronTrigger(hour=int(h), minute=int(m), timezone=TIMEZONE)
    scheduler.add_job(enviar_mensaje, trigger, args=[r["texto"]], id=f"job_{r['hora']}")

if __name__ == "__main__":
    print("🚀 Bot de recordatorios iniciado (zona horaria:", TIMEZONE, ")")
    try:
        scheduler.start()
    except (KeyboardInterrupt, SystemExit):
        print("Detenido por el usuario.")
