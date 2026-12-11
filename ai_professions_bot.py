
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Telegram-бот по теме проектной работы:
«Чем искусственный интеллект помогает профессиям»
Автор проекта: Хасанов Карим Ринатович, 10 «Э» класс

Установка:
  pip install python-telegram-bot==21.6

Запуск:
  1. Создай бота у @BotFather → получи TOKEN
  2. Вставь TOKEN ниже
  3. python ai_professions_bot.py
"""

import logging
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup, ReplyKeyboardMarkup, KeyboardButton
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    CallbackQueryHandler,
    ContextTypes,
    filters,
)

# ==================== НАСТРОЙКИ ====================
# Вставь сюда токен от @BotFather
BOT_TOKEN = "9183115151:AAGDqAWnTOGlWtVSPrYfon6HN8irUrgs_O8"

# ==================== ДАННЫЕ ПРОЕКТА ====================

PROJECT_INFO = {
    "title": "Чем искусственный интеллект помогает профессиям",
    "author": "Хасанов Карим Ринатович",
    "class": "10 «Э» класс",
    "year": "2025 / 2026 учебный год",
}

PROFESSIONS = {
    "medicine": {
        "name": "🩺 Медицина",
        "short": "Диагностика, персонализированное лечение, роботохирургия",
        "text": (
            "🔹 <b>Диагностика заболеваний</b>\n"
            "Алгоритмы анализируют снимки МРТ, КТ и рентген. "
            "Находят признаки рака, меланомы, ретинопатии с точностью, "
            "сопоставимой с опытными врачами-радиологами.\n\n"
            "🔹 <b>Персонализированная медицина</b>\n"
            "ИИ подбирает лечение с учётом генетики, образа жизни "
            "и сопутствующих заболеваний. Снижает риск побочных эффектов.\n\n"
            "🔹 <b>Роботохирургия и ассистенты</b>\n"
            "Хирургические роботы проводят операции с высокой точностью. "
            "Виртуальные ассистенты помогают с документацией и анализом симптомов."
        ),
    },
    "education": {
        "name": "📚 Образование",
        "short": "Адаптивное обучение, помощь учителю, виртуальные репетиторы",
        "text": (
            "🔹 <b>Адаптивное обучение</b>\n"
            "Система анализирует, как ученик справляется с заданиями, "
            "и автоматически подстраивает сложность материала.\n\n"
            "🔹 <b>Помощь учителю</b>\n"
            "ИИ берёт на себя проверку тестов, формирование отчётов "
            "и подбор дополнительных материалов. Учитель больше времени "
            "уделяет живому общению с учениками.\n\n"
            "🔹 <b>Виртуальные репетиторы</b>\n"
            "Чат-боты объясняют материал, помогают с домашними заданиями "
            "и тренируют навыки. Доступны круглосуточно."
        ),
    },
    "law": {
        "name": "⚖️ Юриспруденция",
        "short": "Анализ документов, судебная практика, прогноз исхода дел",
        "text": (
            "🔹 <b>Анализ документов</b>\n"
            "Системы за минуты анализируют сотни страниц договоров, "
            "находят опасные формулировки и противоречия.\n\n"
            "🔹 <b>Поиск судебной практики</b>\n"
            "ИИ находит релевантные судебные решения с учётом "
            "смыслового содержания, а не только ключевых слов.\n\n"
            "🔹 <b>Прогнозирование исхода дел</b>\n"
            "На основе большого массива решений ИИ оценивает "
            "вероятность того или иного исхода."
        ),
    },
    "engineering": {
        "name": "⚙️ Инженерия и промышленность",
        "short": "Генеративное проектирование, предиктивное обслуживание",
        "text": (
            "🔹 <b>Генеративное проектирование</b>\n"
            "Инженер задаёт требования — ИИ генерирует множество "
            "вариантов конструкции: легче, прочнее, экономнее.\n\n"
            "🔹 <b>Предиктивное обслуживание</b>\n"
            "Датчики + ИИ предсказывают, когда деталь выйдет из строя. "
            "Ремонт проводят заранее, избегая аварий.\n\n"
            "🔹 <b>Контроль качества</b>\n"
            "Компьютерное зрение замечает мельчайшие дефекты "
            "на конвейере в режиме реального времени."
        ),
    },
    "creative": {
        "name": "🎨 Творческие профессии",
        "short": "Дизайн, музыка, текст и контент",
        "text": (
            "🔹 <b>Дизайн и графика</b>\n"
            "Нейросети генерируют изображения, логотипы и макеты "
            "по текстовому описанию. Дизайнер дорабатывает лучшие варианты.\n\n"
            "🔹 <b>Музыка и звук</b>\n"
            "ИИ помогает создавать мелодии, аранжировки и фоновую музыку "
            "для видео, игр и рекламы.\n\n"
            "🔹 <b>Текст и контент</b>\n"
            "Языковые модели генерируют черновики, предлагают заголовки "
            "и помогают структурировать материал. Финальная правка — за человеком."
        ),
    },
    "transport": {
        "name": "🚚 Транспорт и логистика",
        "short": "Беспилотный транспорт, оптимизация маршрутов, умный город",
        "text": (
            "🔹 <b>Беспилотный транспорт</b>\n"
            "Автономные автомобили и системы помощи водителю "
            "(распознавание пешеходов, автоторможение) повышают безопасность.\n\n"
            "🔹 <b>Оптимизация маршрутов</b>\n"
            "ИИ учитывает пробки, погоду, загруженность складов — "
            "сокращает время доставки и расход топлива.\n\n"
            "🔹 <b>Управление городским транспортом</b>\n"
            "В умных городах ИИ управляет светофорами и помогает "
            "планировать расписание общественного транспорта."
        ),
    },
}

WHAT_IS_AI = (
    "🤖 <b>Что такое искусственный интеллект?</b>\n\n"
    "ИИ — область информатики, которая создаёт системы, способные "
    "выполнять задачи, обычно требующие человеческого интеллекта:\n"
    "• распознавание речи и изображений\n"
    "• принятие решений\n"
    "• перевод и генерация текста\n"
    "• прогнозирование\n"
    "• обучение на основе данных\n\n"
    "<b>Ключевые технологии:</b>\n"
    "• <b>Машинное обучение</b> — компьютер сам находит закономерности в данных\n"
    "• <b>Нейронные сети</b> — имитируют работу мозга, сильны в распознавании и генерации\n\n"
    "Важно: ИИ <b>не заменяет</b> человека, а становится мощным помощником, "
    "беря на себя рутину и точные операции."
)

PROS = (
    "✅ <b>Преимущества использования ИИ</b>\n\n"
    "• Повышение скорости и точности выполнения задач\n"
    "• Снижение количества ошибок (человеческий фактор)\n"
    "• Освобождение специалистов от рутинной работы\n"
    "• Возможность обрабатывать огромные объёмы данных\n"
    "• Появление новых профессий, связанных с ИИ"
)

CONS = (
    "⚠️ <b>Риски и вызовы</b>\n\n"
    "• Возможное сокращение рабочих мест в некоторых профессиях\n"
    "• Зависимость от технологий и риск сбоев\n"
    "• Вопросы этики, конфиденциальности и ответственности\n"
    "• Необходимость постоянного обучения новым инструментам\n"
    "• Риск чрезмерного доверия алгоритмам без критической оценки"
)

CONCLUSION = (
    "💡 <b>Главный вывод проекта</b>\n\n"
    "Искусственный интеллект — <b>не замена человека</b>, "
    "а мощный помощник.\n\n"
    "Будущее принадлежит специалистам, которые умеют "
    "эффективно использовать ИИ в своей работе. "
    "Не конкурировать с технологиями, а применять их "
    "для решения более сложных и творческих задач.\n\n"
    "Для школьников важно развивать:\n"
    "• цифровую грамотность\n"
    "• критическое мышление\n"
    "• профессиональную экспертизу\n"
    "• этику и ответственность"
)

ABOUT = (
    f"📄 <b>О проекте</b>\n\n"
    f"<b>Тема:</b> {PROJECT_INFO['title']}\n"
    f"<b>Автор:</b> {PROJECT_INFO['author']}\n"
    f"<b>Класс:</b> {PROJECT_INFO['class']}\n"
    f"<b>Год:</b> {PROJECT_INFO['year']}\n\n"
    f"Этот бот создан как <b>продукт</b> проектной работы "
    f"и помогает быстро узнать, как искусственный интеллект "
    f"помогает разным профессиям."
)

# ==================== КЛАВИАТУРЫ ====================

def main_keyboard():
    keyboard = [
        [KeyboardButton("🤖 Что такое ИИ"), KeyboardButton("💼 Профессии")],
        [KeyboardButton("✅ Преимущества"), KeyboardButton("⚠️ Риски")],
        [KeyboardButton("💡 Вывод"), KeyboardButton("📄 О проекте")],
        [KeyboardButton("ℹ️ Помощь")],
    ]
    return ReplyKeyboardMarkup(keyboard, resize_keyboard=True)

def professions_keyboard():
    keyboard = [
        [InlineKeyboardButton("🩺 Медицина", callback_data="prof_medicine")],
        [InlineKeyboardButton("📚 Образование", callback_data="prof_education")],
        [InlineKeyboardButton("⚖️ Юриспруденция", callback_data="prof_law")],
        [InlineKeyboardButton("⚙️ Инженерия", callback_data="prof_engineering")],
        [InlineKeyboardButton("🎨 Творчество", callback_data="prof_creative")],
        [InlineKeyboardButton("🚚 Транспорт", callback_data="prof_transport")],
        [InlineKeyboardButton("◀️ Назад", callback_data="back_main")],
    ]
    return InlineKeyboardMarkup(keyboard)

def back_to_professions_keyboard():
    keyboard = [
        [InlineKeyboardButton("◀️ К списку профессий", callback_data="back_professions")],
    ]
    return InlineKeyboardMarkup(keyboard)

# ==================== ОБРАБОТЧИКИ ====================

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    text = (
        f"Привет, {user.first_name}! 👋\n\n"
        f"Я бот по теме проектной работы:\n"
        f"<b>«{PROJECT_INFO['title']}»</b>\n\n"
        f"Автор: {PROJECT_INFO['author']}, {PROJECT_INFO['class']}\n\n"
        f"Выбери раздел в меню ниже 👇"
    )
    await update.message.reply_text(
        text,
        parse_mode="HTML",
        reply_markup=main_keyboard(),
    )

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = (
        "ℹ️ <b>Помощь</b>\n\n"
        "Доступные команды:\n"
        "/start — главное меню\n"
        "/help — эта справка\n"
        "/professions — список профессий\n"
        "/ai — что такое ИИ\n"
        "/pros — преимущества\n"
        "/cons — риски\n"
        "/conclusion — вывод проекта\n"
        "/about — о проекте\n\n"
        "Или используй кнопки внизу экрана."
    )
    await update.message.reply_text(text, parse_mode="HTML", reply_markup=main_keyboard())

async def show_ai(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(WHAT_IS_AI, parse_mode="HTML", reply_markup=main_keyboard())

async def show_pros(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(PROS, parse_mode="HTML", reply_markup=main_keyboard())

async def show_cons(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(CONS, parse_mode="HTML", reply_markup=main_keyboard())

async def show_conclusion(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(CONCLUSION, parse_mode="HTML", reply_markup=main_keyboard())

async def show_about(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(ABOUT, parse_mode="HTML", reply_markup=main_keyboard())

async def show_professions(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = (
        "💼 <b>Как ИИ помогает профессиям</b>\n\n"
        "Выбери профессию, чтобы узнать подробнее:"
    )
    await update.message.reply_text(
        text,
        parse_mode="HTML",
        reply_markup=professions_keyboard(),
    )

async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    data = query.data

    if data == "back_main":
        await query.edit_message_text(
            "Выбери раздел в меню ниже 👇",
            reply_markup=None,
        )
        return

    if data == "back_professions":
        text = (
            "💼 <b>Как ИИ помогает профессиям</b>\n\n"
            "Выбери профессию, чтобы узнать подробнее:"
        )
        await query.edit_message_text(
            text,
            parse_mode="HTML",
            reply_markup=professions_keyboard(),
        )
        return

    if data.startswith("prof_"):
        key = data.replace("prof_", "")
        if key in PROFESSIONS:
            p = PROFESSIONS[key]
            text = f"{p['name']}\n\n{p['text']}"
            await query.edit_message_text(
                text,
                parse_mode="HTML",
                reply_markup=back_to_professions_keyboard(),
            )

async def text_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text.strip()

    if text in ("🤖 Что такое ИИ", "Что такое ИИ"):
        await show_ai(update, context)
    elif text in ("💼 Профессии", "Профессии"):
        await show_professions(update, context)
    elif text in ("✅ Преимущества", "Преимущества"):
        await show_pros(update, context)
    elif text in ("⚠️ Риски", "Риски"):
        await show_cons(update, context)
    elif text in ("💡 Вывод", "Вывод"):
        await show_conclusion(update, context)
    elif text in ("📄 О проекте", "О проекте"):
        await show_about(update, context)
    elif text in ("ℹ️ Помощь", "Помощь"):
        await help_command(update, context)
    else:
        await update.message.reply_text(
            "Не понял 😕 Используй кнопки меню или команду /help",
            reply_markup=main_keyboard(),
        )

# ==================== ЗАПУСК ====================

def main():
    if BOT_TOKEN == "ВСТАВЬ_СЮДА_ТОКЕН_ОТ_BOTFATHER":
        print("=" * 50)
        print("ОШИБКА: Не указан токен бота!")
        print()
        print("1. Открой Telegram → найди @BotFather")
        print("2. Отправь /newbot и следуй инструкциям")
        print("3. Скопируй полученный TOKEN")
        print("4. Вставь его в переменную BOT_TOKEN в начале файла")
        print("=" * 50)
        return

    logging.basicConfig(
        format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
        level=logging.INFO,
    )

    app = Application.builder().token(BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(CommandHandler("ai", show_ai))
    app.add_handler(CommandHandler("pros", show_pros))
    app.add_handler(CommandHandler("cons", show_cons))
    app.add_handler(CommandHandler("conclusion", show_conclusion))
    app.add_handler(CommandHandler("about", show_about))
    app.add_handler(CommandHandler("professions", show_professions))
    app.add_handler(CallbackQueryHandler(button_handler))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, text_handler))

    print("Бот запущен! Нажми Ctrl+C для остановки.")
    app.run_polling(allowed_updates=Update.ALL_TYPES)

if __name__ == "__main__":
    main()
