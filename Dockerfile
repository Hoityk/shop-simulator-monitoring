FROM python:3.9-slim

WORKDIR /app

RUN pip install prometheus_client

COPY main.py .

# Відкриваємо порт 9091, як у прикладі методички
EXPOSE 9091

# Прапорець -u для безбуферного виводу логів
CMD ["python", "-u", "main.py"]

