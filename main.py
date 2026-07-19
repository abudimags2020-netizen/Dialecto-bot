import os
os.system("pip install pyTelegramBotAPI")
import telebot

TOKEN = os.getenv('TOKEN') 
bot = telebot.TeleBot(TOKEN)
BOT_NAME = "Dialecto"

CONTENT = {'🇬🇧 English': {}}
CONTENT['🇬🇧 English']['Airport'] = {
    '1. Before Travel': [
        {'id': 1, 'قاعدة': 'Book a ticket', 'معنى': 'احجز تذكرة'},
        {'id': 2, 'قاعدة': 'Visa', 'معنى': 'تأشيرة'},
        {'id': 3, 'قاعدة': 'Passport', 'معنى': 'جواز سفر'},
    ],
    '2. At Airport': [
        {'id': 6, 'قاعدة': 'Check-in Counter', 'معنى': 'كاونتر التسجيل'},
        {'id': 7, 'قاعدة': 'Boarding Pass', 'معنى': 'بطاقة الصعود'},
    ],
    'Phrases': [
        {'id': 1, 'قاعدة': 'Where is my passport?', 'معنى': 'جوازي وين؟'},
    ]
}

DIALECTS = {'🇬🇧 English': {}}
DIALECTS['🇬🇧 English']['🇺🇸 USA'] = {6:'Check-in Counter', 7:'Boarding Pass', 3:'Check'}
DIALECTS['🇬🇧 English']['🇬🇧 UK'] = {6:'Check-in Desk', 7:'Boarding Card', 3:'Bill'}
DIALECTS['🇬🇧 English']['🇮🇳 India'] = {6:'Check-in Counter', 7:'Boarding Pass', 3:'Bill'}
DIALECTS['🇬🇧 English']['🇳🇬 Nigeria'] = {6:'Check-in Counter', 7:'Boarding Pass', 3:'Check'}
DIALECTS['🇬🇧 English']['🇦🇺 Australia'] = {6:'Check-in Counter', 7:'Boarding Pass', 3:'Bill'}

@bot.message_handler(commands=['start'])
def start(message):
    markup = telebot.types.ReplyKeyboardMarkup(resize_keyboard=True)
    markup.add('Airport')
    bot.send_message(message.chat.id, f"Welcome to {BOT_NAME} 🔥\nLearn English with 5 Accents\n\nChoose a topic:", reply_markup=markup)

@bot.message_handler(func=lambda m: m.text == 'Airport')
def airport(message):
    markup = telebot.types.ReplyKeyboardMarkup(resize_keyboard=True)
    markup.add('🇺🇸 USA', '🇬🇧 UK', '🇮🇳 India', '🇳🇬 Nigeria', '🇦🇺 Australia')
    bot.send_message(message.chat.id, "Choose an accent:", reply_markup=markup)

bot.polling()
