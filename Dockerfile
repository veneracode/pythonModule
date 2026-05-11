# Базовий образ: Python 3 на Linux (Alpine для менша розмір)
FROM python:3.11-alpine

# Налаштування робочої директорії
WORKDIR /Tyshchuk

# Встановлення системної змінної
ENV SURNAME="Tyshchuk"

# Копіювання Python програм до контейнера
COPY 1_Tyshchuk.py /Tyshchuk/
COPY 10_Tyshchuk.py /Tyshchuk/

# Дозвіл виконання файлів
RUN chmod +x /Tyshchuk/*.py

# Встановлення команди за замовчуванням
CMD ["python", "/Tyshchuk/10_Tyshchuk.py"]
