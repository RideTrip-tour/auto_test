# Используем официальный образ Playwright для Python
FROM mcr.microsoft.com/playwright/python:v1.58.0-noble

# Устанавливаем рабочую директорию
WORKDIR /app

# Копируем зависимости
COPY requirements.txt .

# Устанавливаем зависимости Python (pytest, pytest-playwright и т.д.)
RUN pip install --no-cache-dir -r requirements.txt

# Устанавливаем браузеры Playwright (если не установлены в базовом образе)
# RUN playwright install --with-deps

# Копируем весь проект
COPY . .

# Команда по умолчанию
CMD ["pytest", "tests/", "-v", "--tb=short"]