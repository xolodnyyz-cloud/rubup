# RubUp Bot

## Установка
1. Установите Python 3.10+
2. `pip install -r requirements.txt`
3. Переименуйте `.env.example` в `.env` и впишите:
   - BOT_TOKEN — токен от @BotFather
   - ADMIN_IDS — ваш числовой id (узнать в @userinfobot)
4. Запуск: `python main.py`

## Важно
- В handlers.py замените `rubup_bot` на username своего бота
- Менеджер (для передачи подарков): `@giftofferstg`
- Поддержка: `@rubupsupport_bot`
- Файл `bot_photo.jpg` должен лежать рядом с main.py