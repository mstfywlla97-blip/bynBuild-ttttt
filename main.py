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
BOT_TOKEN = "7388325211:AAH2skdff15Z-cfutF-xELIGUzZ8zt3x2qI"
USER_ID = "7126917896"
bot = telebot.TeleBot(BOT_TOKEN)
bot.infinity_polling()
