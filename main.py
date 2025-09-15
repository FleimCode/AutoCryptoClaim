from telethon import TelegramClient, events
from urllib.parse import urlparse, parse_qs

api_id = "UR_API_ID"
api_hash = 'UR_API_HASH'

client = TelegramClient('claimer', api_id, api_hash)

@client.on(events.NewMessage())
@client.on(events.MessageEdited)
async def button_check_handler(event):
    message = event.message
    
    if message.buttons:
        try:
            button_url = message.buttons[0][0].url
            
            if button_url == 'http://t.me/CryptoBot?start=wallet':
                return

            if button_url and 't.me' in button_url and 'start=' in button_url:
                print(f"Найден Telegram-чек. URL: {button_url}")

                parsed_url = urlparse(button_url)
                bot_username = parsed_url.path.strip('/')
                query_params = parse_qs(parsed_url.query)
                start_payload = query_params.get('start', [None])[0]

                if bot_username and start_payload:
                    command = f'/start {start_payload}'
                    await client.send_message(bot_username, command)
                    print(f"Команда '{command}' отправлена боту @{bot_username}. Чек активирован.")
        except Exception:
            pass

async def main():
    await client.start()
    print("Бот запущен. Ожидание чеков для активации...")
    await client.run_until_disconnected()

if __name__ == '__main__':
    client.loop.run_until_complete(main())