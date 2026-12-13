import logging
from telegram import Update
from telegram.ext import ApplicationBuilder, ContextTypes, filters, CommandHandler, MessageHandler
from chat import predict

ADMIN_ID = 7126917896
BOT_TOKEN = "7308325211:AAFuTv8qvxmX7CAfMBU9_P3V_FP_AnU5L4"

user_points = {}

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("أهلاً بك! البوت متصل ومستعد للمساعدة.")

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    user_text = update.message.text
    is_admin = (user_id == ADMIN_ID)

    if not is_admin:
        current_points = user_points.get(user_id, 10)
        if current_points <= 0:
            await update.message.reply_text("لقد انتهت نقاطك المجانية. تواصل مع المطور لشحن رصيدك وإعادة التفعيل.")
            return
        user_points[user_id] = current_points - 1

    try:
        response = predict(user_text)
    except Exception as e:
        response = f"حدث خطأ في المعالجة: {e}"

    await update.message.reply_text(response)

def main():
    application = ApplicationBuilder().token(BOT_TOKEN).build()

    start_handler = CommandHandler('start', start)
    message_handler = MessageHandler(filters.TEXT & (~filters.COMMAND), handle_message)

    application.add_handler(start_handler)
    application.add_handler(message_handler)

    application.run_polling()

if _name_ == '_main_':
    main()
