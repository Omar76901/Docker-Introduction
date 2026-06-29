# Bonus: Server Minecraft con Docker 🎮

**Obiettivo**: Mettere in pratica tutto quello che hai imparato nel corso (volumi, porte, variabili d'ambiente) per costruire qualcosa di concreto e divertente: un server Minecraft tutto tuo, persistente e configurabile.

## 🎯 Cosa Costruiremo

Un server Minecraft (basato sull'immagine [itzg/minecraft-server](https://hub.docker.com/r/itzg/minecraft-server), uno standard de-facto per Minecraft su Docker) che:
- Gira come container Docker, niente installazione Java sul tuo PC
- Salva il mondo in un **volume persistente** (Livello 4)
- È configurabile tramite **file `.env`** senza toccare il `docker-compose.yml` (Livello 7)
- È raggiungibile dal client Minecraft tramite **port mapping** (Livello 3)

## 📁 Struttura del Progetto

```
bonus/01_minecraft-server/
├── .env-example        # Template di configurazione (da copiare in .env)
├── docker-compose.yml  # Orchestrazione del server
└── README.md           # Questa guida
```

## 🚀 Guida Pratica

### Passo 1: Prepara la configurazione

Come visto nel Livello 7, copia il file di esempio:
```bash
cd bonus/01_minecraft-server
cp .env-example .env
```

Apri `.env` e personalizza a piacere (porta, versione, memoria, difficoltà). Se non lo crei, Compose userà i valori di default già previsti nel `docker-compose.yml` (es. porta `25565`).

### Passo 2: Accetta l'EULA

Minecraft richiede di accettare l'EULA di Mojang per poter avviare il server. Questo è già impostato su `"TRUE"` nel `docker-compose.yml` (variabile `EULA`) — è una condizione necessaria perché il server si avvii, **non rimuoverla**.

### Passo 3: Avvia il server

```bash
docker compose up -d
```

La prima volta il container scarica l'immagine e genera il mondo: può richiedere qualche minuto. Segui i log per capire a che punto è:

```bash
docker logs -f minecraft-server
```

Quando nei log vedi una riga simile a `Done (XX.XXXs)! For help, type "help"`, il server è pronto.

### Passo 4: Connettiti dal client Minecraft

1. Apri Minecraft (edizione Java)
2. Vai su **Multiplayer → Add Server**
3. Come indirizzo metti `localhost:25565` (o la porta che hai scelto nel `.env`) se giochi dallo stesso PC, oppure l'IP locale del PC che fa da host se giochi da un altro dispositivo nella stessa rete

## 🔍 Come Funziona?

- **`EULA: "TRUE"`**: condizione obbligatoria richiesta dall'immagine per avviare il server
- **`volumes: minecraft-data:/data`**: tutto il mondo, le configurazioni e i log vivono nel volume `minecraft-data`. Se rimuovi il container con `docker compose down` (senza `-v`), il mondo resta intatto
- **`${MC_PORT:-25565}`**: sintassi vista nel Livello 7 — usa il valore di `MC_PORT` dal `.env`, oppure `25565` come default se la variabile non è definita
- **`stdin_open` e `tty`**: mantengono aperta una console interattiva nel container, utile per inviare comandi al server (es. `docker attach minecraft-server` per scrivere comandi come `/say` o `/op`)

## 🧪 Esperimenti Pratici

### Esperimento 1: Verifica la persistenza
1. Connettiti al server e modifica qualcosa nel mondo (es. costruisci un blocco)
2. Ferma e ricrea il container: `docker compose down` poi `docker compose up -d`
3. Riconnettiti: la modifica è ancora lì, perché il volume non è stato toccato

### Esperimento 2: Cambia configurazione al volo
1. Modifica `MC_DIFFICULTY` nel `.env` (es. da `normal` a `hard`)
2. Rilancia: `docker compose up -d`
3. Verifica in gioco che la difficoltà sia cambiata

### Esperimento 3: Invia comandi al server
```bash
docker attach minecraft-server
# Scrivi un comando, es:
say Ciao a tutti dal server Docker!
# Per uscire dalla console SENZA fermare il server: Ctrl+P poi Ctrl+Q
```

## 🆘 Troubleshooting

**Il server non parte / si ferma subito?**
```bash
docker logs minecraft-server
```
Controlla che non manchi `EULA: "TRUE"` e che la `MEMORY` impostata non superi la RAM disponibile sulla tua macchina.

**Non riesci a connetterti da un altro dispositivo?**
Verifica che la porta `25565` (o quella che hai scelto) non sia bloccata dal firewall di Windows/del router.

## 🧹 Pulizia

```bash
docker compose stop              # Ferma il server (il mondo resta)
docker compose down              # Rimuove il container (il volume/mondo resta)
docker compose down -v           # Rimuove ANCHE il volume: il mondo viene perso definitivamente!
```

---

## 🏁 Missione Finale (Sblocca Badge)
Dimostra di aver costruito il tuo server Minecraft containerizzato!
1. Avvia il server con `docker compose up -d` e attendi che sia pronto.
2. Connettiti con il client Minecraft su `localhost:25565`.
3. Fai uno screenshot della schermata "Multiplayer" di Minecraft con il server online, oppure dell'output di `docker logs minecraft-server` che mostra `Done!`.

> **Badge Sbloccato**: [Docker Gamer](https://img.shields.io/badge/Docker-Gamer-green?style=for-the-badge&logo=minecraft)

---

## 🗺️ Navigazione
| [⬅️ Livello 10: GitHub Actions](../../examples/10_github-actions/README.md) | [🏠 Home](../../README.md) |
| :--- | :---: |
