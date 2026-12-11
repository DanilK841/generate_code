import os
import tempfile
import logging
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes
from generate import generate_pdf

# ============ НАСТРОЙКИ ============
BOT_TOKEN = os.getenv("BOT_TOKEN", "ВАШ_ТОКЕН_ОТ_BOTFATHER")
# ===================================

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO
)
logger = logging.getLogger(__name__)


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Привет! Отправь мне Excel-файл (.xlsx) в формате dowland.xlsx — "
        "я сгенерирую PDF с этикетками и пришлю обратно."
    )


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Просто отправь файл Excel (.xlsx).\n"
        "Ожидаемый формат: колонка B (Этикетка), колонка F (Ячейка), данные с 7-й строки."
    )


async def handle_document(update: Update, context: ContextTypes.DEFAULT_TYPE):
    document = update.message.document
    if not document:
        return

    filename = document.file_name or ""
    if not filename.lower().endswith(".xlsx"):
        await update.message.reply_text("Пожалуйста, отправь файл в формате .xlsx")
        return

    await update.message.reply_text("Получил файл, генерирую этикетки...")

    try:
        # Скачиваем файл
        logger.info("Начинаю обработку файла")
        file = await context.bot.get_file(document.file_id)
        with tempfile.NamedTemporaryFile(delete=False, suffix=".xlsx") as tmp_xlsx:
            await file.download_to_drive(tmp_xlsx.name)
            xlsx_path = tmp_xlsx.name
        logger.info("Файл скачан, начинаю генерацию PDF")
        # Генерируем PDF
        with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp_pdf:
            pdf_path = tmp_pdf.name

        generate_pdf(xlsx_path, pdf_path)
        logger.info("PDF сгенерирован, отправляю")
        # Отправляем PDF
        logger.info("Готовлю PDF для отправки")
        with open(pdf_path, "rb") as pdf_file:
            await update.message.reply_document(
                document=pdf_file,
                filename="labels.pdf",
                caption="Готово!"
            )

    except Exception as e:
        logger.exception("Ошибка при обработке файла")
        await update.message.reply_text(f"Ошибка при генерации: {e}")

    finally:
        # Очистка
        for path in (xlsx_path, pdf_path):
            try:
                if path and os.path.exists(path):
                    os.unlink(path)
            except Exception:
                pass


def main():
    if BOT_TOKEN == "ВАШ_ТОКЕН_ОТ_BOTFATHER":
        raise SystemExit("Укажите BOT_TOKEN в переменной окружения или в коде")

    app = Application.builder().token(BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(MessageHandler(filters.Document.ALL, handle_document))

    logger.info("Бот запущен")
    app.run_polling(allowed_updates=Update.ALL_TYPES)


if __name__ == "__main__":
    main()
