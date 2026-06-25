# 📨 Telegram Feedback Bot (Бот-Предложка)

![Python](https://shields.io)
![Telegram](https://shields.io)
![License](https://shields.io)

[Русский](#русский) | [English](#english)

---

## Русский

Простой и надежный Telegram-бот для приема обратной связи, вопросов и предложений (предложка). Бот выступает мостом между вашими подписчиками и администратором.

### ✨ Особенности

- 📩 **Прием любых сообщений:** пересылает текст, фотографии, видео, документы и голосовые сообщения.
- 👤 **Информация об авторе:** администратор сразу видит имя (`First Name`), юзернейм (`@username`) и кликабельную ссылку на профиль отправителя.
- ⚡ **Моментальная пересылка:** сообщения доставляются администратору без задержек в режиме реального времени.
- 🛠 **Простая настройка:** запуск за пару минут через переменные окружения (.env) или конфигурационный файл.

### 🚀 Быстрый старт

#### Требования
- Python 3.9 или выше (для запуска из исходного кода)
- Токен бота от [@BotFather](https://t.me)
- Ваш ID аккаунта Telegram от [@userinfobot](https://t.me)

#### Вариант 1: Запуск из исходного кода (Скрипт)

1. **Клонируйте репозиторий:**
   ```bash
   git clone https://github.com
   cd название_репозитория
   ```

2. **Создайте и активируйте виртуальное окружение:**
   ```bash
   python -m venv venv
   # Для Windows:
   venv\Scripts\activate
   # Для Linux/macOS:
   source venv/bin/activate
   ```

3. **Установите зависимости:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Настройте переменные окружения:**
   Создайте файл `.env` в корневой папке и заполните его:
   ```env
   BOT_TOKEN=123456789:ABCdefGhIJKlmNoPQRsTUVwxyZ
   ADMIN_ID=987654321
   ```

5. **Запустите бота:**
   ```bash
   python bot.py
   ```

#### Вариант 2: Более простой вариант (Готовый .EXE файл)

1. **Скачайте релиз:**
   Скачайте архив с версией программы из раздела Releases и распакуйте его. Положите файл конфигурации и `.exe` файл в одну папку.
2. **Настройте конфиг:**
   Откройте файл настроек (например, `.env` или `config.ini`) и укажите ваш `BOT_TOKEN` и `ADMIN_ID`.
3. **Запустите файл:**
   Дважды кликните по `bot.exe` для старта бота.

---

## English

A simple and reliable Telegram bot for receiving feedback, questions, and suggestions. The bot acts as a bridge between your subscribers and the administrator.

### ✨ Features

- 📩 **Accepts any message format:** forwards text, photos, videos, documents, and voice messages.
- 👤 **Sender information:** the admin instantly sees the sender's First Name, `@username`, and a clickable link to their profile.
- ⚡ **Instant forwarding:** messages are delivered to the administrator in real-time without delays.
- 🛠 **Easy configuration:** setup in just a few minutes via environment variables (.env) or a config file.

### 🚀 Quick Start

#### Requirements
- Python 3.9 or higher (to run from source)
- Bot token from [@BotFather](https://t.me)
- Your Telegram account ID from [@userinfobot](https://t.me)

#### Method 1: Running from Source Code (Script)

1. **Clone the repository:**
   ```bash
   git clone https://github.com
   cd your_repository
   ```

2. **Create and activate a virtual environment:**
   ```bash
   python -m venv venv
   # For Windows:
   venv\Scripts\activate
   # For Linux/macOS:
   source venv/bin/activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment variables:**
   Create a `.env` file in the root directory and fill it out:
   ```env
   BOT_TOKEN=123456789:ABCdefGhIJKlmNoPQRsTUVwxyZ
   ADMIN_ID=987654321
   ```

5. **Run the bot:**
   ```bash
   python bot.py
   ```

#### Method 2: Easier Method (Pre-built .EXE file)

1. **Download the release:**
   Download the latest version from the Releases section and extract it. Keep the config file and the `.exe` file in the same folder.
2. **Configure settings:**
   Open the configuration file (e.g., `.env` or `config.ini`) and fill in your `BOT_TOKEN` and `ADMIN_ID`.
3. **Run the executable:**
   Double-click `bot.exe` to launch the bot.

---

## 🛠 Tech Stack / Стек технологий

- **Language:** Python 3.9+
- **Library:** `aiogram` (or `pyTelegramBotAPI` / `telebot`)
- **Configuration:** `python-dotenv`

---

## 📝 License / Лицензия

This project is licensed under the **MIT License**. See the [LICENSE](LICENSE) file for details. / Этот проект распространяется под лицензией **MIT**. Подробнее см. в файле [LICENSE](LICENSE).
