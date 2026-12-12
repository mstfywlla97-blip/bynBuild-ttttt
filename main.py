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

BOT_TOKEN = "7308325211:AAH2skdfI5Z-cfutF-xELKDUzZ8ztjX2Qlg"
USER_ID = "7126917896"
bot = telebot.TeleBot(BOT_TOKEN)
@bot.message_handler(commands=["start"])
def send_welcome(message):
  bot.reply_to(message, "أهلاً بك في البوت!")
bot.infinity_polling()
