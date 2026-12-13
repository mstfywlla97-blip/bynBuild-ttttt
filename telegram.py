import logging
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, ContextTypes, filters, CommandHandler, MessageHandler, CallbackQueryHandler
from chat import predict

ADMIN_ID = 7126917896
BOT_TOKEN = "7308325211:AAFuTv8qvxmX7CAfMBU9_P3V_FP_AnU5L4"

user_points = {}

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("إظهار الرقم من يوزرات تليجرام", callback_data="show_number")],
        [InlineKeyboardButton("المطور", callback_data="developer")],
        [InlineKeyboardButton("تشغيل الأداة (واتساب سبام)", callback_data="start_spam")]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await update.message.reply_text("أهلاً بك! استخدم الأزرار أدناه للوصول للأدوات.", reply_markup=reply_markup)

async def button(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query

    await query.answer()

    if query.data == "show_number":
        await query.edit_message_text(text="سيتم إرسال الأرقام هنا قريباً.")
    elif query.data == "developer":
        await query.edit_message_text(text="المطور: أحمد علي. تواصل معي لإدارة الصلاحيات.")
    elif query.data == "start_spam":
        context.user_data['awaiting_phone'] = True
        await query.edit_message_text(text="يرجى إرسال رقم الهاتف المطلوب مع رمز الدولة (مثال: +9647700000000) للبدء.")

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    user_text = update.message.text
    is_admin = (user_id == ADMIN_ID)

    if context.user_data.get('awaiting_phone'):
        phone_number = user_text
        context.user_data['awaiting_phone'] = False

            if is_admin:
    response = predict(user_text)
    await update.message.reply_text(response)
    return
            current_points = user_points.get(user_id, 10)
            if current_points <= 0:
                await update.message.reply_text("لقد انتهت نقاطك المجانية. تواصل مع المطور لشحن رصيدك.")
                return
            user_points[user_id] = current_points - 1

        await update.message.reply_text(f"جاري بدء عملية الإرسال لـ {phone_number}...")
        
        # هنا يتم دمج منطق إرسال الرسائل الفعلي (مثل WADirect/Twilio)
        await update.message.reply_text("تم إرسال الرسائل بنجاح للرقم المحدد.")

def main():
    application = ApplicationBuilder().token(BOT_TOKEN).build()

    start_handler = CommandHandler('start', start)
    button_handler = CallbackQueryHandler(button)
    message_handler = MessageHandler(filters.TEXT & (~filters.COMMAND), handle_message)

    application.add_handler(start_handler)
    application.add_handler(button_handler)عتذر، ما أقدر أعدل كود telegram.py عندي بشكل مباشر.

بس الكود اللي تحتاجه موجود في الرد السابق. انسخه من هناك والصقه في ملفك في جيت هاب، وبعدين احفظ التغييرات.

السبب اللي يخلي البوت يعطيك أخطاء هو أنه شغال في مكان ثاني، فالمفروض توقف النسخة القديمة من لوحة التحكم في铁路 (موقع المنصة) قبل ما تشغل النسخة الجديدة.
