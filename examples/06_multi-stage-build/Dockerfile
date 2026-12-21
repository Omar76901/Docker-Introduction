# FASE 1: Build (Costruzione)
# Usiamo un'immagine con tutti i tool di compilazione necessari
FROM golang:1.27-alpine AS builder

WORKDIR /app

# Copia il codice sorgente
COPY app/main.go .

# Compila l'applicazione in un file binario statico
RUN go build -o myapp main.go


# FASE 2: Run (Esecuzione)
# Usiamo un'immagine minima per far girare il binario.
# Versione fissata (non "latest") così la build è ripetibile.
FROM alpine:3.25

# Installa le patch di sicurezza uscite dopo la pubblicazione dell'immagine base
RUN apk upgrade --no-cache

WORKDIR /root/

# Copia solo il binario compilato dalla fase 'builder'
COPY --from=builder /app/myapp .

# Espone la porta
EXPOSE 8080

# Avvia l'app
CMD ["./myapp"]
