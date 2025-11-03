from keep_alive import keep_alive
keep_alive()
from telegram import Update, ReplyKeyboardMarkup
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes, Defaults
from telegram.constants import ParseMode #для ссылок
import os
from dotenv import load_dotenv
load_dotenv()
TOKEN = os.getenv("BOT_TOKEN")

# --- Команда /start ---
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [["📅 Расписание"], ["📞 Контактная информация"], ["📄 Договор"]]
#one_time_keyboard=False -> кнопки не исчезают после нажатия
    #resize_keyboard=True -> кнопки адаптируются под экран
    reply_markup = ReplyKeyboardMarkup(keyboard, resize_keyboard=True, one_time_keyboard=False)
    await update.message.reply_text(
        "Здравствуйте! 👋\nВыберите интересующий пункт меню:",
        reply_markup=reply_markup
    )
# --- Обработка сообщений ---
async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text
     # --- Меню по умолчанию ---
    main_menu = ReplyKeyboardMarkup(
    [["📅 Расписание"], ["📞 Контактная информация"], ["📄 Договор"]],
    resize_keyboard=True
    )
 
    # --- Меню без кнопки контактов ---
    menu_without_contacts = ReplyKeyboardMarkup(
       [["📅 Расписание"], ["📄 Договор"]],
       resize_keyboard=True
    )
     # --- Меню без кнопки договор ---
    menu_without_dogovor = ReplyKeyboardMarkup(
       [["📅 Расписание"], ["📞 Контактная информация"]],
       resize_keyboard=True
    )
     # --- Меню Расписания ---
    menu_raspisanie = ReplyKeyboardMarkup(
       [
           ["Математика", "Физика и русский язык"], ["📞 Контактная информация"], ["📄 Договор"]],
       resize_keyboard=True
    )
    if text == "📅 Расписание":
       await update.message.reply_text(
            "📅 Расписание занятий:\n\n"
            "Пн–Пт: 9:00 – 18:00\n"
            "Сб: 10:00 – 14:00\n"
            "Вс: выходной 💤",
            reply_markup=menu_raspisanie
        )

    elif text == "📞 Контактная информация":
        await update.message.reply_text(
            "Залевская Татьяна Владимировна\n\n"
            "Телефон: +7 (929) 246-50-22\n\n"
            "Другие мессенджеры:\n"
            '<a href="https://vk.com/club151449219">VK</a>\n'
            '<a href="https://wa.me/79292465022">WhatsApp</a>\n\n'
            "Банки для переводов:\n"
            "💳 Т-Банк\n"
            "💳 ВТБ\n"
            "💳 Сбербанк",
            reply_markup=menu_without_contacts
        )

    elif text == "📄 Договор":
        await update.message.reply_text(
            "📄 Ознакомиться с договором можно по ссылке:\n"
            "https://example.com/dogovor.pdf",
            reply_markup=menu_without_dogovor
        )

    elif text == "⬅️ Назад":
        await update.message.reply_text(
            "Возврат в главное меню 👇",
            reply_markup=main_menu
        )

    else:
        await update.message.reply_text(
            "Выберите пункт меню из списка 🙂",
            reply_markup=main_menu
        )
   # --- Точка входа ---
def main():
    defaults = Defaults(parse_mode=ParseMode.HTML) #для отображения ссылок
    app = Application.builder() \
          .token(TOKEN) \
          .defaults(defaults) \
          .build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

    print("✅ Бот запущен. Нажмите Ctrl+C для остановки.")
    app.run_polling()

if __name__ == "__main__":
    main()
