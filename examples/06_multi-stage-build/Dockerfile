# FASE 1: Build (Costruzione)
# Usiamo un'immagine con tutti i tool di compilazione necessari
FROM golang:1.21-alpine AS builder

WORKDIR /app

# Copia il codice sorgente
COPY app/main.go .

# Compila l'applicazione in un file binario statico
RUN go build -o myapp main.go


# FASE 2: Run (Esecuzione)
# Usiamo un'immagine minima per far girare il binario
FROM alpine:latest

WORKDIR /root/

# Copia solo il binario compilato dalla fase 'builder'
COPY --from=builder /app/myapp .

# Espone la porta
EXPOSE 8080

# Avvia l'app
CMD ["./myapp"]
