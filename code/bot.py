import json
from telegram import Update, Message
from telegram.ext import ApplicationBuilder, MessageHandler, CommandHandler, filters, ContextTypes
import logging

with open("config.json", "r", encoding="utf-8") as f:
    config = json.load(f)

BOT_TOKEN = config["bot_token"]
ADMINS = config["admins"]

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)
message_links = {}

async def start_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    await update.message.reply_text(
        f"👋 Привет, {user.first_name}!\n"
        "Напиши сюда своё сообщение, и я передам его администратору!"
    )

async def handle_user_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    message: Message = update.message

    for admin_id in ADMINS:
        forwarded = await context.bot.forward_message(
            chat_id=admin_id,
            from_chat_id=update.effective_chat.id,
            message_id=message.message_id
        )

        await context.bot.send_message(
            chat_id=admin_id,
            text=f"📨 Сообщение от @{user.username or user.full_name} (ID: {user.id})"
        )

        message_links[forwarded.message_id] = user.id

async def handle_admin_reply(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.effective_chat.id not in ADMINS:
        return

    reply = update.message.reply_to_message
    if not reply:
        await update.message.reply_text("Ответ должен быть на пересланное сообщение.")
        return

    user_id = message_links.get(reply.message_id)
    if not user_id:
        await update.message.reply_text("Не найден пользователь для ответа.")
        return

    try:
        await context.bot.send_message(chat_id=user_id, text=update.message.text)
        await update.message.reply_text(" Ответ отправлен.")
    except Exception as e:
        await update.message.reply_text(f" Не удалось отправить сообщение: {e}")

if __name__ == '__main__':
    app = ApplicationBuilder().token(BOT_TOKEN).build()

    app.add_handler(MessageHandler(filters.ALL & ~filters.COMMAND, handle_user_message))
    app.add_handler(MessageHandler(filters.ALL & filters.REPLY, handle_admin_reply))

    print("Бот запущен.")
    app.run_polling()
