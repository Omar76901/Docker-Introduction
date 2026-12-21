FROM python:3.13-slim

WORKDIR /app

# Installa le dipendenze.
# Prima aggiorna pip: quello preinstallato nell'immagine base può essere vecchio.
COPY requirements.txt .
RUN pip install --no-cache-dir --upgrade pip \
 && pip install --no-cache-dir -r requirements.txt

# Copia il codice
COPY . .

# Espone la porta di Flask
EXPOSE 5000

CMD ["python", "main.py"]
