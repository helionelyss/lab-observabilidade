FROM python:3.11-slim

ENV PYTHONDONTWRITEBYTECODE 1
ENV PYTHONUNBUFFERED 1

WORKDIR /app

# Instala dependências
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

# Porta padrão do Streamlit
EXPOSE 8501

# Configuração para rodar o Streamlit em container
CMD ["streamlit", "run", "app.py", "--server.port=8501", "--server.address=0.0.0.0"]