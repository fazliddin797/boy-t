import telebot
import random

API_KEY = "8422345711:AAGToSFdCMXikeFWiaTtB_ky9rgNz0YbM3c"  # BotFather'dan olingan token
bot = telebot.TeleBot(API_KEY)

# Admin ID lar (bir nechta admin qo‘shishingiz mumkin)
ADMINS = [7650773317]

# Foydalanuvchi balanslari
balances = {}

# START komandasi
@bot.message_handler(commands=['start'])
def send_welcome(message):
    user_id = message.from_user.id
    if user_id not in balances:
        balances[user_id] = 100  # Yangi foydalanuvchiga 100 coin
    bot.reply_to(
        message,
        "👋 Xush kelibsiz!\n"
        "💰 Boshlang‘ich balansingiz: 100 COIN\n\n"
        "🔎 Wallet qidirish uchun 'find wallet' deb yozing.\n"
        "📊 Balansni tekshirish uchun: /balance"
    )

# BALANCE komandasi
@bot.message_handler(commands=['balance'])
def check_balance(message):
    user_id = message.from_user.id
    balance = balances.get(user_id, 0)
    bot.reply_to(message, f"💰 Sizning balansingiz: {balance} COIN")

# FIND WALLET funksiyasi
@bot.message_handler(func=lambda m: True)
def find_wallet(message):
    user_id = message.from_user.id

    # Agar yangi foydalanuvchi bo‘lsa
    if user_id not in balances:
        balances[user_id] = 100

    text = message.text.lower()

    # Wallet qidirish
    if text == "find wallet":
        chance = random.randint(1, 10)
        if chance > 6:
            prize = random.randint(5, 50)
            balances[user_id] += prize
            bot.reply_to(
                message,
                f"✅ Wallet topildi!\n"
                f"🎉 Siz {prize} COIN yutdingiz!\n"
                f"💰 Joriy balansingiz: {balances[user_id]} COIN"
            )
        else:
            bot.reply_to(message, "❌ Wallet topilmadi, yana urinib ko‘ring.")

    # Admin panel buyruqlari
    elif text.startswith("/admin") and user_id in ADMINS:
        bot.reply_to(message, 
            "🔧 Admin Panel:\n"
            "/allusers - barcha foydalanuvchilar soni\n"
            "/stats - umumiy statistika\n"
            "/addcoin [user_id] [miqdor] - coin qo‘shish\n"
            "/removecoin [user_id] [miqdor] - coin ayirish\n"
            "/check [user_id] - foydalanuvchi balansini ko‘rish"
        )

    elif text.startswith("/allusers") and user_id in ADMINS:
        bot.reply_to(message, f"👥 Jami foydalanuvchilar: {len(balances)} ta")

    elif text.startswith("/stats") and user_id in ADMINS:
        total_coins = sum(balances.values())
        bot.reply_to(message, 
            f"📊 Statistika:\n"
            f"👥 Foydalanuvchilar: {len(balances)} ta\n"
            f"💰 Jami coinlar: {total_coins}"
        )

    elif text.startswith("/addcoin") and user_id in ADMINS:
        try:
            _, uid, amount = text.split()
            uid = int(uid)
            amount = int(amount)
            balances[uid] = balances.get(uid, 0) + amount
            bot.reply_to(message, f"✅ {uid} foydalanuvchiga {amount} coin qo‘shildi!")
        except:
            bot.reply_to(message, "❌ Format: /addcoin user_id miqdor")

    elif text.startswith("/removecoin") and user_id in ADMINS:
        try:
            _, uid, amount = text.split()
            uid = int(uid)
            amount = int(amount)
            balances[uid] = max(0, balances.get(uid, 0) - amount)
            bot.reply_to(message, f"✅ {uid} foydalanuvchidan {amount} coin ayirildi!")
        except:
            bot.reply_to(message, "❌ Format: /removecoin user_id miqdor")

    elif text.startswith("/check") and user_id in ADMINS:
        try:
            _, uid = text.split()
            uid = int(uid)
            bot.reply_to(message, f"👤 {uid} foydalanuvchi balansi: {balances.get(uid, 0)} COIN")
        except:
            bot.reply_to(message, "❌ Format: /check user_id")

    else:
        if user_id in ADMINS and text.startswith("/"):
            bot.reply_to(message, "❓ Noto‘g‘ri admin komanda")
        elif text.startswith("/"):
            bot.reply_to(message, "⚠️ Bu buyruq mavjud emas!")

# Botni ishga tushirish
bot.polling()