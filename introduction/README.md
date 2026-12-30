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

## 📦 Non hai Docker installato? Inizia da qui

Se non hai mai sentito parlare di Docker o non lo hai mai installato, niente panico: ti basta installare **Docker Desktop**, un'applicazione gratuita che include sia il motore Docker che Docker Compose.

### Windows
1. Scarica Docker Desktop da [docker.com/products/docker-desktop](https://www.docker.com/products/docker-desktop/)
2. Durante l'installazione, lascia selezionata l'opzione **"Use WSL 2 instead of Hyper-V"** (è il backend consigliato e quello su cui è testato questo corso)
3. Se è la prima volta che usi WSL2, Windows potrebbe chiederti di riavviare il PC e/o di installare l'aggiornamento del kernel Linux: segui le istruzioni a schermo
4. Avvia Docker Desktop e aspetta che l'icona della balena nella system tray diventi stabile (non più "in avvio")
5. Apri un terminale (PowerShell o Git Bash) e verifica che funzioni:
```bash
docker --version
docker compose version
```
Se vedi un numero di versione per entrambi, sei pronto.

> ⚠️ **Bash vs PowerShell**: in questo corso troverai a volte due varianti dello stesso comando, una per Bash/Git Bash (con `\` per andare a riga nuova e `$(pwd)`) e una per PowerShell (con il backtick `` ` `` e `${PWD}`). Usa **sempre** la variante corrispondente al terminale che hai aperto: se incolli un comando Bash in PowerShell (o viceversa) otterrai errori di sintassi o di path. Se non sei sicuro, **Git Bash** (incluso in [Git for Windows](https://git-scm.com/download/win)) è l'opzione più semplice perché i comandi Bash del corso funzionano senza modifiche.

### macOS
1. Scarica Docker Desktop da [docker.com/products/docker-desktop](https://www.docker.com/products/docker-desktop/) (scegli la versione Intel o Apple Silicon in base al tuo Mac)
2. Installa come una normale app, poi avviala dal launchpad
3. Verifica con `docker --version` e `docker compose version` nel Terminale

### Linux
1. Segui la guida ufficiale per la tua distribuzione: [docs.docker.com/engine/install](https://docs.docker.com/engine/install/)
2. Installa anche il plugin Compose (spesso incluso, altrimenti `sudo apt install docker-compose-plugin` o equivalente)
3. Aggiungi il tuo utente al gruppo `docker` per evitare di dover usare `sudo` ad ogni comando: `sudo usermod -aG docker $USER` (poi fai logout/login)

### Problemi comuni all'installazione
- **"Docker Desktop non si avvia" / errore WSL2 (Windows)**: apri PowerShell come amministratore ed esegui `wsl --update`, poi riavvia Docker Desktop
- **"Cannot connect to the Docker daemon"**: Docker Desktop non è ancora partito del tutto, aspetta qualche secondo e riprova, oppure verifica che l'app sia effettivamente avviata
- **Serve riavviare il PC dopo l'installazione**: è normale su Windows la prima volta, soprattutto se WSL2 non era già attivo

---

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

> ⚠️ Se hai già avviato il sito con il Metodo 1, prima fermalo con `docker compose -f docker_compose_intro.yml down`: i due metodi usano lo stesso nome (`intro-docker-site`) e la stessa porta (8080).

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

Per vedere le modifiche senza rebuild (prima libera la porta 8080 rimuovendo il sito già avviato):
```bash
docker rm -f intro-docker-site
docker run -d \
  --name intro-docker-dev \
  -p 8080:80 \
  -v "$(pwd)/site:/usr/share/nginx/html" \
  nginx:alpine
```

Ora puoi modificare `site/index.html` e ricaricare il browser!

### 2. Multi-Container Setup

Aggiungi un database o API al `docker_compose_intro.yml`. Attento ai rientri: `api` va **dentro** `services`, allineato a `intro-docker-site`:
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

Accedi su: http://localhost:9000

## 📊 Cosa Hai Imparato

- ✅ Dockerfile: Come creare immagini Docker personalizzate
- ✅ Docker Compose: Orchestrare container con facilità
- ✅ Port Mapping: Esporre servizi al mondo esterno
- ✅ Build & Deploy: Processo completo di rilascio
- ✅ Best Practices: Utilizzo di immagini Alpine, restart policies

## 🎓 Prossimi Passi

- Esplora il sito su http://localhost:8080
- Leggi i contenuti interattivi
- Completa il quiz
- Prova gli altri esempi nella cartella `examples/`
- Sperimenta con il tuo progetto!

## 🆘 Troubleshooting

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
