# Base Image
FROM python:3.12-slim

# Variáveis de Ambiente
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

WORKDIR /app

# Cache de dependências
COPY requirements.txt .
RUN pip install --no-cache-dir --upgrade -r requirements.txt

# Copia do código
COPY . .

# Segurança: Usuário não-root
RUN useradd -m appuser
USER appuser

# Start
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]