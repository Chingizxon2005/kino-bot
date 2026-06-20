import telebot

TOKEN = '8778713494:AAEhuxDfz1ktSTNPSVIwmg3HVRP4tOFJbB8'
bot = telebot.TeleBot(TOKEN)

# Sizning ID raqamingiz
MY_ID = 969761766 

# Videolar ro'yxati
videos = {
    "kino": "BAACAgIAAxkBAAMDajakvdV4cQcgV_W5fTmLRrkHsY8AAsihAAJSeHFJUWBlsO_VIsE8BA",
    "shaxzod": "BAACAgIAAxkBAAMPajayaHa2UdZAiTKL-Y7lsrh4Y1kAAurDAALpqrhJcUGFb6o7Los8BA"
}

@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.reply_to(message, "Salom! Botimizga xush kelibsiz.\nIltimos, kino kodini yuboring.")

@bot.message_handler(func=lambda message: True)
def handle_all(message):
    # Admin (sizga) xabar yuborish
    if message.chat.id != MY_ID:
        bot.send_message(MY_ID, f"Yangi xabar!\nKimdan: @{message.from_user.username}\nMatn: {message.text}")
    
    # Videoni yuborish yoki ID olish
    text = message.text.lower()
    if text in videos:
        bot.send_video(message.chat.id, videos[text])
    elif message.content_type == 'video':
        bot.reply_to(message, f"File ID: {message.video.file_id}")
    elif text != "/start":
        bot.reply_to(message, "Bunday nomli video topilmadi!")

print("Bot ishga tushdi...")
bot.polling()