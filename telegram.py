from telegram import Update
from telegram.ext import ApplicationBuilder, ContextTypes, CommandHandler, MessageHandler, filters

# استيراد دالة التنبؤ من ملفك (مثلاً)
# from chat import predict

BOT_TOKEN = '7308325211:AAFuTv8qvxmW7cAFbW8U9_P3V_fP_AnU5L4'
ADMIN_ID = 7126917896 # استبدله بمعرفك

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "أهلاً بك! البوت متصل ومستعد للمساعدة."
    )

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_text = update.message.text
    
    # هنا يمكنك ربط النص بدالة المعالجة الخاصة بك
    # response = predict(user_text)
    response = f"تم استلام رسالتك: {user_text}"
    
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
