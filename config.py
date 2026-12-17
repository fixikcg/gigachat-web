"""Настройки веб-чата GigaChat.

ВНИМАНИЕ: Это файл для РЕПОЗИТОРИЯ (публичный). Реальный ключ НЕ храним здесь.
Ключ передаётся через переменную окружения GIGA_API_KEY на сервере (Render).
Локально для проверки можно временно вписать ключ.
"""
import os

# Ключ берём из переменной окружения. На Render задай её в настройках сервиса.
API_KEY = os.environ.get("GIGA_API_KEY", "ВСТАВЬ_СВОЙ_КЛЮЧ_ЗДЕСЬ_ДЛЯ_ЛОКАЛЬНОГО_ТЕСТА")

BASE_URL = os.environ.get("GIGA_BASE_URL", "https://api.aistudio.giga.chat/v1")
MODEL = os.environ.get("GIGA_MODEL", "GigaChat-4-37B-A4B")