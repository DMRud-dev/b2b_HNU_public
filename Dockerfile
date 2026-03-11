# ==============================
# 1️⃣ BUILDER STAGE
# ==============================
FROM python:3.11-slim AS builder

# Вимикаємо .pyc
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

WORKDIR /app

# Системні залежності для збірки psycopg2
RUN apt-get update && \
    apt-get install -y --no-install-recommends \
        gcc \
        libpq-dev \
    && rm -rf /var/lib/apt/lists/*

# Оновлюємо pip
RUN pip install --upgrade pip

# Копіюємо requirements
COPY requirements.txt .

# Встановлюємо залежності в user space
RUN pip install --user --no-cache-dir -r requirements.txt


# ==============================
# 2️⃣ FINAL STAGE
# ==============================
FROM python:3.11-slim

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

WORKDIR /app

# Тільки runtime-залежності
RUN apt-get update && \
    apt-get install -y --no-install-recommends \
        libpq-dev \
        postgresql-client \
    && rm -rf /var/lib/apt/lists/*

# Створюємо non-root користувача
RUN useradd -m appuser

# Копіюємо встановлені пакети з builder
COPY --from=builder /root/.local /home/appuser/.local

# Додаємо їх у PATH
ENV PATH=/home/appuser/.local/bin:$PATH

# Копіюємо проект
COPY . .

# Окремо копіюємо entrypoint
COPY entrypoint.sh /app/entrypoint.sh
RUN chmod +x /app/entrypoint.sh

RUN mkdir -p /app/static /app/media
RUN chown -R appuser:appuser /app

USER appuser

EXPOSE 8000

CMD ["/app/entrypoint.sh"]
