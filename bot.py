from vk_api.utils import get_random_id
from vk_api.keyboard import VkKeyboard, VkKeyboardColor


class VkBotHandler:
    def __init__(self, vk_api_obj, admin_id, db):
        self.vk = vk_api_obj
        self.admin_id = admin_id
        self.db = db

    def send_msg(self, user_id, text, keyboard=None):
        params = {
            "user_id": user_id,
            "message": text,
            "random_id": get_random_id(),
        }
        if keyboard:
            params["keyboard"] = keyboard.get_keyboard()
        self.vk.messages.send(**params)

    def get_time_keyboard(self):
        slots = self.db.get_free_slots()
        if not slots:
            return None

        keyboard = VkKeyboard(one_time=True)
        for i, slot in enumerate(slots):
            keyboard.add_button(slot, color=VkKeyboardColor.PRIMARY)
            if (i + 1) % 3 == 0:
                keyboard.add_line()
        return keyboard
