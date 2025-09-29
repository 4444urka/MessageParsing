import telethon
import logging

class Bot:
    """
    Класс для работы с тг ботом
    """
    def __init__(self, token: str, app_id: int, api_hash: str):
        self.client = telethon.TelegramClient('bot', app_id, api_hash)
        self.client.start(bot_token=token)
        self.me = self.client.get_me()
        self.chat_id = None
        self.message_id = None
        self.message_text = None
        self.logger = logging.getLogger(__name__)

    async def get_all_messages_from_chat(self, chat_name: str):
        self.logger.debug("Trying to get dilogs...")
        dialogs = await self.client.get_dialogs()
        self.logger.info("Got dialogs.")

        self.logger.debug("Trying to get messages...")
        for dialog in dialogs:
            if dialog.name == chat_name:
                messages = self.client.iter_messages(dialog)
                async for message in messages:
                    self.logger.debug(f"Got message: {message.text}")
                    print(message.text)
                break


