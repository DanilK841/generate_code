# Генератор этикеток — Telegram-бот

Бот принимает Excel (.xlsx) в формате dowland и возвращает PDF с этикетками.

## Запуск локально

```bash
pip install -r requirements.txt
export BOT_TOKEN="ваш_токен"
python bot.py
```

## Запуск на VPS (Ubuntu)

### 1. Подготовка сервера

```bash
sudo apt update && sudo apt upgrade -y
sudo apt install python3 python3-pip python3-venv git -y
```

### 2. Клонирование и установка

```bash
git clone https://github.com/ваш-юзер/ваш-репо.git
cd ваш-репо
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### 3. Токен бота

Создайте бота через [@BotFather](https://t.me/BotFather), получите токен.

```bash
export BOT_TOKEN="123456:ABC..."
# или положите в файл .env и загружайте через python-dotenv
```

### 4. Автозапуск через systemd

Создайте `/etc/systemd/system/labels-bot.service`:

```ini
[Unit]
Description=Labels Telegram Bot
After=network.target

[Service]
User=ваш_пользователь
WorkingDirectory=/home/ваш_пользователь/ваш-репо
Environment="BOT_TOKEN=ваш_токен"
ExecStart=/home/ваш_пользователь/ваш-репо/venv/bin/python bot.py
Restart=always
RestartSec=5

[Install]
WantedBy=multi-user.target
```

```bash
sudo systemctl daemon-reload
sudo systemctl enable labels-bot
sudo systemctl start labels-bot
sudo systemctl status labels-bot
```

### 5. Обновление

```bash
cd /home/ваш_пользователь/ваш-репо
git pull
sudo systemctl restart labels-bot
```

## Файлы

- `bot.py` — Telegram-бот
- `generate.py` — логика генерации этикеток
- `requirements.txt` — зависимости
