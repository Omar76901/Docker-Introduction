# Livello 8: Docker Init 🪄

**Obiettivo**: Imparare a usare la "magia" di Docker per generare automaticamente i file di configurazione necessari per il tuo progetto.

## 🤔 Cos'è Docker Init?
`docker init` è un comando introdotto recentemente nella Docker CLI che scansiona il tuo codice sorgente e crea automaticamente per te:
- `Dockerfile`
- `.dockerignore`
- `compose.yaml` (o `docker-compose.yaml`)
- `README.Docker.md`

È il modo più veloce per "dockerizzare" un progetto esistente seguendo le best practices.

> ⚠️ `docker init` è incluso in **Docker Desktop**. Se su Linux hai installato solo Docker Engine, il comando non esiste: per questo livello serve Docker Desktop.

## 🚀 Proviamolo subito!

In questa cartella abbiamo un semplicissimo progetto **Python** basato su **Flask**. 

> 💡 **Nota**: Python è perfetto per questo esercizio perché è molto lineare. Docker leggerà il file `requirements.txt` per capire di cosa ha bisogno la tua applicazione e configurerà tutto di conseguenza.

Segui questi passi:

### 1. Naviga nella cartella
```bash
cd examples/08_docker-init
```

### 2. Lancia il comando magico
```bash
docker init
```

### 3. Rispondi alle domande
Docker ti farà alcune domande basate su quello che trova nella cartella. Per questo esempio, puoi lasciare i valori predefiniti premendo **Invio**:
- **Application platform**: `Python`
- **Python version**: (lascia quella suggerita, es. `3.11.4`)
- **Port**: `5000`
- **Command to run app**: `python app.py`

### 4. Guarda cosa è successo!
Docker ha creato tutti i file necessari. Ora puoi avviare l'app con:
```bash
docker compose up -d --build
```
*(Se la porta 5000 è occupata, spegni prima la stack del Livello 5 con `docker compose down` nella sua cartella).*

## 🔍 Perché è utile?
1. **Velocità**: Non devi scrivere i file da zero.
2. **Best Practices**: Docker configura già parametri come l'utente non-root per la sicurezza e le ottimizzazioni per il linguaggio scelto (es. gestione dei permessi e della cache delle librerie).
3. **Apprendimento**: È un ottimo modo per vedere come Docker "consiglia" di strutturare un container per un determinato linguaggio.

## 🧪 Esercizio Extra
Prova a creare una cartella con un file `main.go` (Go) o un `package.json` (Node.js) in un'altra posizione sul tuo PC e lancia `docker init`. Osserva come cambiano i file generati!

---
**Congratulazioni!** Hai scoperto uno degli strumenti più moderni e potenti della Docker CLI. Ora che sai creare configurazioni velocemente, è il momento di preoccuparsi della **sicurezza**!

---

---

## 🏁 Missione Finale (Sblocca Badge)
Hai usato la magia?
1. Esegui `ls` (o `dir` su Windows) nella cartella dopo aver usato `docker init`.
2. Fai uno screenshot che mostri i file generati (`Dockerfile`, `compose.yaml`, `.dockerignore`).

> **Badge Sbloccato**: [Auto Pilot](https://img.shields.io/badge/Auto-Pilot-informational?style=for-the-badge)

---

## 🗺️ Navigazione
| [⬅️ Livello 7: Security & Env](../07_env-variables/README.md) | [🏠 Home](../../README.md) | [Livello 9: Security Scan ➔](../09_security-trivy/README.md) |
| :--- | :---: | ---: |
