import logging
import os
from typing import Any

import httpx
from dotenv import load_dotenv
from telegram import Update
from telegram.constants import ChatAction
from telegram.ext import Application, CommandHandler, ContextTypes, MessageHandler, filters

load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN", "").strip()
AI_API = os.getenv(
    "AI_API",
    "https://ljxoyygsyiqnmndyhrhc.supabase.co/functions/v1/ai",
).strip()

logging.basicConfig(
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
    level=logging.INFO,
)
logger = logging.getLogger("chirag_ai")


def extract_ai_text(data: Any) -> str:
    """Extract readable text from common AI API response formats."""
    if isinstance(data, str):
        return data.strip()
    if isinstance(data, list):
        return "\n".join(
            text for item in data if (text := extract_ai_text(item))
        )
    if isinstance(data, dict):
        for key in ("response", "answer", "output", "text", "message", "content"):
            value = data.get(key)
            if isinstance(value, str) and value.strip():
                return value.strip()

        choices = data.get("choices")
        if isinstance(choices, list) and choices and isinstance(choices[0], dict):
            first = choices[0]
            message = first.get("message")
            if isinstance(message, dict):
                value = message.get("content")
                if isinstance(value, str) and value.strip():
                    return value.strip()
            if isinstance(first.get("text"), str):
                return first["text"].strip()

        for key in ("data", "result"):
            if data.get(key) is not None:
                result = extract_ai_text(data[key])
                if result:
                    return result
    return ""


async def ask_ai(prompt: str) -> str:
    timeout = httpx.Timeout(90.0, connect=15.0)
    async with httpx.AsyncClient(timeout=timeout) as client:
        response = await client.post(
            AI_API,
            json={"json": True, "prompt": prompt},
        )
        response.raise_for_status()
        try:
            payload = response.json()
        except ValueError:
            payload = response.text.strip()
    answer = extract_ai_text(payload)
    return answer or (payload if isinstance(payload, str) else str(payload))


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    if update.message:
        await update.message.reply_text(
            "👋 Welcome to CHIRAG AI!\n\n"
            "Send me a question or prompt and I'll ask the AI backend "
            "to generate a response.\n\n"
            "/start - Start the bot\n"
            "/ping - Check bot response\n"
            "/help - Show help\n\n"
            "⚡ Build With Chirag"
        )


async def ping(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    if update.message:
        await update.message.reply_text("🏓 Pong! CHIRAG AI is responding.")


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    if update.message:
        await update.message.reply_text(
            "🤖 CHIRAG AI — Help\n\n"
            "/start — Start the bot\n"
            "/ping — Check bot response\n"
            "/help — Show this help\n\n"
            "Send any text message to chat with the AI."
        )


async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    if not update.message or not update.message.text:
        return
    prompt = update.message.text.strip()
    if not prompt:
        return

    try:
        await context.bot.send_chat_action(
            chat_id=update.effective_chat.id,
            action=ChatAction.TYPING,
        )
        answer = await ask_ai(prompt)
        if not answer:
            answer = "Sorry, the AI backend returned an empty response."
        for index in range(0, len(answer), 4000):
            await update.message.reply_text(answer[index:index + 4000])
    except httpx.HTTPStatusError as exc:
        logger.error("AI endpoint returned HTTP %s", exc.response.status_code)
        await update.message.reply_text(
            "⚠️ The AI service returned an error. Please try again later."
        )
    except httpx.RequestError:
        logger.exception("Could not connect to AI endpoint")
        await update.message.reply_text(
            "⚠️ Could not connect to the AI service. Please try again later."
        )
    except Exception:
        logger.exception("Unexpected message-handler error")
        await update.message.reply_text(
            "⚠️ Something went wrong while processing your message."
        )


def main() -> None:
    if not BOT_TOKEN or BOT_TOKEN == "PASTE_YOUR_TELEGRAM_BOT_TOKEN_HERE":
        raise RuntimeError(
            "BOT_TOKEN is missing. Copy .env.example to .env and add your token."
        )
    if not AI_API:
        raise RuntimeError("AI_API is empty. Check your .env configuration.")

    app = Application.builder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("ping", ping))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

    logger.info("CHIRAG AI BOT STARTED")
    app.run_polling(drop_pending_updates=True)


if __name__ == "__main__":
    main()
