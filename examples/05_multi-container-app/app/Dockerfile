FROM python:3.11-slim

WORKDIR /app

# Installa le dipendenze
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copia il codice
COPY . .

# Espone la porta di Flask
EXPOSE 5000

CMD ["python", "main.py"]
