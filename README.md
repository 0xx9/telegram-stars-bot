# telegram-stars-bot

Minimal bot to test Telegram Stars payments. Sends a 1-Star invoice when you run `/buy`.

Useful as a starting point if you're integrating XTR payments into something bigger.

## Setup

```bash
pip install -r requirements.txt
cp .env.example .env
python bot.py
```

Set `BOT_TOKEN` in `.env` (from @BotFather).

## Commands

- `/start` — intro
- `/buy` — sends a 1-Star test invoice

That's it. Check the [Bot API docs on payments](https://core.telegram.org/bots/api#payments) if you want to extend this.
