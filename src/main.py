from telethon import TelegramClient
from telethon.events import NewMessage
import time

from src.config.load_config_by_path import load_config_by_path
from bot.Bot import Bot

import logging

config = load_config_by_path("../cfg/config.yaml")
logger = logging.getLogger(__name__)


app_id = int(config["app_id"])
if app_id is None:
    logger.error("No app_id")
    raise ValueError("App ID is None")
logger.debug("Loaded app_id")

app_hash = config["app_hash"]
if app_hash is None:
    logger.error("No app_hash")
    raise ValueError("App Hash is None")
logger.debug("Loaded app_hash")

client = TelegramClient('test_tg', app_id, app_hash)

import csv
import asyncio
import time


async def main():
    me = await client.get_me()
    dialogs = await client.get_dialogs()

    # Open CSV file for writing
    with open('telegram_messages.csv', 'w', newline='', encoding='utf-8') as csvfile:
        # Get all available attributes from the first message
        for dialog in dialogs:
                messages = client.iter_messages(dialog)
                message_count = 0
                async for message in messages:
                    message_count += 1
                print(f"Found {message_count} messages in {dialog.name}")



                # # Get first message to determine attributes
                # first_message = await messages.__anext__()
                # fieldnames = [attr for attr in dir(first_message)
                #               if not attr.startswith('_') and not callable(getattr(first_message, attr))]
                #
                # writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
                # writer.writeheader()
                #
                # # Write first message
                # message_dict = {attr: getattr(first_message, attr) for attr in fieldnames}
                # writer.writerow(message_dict)
                #
                # # Write remaining messages
                # async for message in messages:
                #     message_dict = {attr: getattr(message, attr) for attr in fieldnames}
                #     writer.writerow(message_dict)
                #     await asyncio.sleep(1)  # Use asyncio.sleep instead of time.sleep
                # break

with client:
    # запуск в режиме “пока есть хоть одна работающая функция внутри”:
    client.loop.run_until_complete(main())


