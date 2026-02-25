# 🐳 Introduzione a Docker - Sito Interattivo

**Obiettivo**: Imparare Docker creando e deployando un sito web interattivo che ti insegna Docker stesso!

## 🎯 Cosa Costruiremo

Un sito web completo che spiega Docker con:
- 🎨 Design moderno e animazioni
- 📚 Contenuti educativi interattivi
- 🎮 Quiz per testare le tue conoscenze
- 💡 Esempi pratici di utilizzo
- 🌍 Casi d'uso reali di Docker

## 📁 Struttura del Progetto

```
introduction/ 
├── site/ # Cartella con il sito HTML 
│   └── index.html # Sito interattivo Docker 
├── Dockerfile # Ricetta per costruire il container 
├── docker_compose_intro.yml # Configurazione Docker Compose 
└── README.md # Questa guida
```

## 🚀 Metodo 1: Deploy con Docker Compose (CONSIGLIATO)

Il modo più semplice e veloce per deployare il sito!

### Passo 1: Verifica i Prerequisiti
```bash
# Controlla che Docker sia installato
docker --version

# Controlla Docker Compose (Compose v2)
docker compose version
``` 

### Passo 2: Avvia il Sito
```bash
# Naviga nella cartella introduction
cd introduction

# Avvia il sito con Docker Compose
docker compose -f docker_compose_intro.yml up -d
```

### Passo 3: Accedi al Sito

Apri il browser e vai su: **http://localhost:8080**

### Comandi Utili
```bash
# Vedere lo stato del container
docker compose -f docker_compose_intro.yml ps

# Vedere i log in tempo reale
docker compose -f docker_compose_intro.yml logs -f

# Fermare il sito
docker compose -f docker_compose_intro.yml down

# Riavviare dopo modifiche
docker compose -f docker_compose_intro.yml up -d --build
``` 

## 🛠️ Metodo 2: Deploy con Docker CLI

Per chi vuole capire i comandi Docker sottostanti!

### Passo 1: Costruisci l'Immagine
```bash
# Naviga nella cartella introduction
cd introduction

# Costruisci l'immagine Docker
docker build -t intro-docker-site .
```

### Passo 2: Esegui il Container
```bash
# Avvia il container
docker run -d --name intro-docker-site -p 8080:80 --restart unless-stopped intro-docker-site
``` 

### Parametri Spiegati:

- `-d`: Esecuzione in background (detached)
- `--name intro-docker-site`: Nome del container
- `-p 8080:80`: Mappa la porta 8080 del host alla porta 80 del container
- `--restart unless-stopped`: Riavvia automaticamente il container
- `intro-docker-site`: Nome dell'immagine da utilizzare

### Comandi di Gestione
```bash
# Vedere i container in esecuzione
docker ps

# Vedere i log
docker logs -f intro-docker-site

# Fermare il container
docker stop intro-docker-site

# Riavviare il container
docker start intro-docker-site

# Rimuovere il container
docker rm -f intro-docker-site
```

## 🔧 Come Funziona?

### Il Dockerfile

**Cosa fa:**
1. Usa **Nginx Alpine** come base (leggero e veloce)
2. Copia il sito dalla cartella `site/` nel container
3. Espone la porta 80
4. Avvia il server web Nginx

### Il Docker Compose

**Vantaggi:**
- ✅ Configurazione semplice e leggibile
- ✅ Riproducibile su qualsiasi macchina
- ✅ Facile da condividere con il team
- ✅ Gestione automatica del networking

## 🎨 Personalizzare il Sito

### Modifica i Contenuti

1. Modifica il file `site/index.html`
2. Ricostruisci e riavvia:
```bash
# Con Docker Compose
docker compose -f docker_compose_intro.yml up -d --build

# Con Docker CLI
docker build -t intro-docker-site .
docker rm -f intro-docker-site
docker run -d --name intro-docker-site -p 8080:80 --restart unless-stopped intro-docker-site
``` 

### Cambia la Porta

Modifica `docker_compose_intro.yml`:
```yaml 
ports:
  - "3000:80" # Usa la porta 3000 invece di 8080
```

## 🧪 Esperimenti da Provare

### 1. Modifica in Tempo Reale (Development)

Per vedere le modifiche senza rebuild:
```bash
docker run -d \
  --name intro-docker-dev \
  -p 8080:80 \
  -v "$(pwd)/site:/usr/share/nginx/html" \
  nginx:alpine
```

Ora puoi modificare `site/index.html` e ricaricare il browser!

### 2. Multi-Container Setup

Aggiungi un database o API al `docker-compose.yml`:
```yaml 
services: 
  intro-docker-site: # ... configurazione esistente ...
api: 
  image: node:alpine # ... altra configurazione ...
```

### 3. Monitoraggio

Aggiungi Portainer per gestire i container con GUI:

```bash
docker run -d \
  -p 9000:9000 \
  --name portainer \
  -v /var/run/docker.sock:/var/run/docker.sock \
  portainer/portainer-ce
```

```
Accedi su: http://localhost:9000

📊 Cosa Hai Imparato
✅ Dockerfile: Come creare immagini Docker personalizzate
✅ Docker Compose: Orchestrare container con facilità
✅ Port Mapping: Esporre servizi al mondo esterno
✅ Build & Deploy: Processo completo di rilascio
✅ Best Practices: Utilizzo di immagini Alpine, restart policies

🎓 Prossimi Passi
Esplora il sito su http://localhost:8080
Leggi i contenuti interattivi
Completa il quiz
Prova gli altri esempi nella cartella examples/
Sperimenta con il tuo progetto!

🆘 Troubleshooting

Porta già in uso?
```bash
# Cambia porta nel comando o nel file Compose
# Esempio: usa la porta 3000 invece di 8080
-p 3000:80
```

Container non si avvia?
```bash
# Controlla i log
docker logs intro-docker-site

# Verifica lo stato
docker ps -a
```

Modifiche non visibili?
```bash
# Ricostruisci forzando
docker compose -f docker_compose_intro.yml build --no-cache
docker compose -f docker_compose_intro.yml up -d
```

## 📚 Risorse Utili
- 📖 [Documentazione Docker](https://docs.docker.com/)
- 🐋 [Docker Hub](https://hub.docker.com/)
- 💬 [Docker Community](https://www.docker.com/community/)
- 🎥 [Docker YouTube Channel](https://www.youtube.com/user/dockerrun)

---

---

## 🏁 Missione Finale (Sblocca Badge)
Per ottenere il badge **Docker Explorer**, devi dimostrare che Docker è installato correttamente.
1. Esegui `docker version` nel tuo terminale.
2. Salva lo screenshot dell'output (deve mostrare sia il Client che il Server attivo).

> **Badge Sbloccato**: [Docker Explorer](https://img.shields.io/badge/Docker-Explorer-blue?style=for-the-badge&logo=docker)

---

## 🗺️ Navigazione
| [🏠 Home](../README.md) | [Livello 1: Hello World ➔](../examples/01_hello-docker/README.md) |
| :--- | :--- |

**Creato con ❤️ per imparare Docker divertendosi!** 🐳
Hai domande? Apri una issue o contribuisci al progetto!
