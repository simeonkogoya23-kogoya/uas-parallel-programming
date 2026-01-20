FROM python:3.10-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY app/ .

RUN python init_db.py

EXPOSE 8123

CMD ["python", "main.py"]
