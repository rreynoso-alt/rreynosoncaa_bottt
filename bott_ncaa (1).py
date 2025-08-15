import requests
import time
import requests

# --- CONFIGURA AQUÍ TUS DATOS ---
TELEGRAM_TOKEN = "8252300654:AAHErvFoRn0FA7iRiqmjW5edfGby_c8c714"
TELEGRAM_CHAT_ID = "6717746323"
# ---------------------------------

def enviar_mensaje_prueba():
    mensaje = "✅ Bot NCAA Fútbol conectado correctamente."
    url = f"https://api.telegram.org/bot{TELEGRAM_TOKEN}/sendMessage"
    payload = {"chat_id": TELEGRAM_CHAT_ID, "text": mensaje}
    try:
        requests.post(url, data=payload)
        print("Mensaje de prueba enviado a Telegram ✅")
    except Exception as e:
        print("Error al enviar mensaje:", e)

# Enviamos mensaje de prueba cuando inicia el bot
enviar_mensaje_prueba()
TOKEN = "8252300654:AAHErvFoRn0FA7iRiqmjW5edfGby_c8c714"
BASE_URL = f"https://api.telegram.org/bot{TOKEN}"

CHAT_ID = None

def get_updates():
    url = f"{BASE_URL}/getUpdates"
    response = requests.get(url)
    return response.json()

def send_message(chat_id, text):
    url = f"{BASE_URL}/sendMessage"
    payload = {"chat_id": chat_id, "text": text}
    requests.post(url, data=payload)

def main():
    global CHAT_ID
    print("Bot NCAA iniciado. Esperando mensaje /start en Telegram...")
    while CHAT_ID is None:
        updates = get_updates()
        if "result" in updates and updates["result"]:
            for update in updates["result"]:
                message = update.get("message", {})
                chat_id = message.get("chat", {}).get("id")
                text = message.get("text", "")
                if text.lower() == "/start":
                    CHAT_ID = chat_id
                    send_message(CHAT_ID, "✅ Bot NCAA conectado. Prueba exitosa.")
                    send_message(CHAT_ID, "En breve recibirás las simulaciones de apuestas.")
                    print(f"CHAT_ID detectado: {CHAT_ID}")
                    break
        time.sleep(2)

    time.sleep(5)
    send_message(CHAT_ID, "📢 PICK PREVIO – Florida State vs Miami – OVER 148.5 – Confianza 72%")
    time.sleep(5)
    send_message(CHAT_ID, "🚨 ALERTA DE COBERTURA – Apostar UNDER 142.5 ahora para asegurar ganancias")
    time.sleep(5)
    send_message(CHAT_ID, "✅ FINAL – OVER ganado, ganancia +$184")

if __name__ == "__main__":
    main()
