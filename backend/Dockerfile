FROM python:3.13-slim

# No generar archivos .pyc y mostrar los logs al momento
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

# libpq5: librería del sistema que necesita psycopg (v3) para conectarse a PostgreSQL
RUN apt-get update \
    && apt-get install -y --no-install-recommends libpq5 \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

# Primero solo requirements.txt: si no cambia, Docker reutiliza esta capa
# y no reinstala las dependencias en cada build
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Después el código
COPY app ./app

# Ejecutar con un usuario sin privilegios (no root)
RUN useradd --create-home appuser
USER appuser

EXPOSE 8000

# --proxy-headers y --forwarded-allow-ips: leer la IP real del visitante
# que llega desde Caddy (necesario para que el rate limit cuente por persona)
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000", "--proxy-headers", "--forwarded-allow-ips", "*"]