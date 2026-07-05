import logging
import os

from telegram import LabeledPrice, Update
from telegram.ext import Application, CommandHandler, ContextTypes, MessageHandler, PreCheckoutQueryHandler, filters


logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO,
)

BOT_TOKEN = os.getenv("BOT_TOKEN")
PAYLOAD = "test_1_star_payment"


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    text = (
        "Hi! This is a test Telegram Stars bot.\n\n"
        "Use /buy to pay 1 Star."
    )
    await update.message.reply_text(text)


async def buy(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    chat_id = update.effective_chat.id
    prices = [LabeledPrice(label="Test item (1 Star)", amount=1)]

    await context.bot.send_invoice(
        chat_id=chat_id,
        title="Test payment",
        description="Testing Telegram Stars payment (1 Star).",
        payload=PAYLOAD,
        provider_token="",  # Empty for Telegram Stars (XTR)
        currency="XTR",
        prices=prices,
        start_parameter="test-stars-payment",
    )


async def precheckout_callback(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    query = update.pre_checkout_query
    if query.invoice_payload != PAYLOAD:
        await query.answer(ok=False, error_message="Something went wrong. Try again.")
        return
    await query.answer(ok=True)


async def successful_payment_callback(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    payment = update.message.successful_payment
    await update.message.reply_text(
        f"Payment successful. You paid {payment.total_amount} {payment.currency}."
    )


def main() -> None:
    if not BOT_TOKEN:
        raise RuntimeError("BOT_TOKEN is missing. Set it before running the bot.")

    app = Application.builder().token(BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("buy", buy))
    app.add_handler(PreCheckoutQueryHandler(precheckout_callback))
    app.add_handler(MessageHandler(filters.SUCCESSFUL_PAYMENT, successful_payment_callback))

    app.run_polling()


if __name__ == "__main__":
    main()
