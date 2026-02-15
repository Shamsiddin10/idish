import telebot
from telebot import types

TOKEN = ("8251773912:AAFr7v3AYZlh11HNZkid9dW7nerRteWNJAE")
ADMIN_ID = 123456789  # o'zingizni telegram ID yozing

bot = telebot.TeleBot(TOKEN)

# Mahsulotlar
products = {
    "Likopcha 🍽": 25000,
    "Kosa 🥣": 18000,
    "Choynak 🫖": 75000,
    "Stakan 🥛": 12000
}

user_cart = {}

# Asosiy menu
def main_keyboard():
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    markup.add("🛒 Mahsulotlar")
    markup.add("🛍 Savat")
    markup.add("📦 Buyurtma")
    return markup

# /start
@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(
        message.chat.id,
        "🏺 Idishlar do‘koniga xush kelibsiz!",
        reply_markup=main_keyboard()
    )

# Mahsulotlar
@bot.message_handler(func=lambda message: message.text == "🛒 Mahsulotlar")
def show_products(message):
    text = "📋 Mahsulotlar:\n\n"
    for name, price in products.items():
        text += f"{name} - {price} so'm\n"
    text += "\nMahsulot nomini yozib savatga qo‘shing."
    bot.send_message(message.chat.id, text)

# Savat
@bot.message_handler(func=lambda message: message.text == "🛍 Savat")
def show_cart(message):
    user_id = message.from_user.id
    cart = user_cart.get(user_id, [])

    if not cart:
        bot.send_message(message.chat.id, "Savat bo‘sh ❌")
        return

    text = "🛍 Savatingiz:\n\n"
    total = 0
    for item in cart:
        text += f"{item} - {products[item]} so'm\n"
        total += products[item]

    text += f"\n💰 Jami: {total} so'm"
    bot.send_message(message.chat.id, text)

# Buyurtma
@bot.message_handler(func=lambda message: message.text == "📦 Buyurtma")
def order(message):
    user_id = message.from_user.id
    cart = user_cart.get(user_id, [])

    if not cart:
        bot.send_message(message.chat.id, "Savat bo‘sh ❌")
        return

    total = sum(products[item] for item in cart)

    order_text = f"🛒 Yangi buyurtma!\n\n"
    for item in cart:
        order_text += f"{item} - {products[item]} so'm\n"

    order_text += f"\n💰 Jami: {total} so'm"
    order_text += f"\n👤 Foydalanuvchi: @{message.from_user.username}"

    bot.send_message(ADMIN_ID, order_text)
    bot.send_message(message.chat.id, "✅ Buyurtma yuborildi!")

    user_cart[user_id] = []

# Mahsulotni savatga qo‘shish
@bot.message_handler(func=lambda message: message.text in products)
def add_to_cart(message):
    user_id = message.from_user.id

    if user_id not in user_cart:
        user_cart[user_id] = []

    user_cart[user_id].append(message.text)
    bot.send_message(message.chat.id, "✅ Savatga qo‘shildi!")

# Botni ishga tushirish
bot.polling()