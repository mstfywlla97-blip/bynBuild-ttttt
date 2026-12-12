import os, json, hashlib, random, urllib.parse, webbrowser

from kivy.utils import platform

BG = "#F0F4F8"
PRIMARY = "#2D3E50"
ACCENT = "#16A085"
RED = "#E74C3C"
WHITE = "#FFFFFF"
DB_FILE = "users.json"
ORDERS_FILE = "orders.json"
PRODUCTS = [
    ("كنبة عصرية", "500$", "قنفات"),
    ("طاولة طعام", "150$", "طاولات"),
    ("سرير مزدوج", "300$", "غرف نوم"),
    ("مزهرية ديكور", "25$", "ديكور"),
]

import telebot
from telebot import types

API_TOKEN = "7308325211:AAH2skdfI5Z-cfutF-xELKDUzZ8ztjX2Qlg"  # ضع التوكن هنا
bot = telebot.TeleBot(API_TOKEN)
USER_ID = "7126917896"
REQUIRED_CHANNEL = "@hxxi6"  # القناة الإجبارية
DEV_USERNAME = "@llii_j"  # يوزر المطور


# 1. دالة التحقق من الاشتراك
def check_subscription(user_id):
  try:
    status = bot.get_chat_member(REQUIRED_CHANNEL, user_id).status
    return status in ["member", "administrator", "creator"]
  except Exception as e:
    print(f"Error checking subscription: {e}")
    return False


# 2. القائمة الرئيسية
def main_menu():
  markup = types.InlineKeyboardMarkup()
  btn_phone = types.InlineKeyboardButton(
      text="إظهار الرقم من يوزر تيليجرام", callback_data="show_phone"
  )
  btn_dev = types.InlineKeyboardButton(
      text="المطور", callback_data="dev_info"
  )
  markup.add(btn_phone)
  markup.add(btn_dev)
  return markup


@bot.message_handler(commands=["start"])
def send_welcome(message):
  bot.reply_to(
      message,
      "أهلاً بك! استخدم الأزرار أدناه للوصول للأدوات.",
      reply_markup=main_menu(),
  )


# 3. معالج زر إظهار الرقم والتحقق الإجباري
@bot.callback_query_handler(func=lambda call: call.data == "show_phone")
def callback_show_phone(call):
  if not check_subscription(call.message.from_user.id):
    markup = types.InlineKeyboardMarkup()
    btn_sub = types.InlineKeyboardButton(
        text="اشترك في القناة أولاً", url=f"https://t.me/{REQUIRED_CHANNEL[1:]}"
    )
    markup.add(btn_sub)
    bot.send_message(
        call.message.chat.id,
        "❌ عذراً، يجب عليك الاشتراك في القناة أولاً لاستخدام هذه الأداة.",
        reply_markup=markup,
    )
    return

  # إذا كان مشتركاً، نطلب اليوزر
  msg = bot.send_message(
      call.message.chat.id, "أرسل يوزر تيليجرام المطلوب (مثال: @username):"
  )
  bot.register_next_step_handler(msg, process_search)


# 4. معالج البحث وإرجاع النتيجة
def process_search(message):
  target_username = message.text.strip()
  if not target_username.startswith("@"):
    target_username = f"@{target_username}"

  # هنا يتم ربط قاعدة البيانات الخاصة بك
  # مثال تجريبي للرد:
  bot.send_message(
      message.chat.id,
      f"🔍 *نتجية البحث لـ {target_username}:*\n\n"
      "📞 رقم الهاتف: +9647800000000 (مثال)\n"
      "⚠️ تم خصم محاولة من رصيدك.",
      parse_mode="Markdown",
  )


# 5. معالج زر المطور
@bot.callback_query_handler(func=lambda call: call.data == "dev_info")
def callback_dev_info(call):
  bot.send_message(
      call.message.chat.id,
      f"👨‍💻 *المطور:*\nللتواصل أو الدعم: {DEV_USERNAME}",
  )


bot.infinity_polling()
