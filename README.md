# CHIRAG AI — Telegram Bot

A Python Telegram bot that forwards text prompts to the CHIRAG AI HTTP backend and sends the generated response back to Telegram.

**Project:** Build With Chirag

## Features

- `/start`, `/ping`, and `/help` commands
- Forwards text prompts to the configured AI endpoint
- Sends AI responses back to Telegram
- Handles common HTTP and network errors
- Loads credentials from a local `.env` file
- Can run in the background on a Linux VPS

## Requirements

- Python 3.10+
- A Telegram bot token from [@BotFather](https://t.me/BotFather)
- Internet access and access to the configured AI endpoint

## 1. Download the project

Clone your GitHub repository, or download the ZIP and extract it.

```bash
git clone https://github.com/YOUR_USERNAME/YOUR_REPOSITORY.git
cd YOUR_REPOSITORY
```

## 2. Create a virtual environment

### Ubuntu / Linux VPS

```bash
python3 -m venv venv
source venv/bin/activate
```

### Windows PowerShell

```powershell
py -m venv venv
.\\venv\\Scripts\\Activate.ps1
```

Install packages:

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## 3. Configure your Telegram token

Create a bot through [@BotFather](https://t.me/BotFather) and copy its token.

Copy the example configuration:

### Ubuntu / Linux

```bash
cp .env.example .env
nano .env
```

### Windows PowerShell

```powershell
Copy-Item .env.example .env
notepad .env
```

Replace the placeholder:

```dotenv
BOT_TOKEN=YOUR_REAL_TELEGRAM_BOT_TOKEN
AI_API=https://ljxoyygsyiqnmndyhrhc.supabase.co/functions/v1/ai
```

Save the file. The application loads `.env` automatically.

**Security:** Never upload `.env` or share your token. The included `.gitignore` excludes it. Commit `.env.example`, not `.env`.

## 4. Start the bot

```bash
python bot.py
```

Open your bot in Telegram, press **Start**, and send a text prompt. Try `/ping` and `/help` too.

Press `Ctrl+C` to stop the foreground process.

## 5. Keep it running after SSH disconnects

On a Linux VPS, from the project directory:

```bash
nohup ./venv/bin/python bot.py > bot.log 2>&1 < /dev/null &
```

Check the process:

```bash
pgrep -af "python bot.py"
```

View logs:

```bash
tail -f bot.log
```

Stop the bot:

```bash
pkill -f "[b]ot.py"
```

`nohup` keeps the process alive after an SSH session disconnects, as long as the VPS/container itself remains running. It does **not** configure restart after a VPS reboot, provider shutdown, or process crash. Use a supported process manager if automatic restart is required.

## Configuration

| Variable | Description |
|---|---|
| `BOT_TOKEN` | Your private Telegram token from BotFather |
| `AI_API` | AI backend endpoint |

The default endpoint is the one used by this project. Its availability, response format, and usage limits are controlled separately from this repository. If it becomes unavailable or its API changes, AI replies may stop working.

## Troubleshooting

**`BOT_TOKEN is missing`**
- Make sure `.env` exists beside `bot.py`.
- Check that `BOT_TOKEN=` contains your real token.

**Bot starts but does not reply**
- Check that the process is running.
- Inspect `bot.log` if running in the background.
- Confirm the token is valid and has not been revoked.

**AI endpoint errors**
- Check internet connectivity and the `AI_API` URL.
- The backend may be unavailable, rate-limited, or may have changed.

**`ModuleNotFoundError`**
```bash
pip install -r requirements.txt
```

## Project files

```text
chirag-ai-telegram-bot/
├── bot.py
├── requirements.txt
├── .env.example
├── .gitignore
├── README.md
└── LICENSE
```

## License

MIT — see [LICENSE](LICENSE).

---

Made with ⚡ by **Build With Chirag**.
