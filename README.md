# 🤖 CHIRAG AI — Telegram Chatbot on VPS

An AI-powered Telegram chatbot built with Python and integrated with the CHIRAG AI backend. Deploy it on an Ubuntu VPS and interact with your AI directly through Telegram.

**Created by [Build With Chirag](https://github.com/reactionboy415-collab)**

---

## ✨ Features

- AI-powered Telegram conversations
- Simple Telegram commands: `/start`, `/help`, `/ping`
- Python-based implementation
- Environment-variable configuration
- Ubuntu VPS deployment
- Background execution
- Systemd service for automatic restart
- Easy setup using copy-paste terminal commands

---

## 📋 Requirements

- Ubuntu 22.04 / 24.04 VPS
- Python 3
- Git
- Telegram bot token from [@BotFather](https://t.me/BotFather)
- Internet connection

---

# 🚀 1. Connect to Your VPS

Open PowerShell, Terminal, or any SSH client.

```bash
ssh root@YOUR_SERVER_IP
```

Replace `YOUR_SERVER_IP` with your VPS IP address.

---

# ⚙️ 2. Install Required Packages

```bash
sudo apt update && sudo apt upgrade -y
```

```bash
sudo apt install git python3 python3-pip python3-venv nano -y
```

Check Python:

```bash
python3 --version
```

Check Git:

```bash
git --version
```

---

# 📥 3. Clone the GitHub Repository

```bash
git clone https://github.com/reactionboy415-collab/chirag-ai-chatbot-vps.git
```

Enter the project directory:

```bash
cd chirag-ai-chatbot-vps
```

---

# 🐍 4. Create a Python Virtual Environment

```bash
python3 -m venv venv
```

Activate it:

```bash
source venv/bin/activate
```

Upgrade pip:

```bash
python -m pip install --upgrade pip
```

---

# 📦 5. Install Python Dependencies

```bash
pip install -r requirements.txt
```

---

# 🔐 6. Configure Environment Variables

Create your environment file:

```bash
cp .env.example .env
```

Open it:

```bash
nano .env
```

Add your configuration:

```env
BOT_TOKEN=YOUR_TELEGRAM_BOT_TOKEN
AI_API=https://ljxoyygsyiqnmndyhrhc.supabase.co/functions/v1/ai
```

Replace `YOUR_TELEGRAM_BOT_TOKEN` with your actual token.

Save the file:

- `CTRL + O` → Enter
- `CTRL + X`

Restrict access to the environment file:

```bash
chmod 600 .env
```

**Important:** Never upload your `.env` file or Telegram bot token to GitHub.

---

# ▶️ 7. Start the Telegram Bot

Run:

```bash
python bot.py
```

If everything is configured correctly, the bot should start.

Open Telegram and send `/start` to your bot.

To stop the bot, press `CTRL + C`.

---

# 🔄 8. Run the Bot in the Background (NOHUP)

To keep the bot running after closing your SSH session:

```bash
nohup ./venv/bin/python -u bot.py > bot.log 2>&1 &
```

Check logs:

```bash
tail -f bot.log
```

Check whether the bot is running:

```bash
pgrep -af 'bot.py'
```

Stop the background process:

```bash
pkill -f '[b]ot.py'
```

Restart it:

```bash
nohup ./venv/bin/python -u bot.py > bot.log 2>&1 &
```

**Note:** NOHUP keeps the process running after SSH disconnects, but it does not automatically restart the bot after a VPS reboot or process crash.

---

# ⚡ 9. Enable Automatic Restart Using SYSTEMD

For a more reliable deployment, use a systemd service.

First, check your project location:

```bash
pwd
```

If your project is located at `/root/chirag-ai-chatbot-vps`, create the service:

```bash
nano /etc/systemd/system/chirag-ai.service
```

Paste:

```ini
[Unit]
Description=CHIRAG AI Telegram Bot
After=network-online.target
Wants=network-online.target

[Service]
Type=simple
User=root
WorkingDirectory=/root/chirag-ai-chatbot-vps
ExecStart=/root/chirag-ai-chatbot-vps/venv/bin/python -u /root/chirag-ai-chatbot-vps/bot.py
Restart=always
RestartSec=5

[Install]
WantedBy=multi-user.target
```

If your project is in another directory, update the paths before saving.

Save using `CTRL + O`, Enter, and `CTRL + X`.

Reload systemd:

```bash
systemctl daemon-reload
```

Enable automatic startup:

```bash
systemctl enable chirag-ai
```

Start the service:

```bash
systemctl start chirag-ai
```

Check service status:

```bash
systemctl status chirag-ai
```

View live logs:

```bash
journalctl -u chirag-ai -f
```

Restart the bot:

```bash
systemctl restart chirag-ai
```

Stop the bot:

```bash
systemctl stop chirag-ai
```

Disable automatic startup:

```bash
systemctl disable chirag-ai
```

**Important:** Choose either NOHUP or SYSTEMD to manage the bot. Do not run both simultaneously.

---

# 🛠️ 10. Troubleshooting

### Problem: Module Not Found

Run:

```bash
source venv/bin/activate
pip install -r requirements.txt
```

### Problem: Bot Not Responding

Check logs:

```bash
tail -n 100 bot.log
```

For systemd:

```bash
journalctl -u chirag-ai -n 100 --no-pager
```

### Problem: Invalid Telegram Token

Check your `.env` configuration:

```bash
nano .env
```

Make sure your bot token is correct.

### Problem: Bot Already Running

Check:

```bash
pgrep -af 'bot.py'
```

If using systemd:

```bash
systemctl status chirag-ai
```

---

# 📁 Project Structure

```text
chirag-ai-chatbot-vps/
│
├── bot.py
├── requirements.txt
├── .env.example
├── .gitignore
├── README.md
├── LICENSE
│
└── venv/
```

The `.env` file is created locally during setup and should never be committed to GitHub.

---

# 🔒 Security Notes

- Never share your Telegram bot token.
- Never upload `.env` to GitHub.
- Keep your VPS packages updated.
- Use a strong SSH password or SSH keys.
- If a token is exposed, revoke it through BotFather and generate a new one.

---

# ⚠️ Important Information

- The bot depends on an external AI API endpoint.
- API availability, response format, and usage limits may change.
- A running VPS does not guarantee uninterrupted service.
- SYSTEMD can restart the bot after a crash or VPS reboot, provided the VPS and network are available.

---

# 👨‍💻 Developer

**Build With Chirag**

GitHub: https://github.com/reactionboy415-collab

Repository: https://github.com/reactionboy415-collab/chirag-ai-chatbot-vps

---

⭐ If you find this project useful, consider giving the repository a star!

**Build. Automate. Innovate.** ⚡
