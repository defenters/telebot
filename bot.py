import telebot
import schedule
import time
import os
from datetime import datetime

# Получаем токен и ID из Railway
BOT_TOKEN = os.getenv('BOT_TOKEN')
CHAT_ID = os.getenv('CHAT_ID')

if not BOT_TOKEN or not CHAT_ID:
    print("❌ Не заданы BOT_TOKEN или CHAT_ID в Variables!")
    exit(1)

bot = telebot.TeleBot(BOT_TOKEN)

# Загружаем посты из файла
def load_posts():
    with open('posts.txt', 'r', encoding='utf-8') as f:
        return [line.strip() for line in f if line.strip()]

posts = load_posts()
index = 0

def send_post():
    global index
    if index < len(posts):
        bot.send_message(CHAT_ID, posts[index])
        print(f"[{datetime.now()}] Отправлен пост: {posts[index][:20]}...")
        index += 1
    else:
        print("⚠️ Все посты отправлены")

# Отправляем 2 раза в день
schedule.every().day.at("10:00").do(send_post)
schedule.every().day.at("18:00").do(send_post)

print(f"✅ Бот запущен. Всего постов: {len(posts)}")
while True:
    schedule.run_pending()
    time.sleep(60)