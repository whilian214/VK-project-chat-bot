import vk_api
from vk_api.bot_longpoll import VkBotLongPoll, VkBotEventType
from database.database import BookingDB

from bot import VkBotHandler
from config import TOKEN, ADMIN_ID, GROUP_ID


def main():
    db = BookingDB()
    vk_session = vk_api.VkApi(token=TOKEN)
    handler = VkBotHandler(vk_session.get_api(), ADMIN_ID, db)
    print(f"Использую ID группы: {GROUP_ID} (тип: {type(GROUP_ID)})")
    longpoll = VkBotLongPoll(vk_session, GROUP_ID)

    print("--- Бот успешно запущен ---")

    for event in longpoll.listen():
        if event.type == VkBotEventType.MESSAGE_NEW:
            user_id = event.obj.message["from_id"]
            text = event.obj.message["text"]

            # 1. Приветствие / Старт
            if text.lower() in ["начать", "start", "привет"]:
                kb = handler.get_time_keyboard()
                if kb:
                    handler.send_msg(user_id, "Выберите время для записи:", kb)
                else:
                    handler.send_msg(user_id, "Извините, свободных мест нет.")

            # 2. Обработка выбора времени
            elif text in db.get_free_slots():
                db.book_slot(user_id, text)
                handler.send_msg(user_id, f"Вы записаны на {text}!")
                handler.send_msg(ADMIN_ID, f"🔔 Запись! [id{user_id}|Клиент] на {text}")

            # 3. Админка: добавление времени (команда: + 15:00)
            elif text.startswith("+") and user_id == ADMIN_ID:
                new_time = text.replace("+", "").strip()
                db.add_time_slot(new_time)
                handler.send_msg(ADMIN_ID, f"✅ Добавлено: {new_time}")


if __name__ == "__main__":
    main()
