FROM nginx:alpine

# Installa le patch di sicurezza uscite dopo la pubblicazione dell'immagine base
RUN apk upgrade --no-cache

# Copia i file del sito nella directory servita da Nginx
COPY ./site /usr/share/nginx/html

# Espone la porta 80 per il web server
EXPOSE 80

# Avvia Nginx in modalità foreground
CMD ["nginx", "-g", "daemon off;"]