# ===== Импорты =====
from telegram import Update
from telegram.constants import ChatAction
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes
from openai import OpenAI
import os  # Для переменных окружения

# ===== 1️⃣ Подключаем токены из переменных окружения =====
TELEGRAM_TOKEN = os.environ["7965392808:AAHmoP3Lu3zBuPyQdi5YSeV99lii41pE24A"]
OPENAI_API_KEY = os.environ["REMOVED"]

# ===== 2️⃣ Создаем клиент OpenAI =====
client = OpenAI(api_key=OPENAI_API_KEY)

# ===== 3️⃣ Функция команды /start =====
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Привет! Я бот с ChatGPT. Напиши мне любое сообщение, и я дам ответ как ChatGPT."
    )

# ===== 4️⃣ Функция обработки сообщений =====
async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_message = update.message.text

    # Показываем, что бот "печатает"
    await context.bot.send_chat_action(chat_id=update.effective_chat.id, action=ChatAction.TYPING)

    # Запрос в ChatGPT
    response = client.chat.completions.create(
        model="gpt-4o-mini",  # Можно заменить на gpt-5, если доступно
        messages=[{"role": "user", "content": user_message}]
    )

    # Берём текст ответа
    answer = response.choices[0].message.content

    # Отправляем пользователю
    await update.message.reply_text(answer)

# ===== 5️⃣ Главная функция запуска бота =====
def main():
    app = ApplicationBuilder().token(TELEGRAM_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

    app.run_polling()

# ===== 6️⃣ Запуск бота =====
if __name__ == "__main__":
    main()
