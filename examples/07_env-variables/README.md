# Livello 7: Gestione Variabili d'Ambiente (.env)

**Obiettivo**: Imparare a gestire le configurazioni e i dati sensibili in modo sicuro e flessibile utilizzando i file `.env`.

## 🛡️ Perché usare i file .env?
Fino ad ora, abbiamo scritto password e nomi utente direttamente nei file `docker-compose.yml`. Questo è pericoloso perché:
1.  **Sicurezza**: Se carichi il file su GitHub, chiunque vedrà le tue password.
2.  **Flessibilità**: Se vuoi cambiare porta o database, devi modificare il codice del progetto.

Con i file `.env`, separiamo la **configurazione** dal **codice**.

## 📁 Struttura del Progetto
```
07_env-variables/ 
├── .env-example       # Esempio di configurazione (da copiare)
├── docker-compose.yml # Configurazione che usa le variabili
└── README.md          # Questa guida
```

## 🚀 Guida Pratica

### 1. Preparazione
I file `.env` reali non dovrebbero mai essere caricati su Git. Per questo motivo, di solito si fornisce un file `.env-example`.

Crea il tuo file `.env` partendo dall'esempio:
```bash
cp .env-example .env
```
*(Su Windows PowerShell: `cp .env-example .env`)*

### 2. Personalizza
Apri il file `.env` con un editor di testo e cambia la password o la porta:
```env
DB_PASS=LaMiaPasswordSegreta123!
DB_PORT=5433
```

### 3. Avvia la Stack
Docker Compose leggerà automaticamente il file `.env` nella stessa cartella.
```bash
docker compose up -d
```

## 🔍 Come funziona?

Nel file `docker-compose.yml`, usiamo la sintassi `${NOME_VAR}`:

```yaml
environment:
  POSTGRES_PASSWORD: ${DB_PASS}
ports:
  - "${DB_PORT}:5432"
```

Docker sostituirà `${DB_PASS}` con il valore trovato nel file `.env`.

> ⚠️ **Cosa succede se NON crei il file `.env`?** In questo esempio Compose si ferma con l'errore `env file .../.env not found`, perché il file è richiesto da `env_file`. Attento però: se il `.env` esiste ma **manca una variabile**, Compose mostra solo un avviso (`variable is not set. Defaulting to a blank string`) e usa un valore vuoto. Prima di avviare la stack controlla i valori effettivi con `docker compose config`.

## ✅ Best Practices
1.  **Mai caricare `.env` su Git**: Aggiungilo sempre al tuo file `.gitignore`.
2.  **Usa `.env-example`**: Serve per far capire agli altri collaboratori quali variabili devono impostare per far funzionare il progetto.
3.  **Default**: Puoi impostare valori di default nel file yaml: `${DB_PORT:-5432}` (usa 5432 se la variabile non è definita).

## 🧪 Esperimenti Pratici

### Esperimento 1: Verifica il mapping
Controlla su quale porta sta girando il database:
```bash
docker ps
```
Dovresti vedere la porta che hai definito nel file `.env`.

### Esperimento 2: Cambia al volo
1.  Modifica la porta `DB_PORT` nel file `.env`.
2.  Riesegui `docker compose up -d`.
3.  Docker ricreerà il container con la nuova configurazione!

> ⚠️ **Con la password non basta**: Postgres legge `POSTGRES_PASSWORD` solo la prima volta, quando crea il database. Per ripartire con una password nuova devi cancellare anche i dati: `docker compose down -v` e poi `docker compose up -d`.

##  Tabella Riassuntiva Comandi

| Comando | Descrizione |
| :--- | :--- |
| `env_file:` | Indica a Compose di caricare variabili da un file |
| `${VAR}` | Sintassi per usare una variabile nel file YAML |
| `docker compose config` | Mostra il file YAML finale con le variabili sostituite (molto utile per debug!) |

---
**Congratulazioni!** Hai completato i livelli fondamentali di Docker. Ora sei pronto per affrontare progetti complessi del mondo reale! 🐳

---

---

## 🏁 Missione Finale (Sblocca Badge)
Configurazione sicura? Dimostralo!
1. Cambia la porta `DB_PORT` nel file `.env` a `5434`.
2. Esegui `docker compose up -d`.
3. Fai uno screenshot dell'output di `docker ps` che mostra il DB in ascolto sulla nuova porta.

> **Badge Sbloccato**: [Security Guard](https://img.shields.io/badge/Security-Guard-critical?style=for-the-badge)

---

## 🗺️ Navigazione
| [⬅️ Livello 6: Multi-stage](../06_multi-stage-build/README.md) | [🏠 Home](../../README.md) | [Livello 8: Docker Init ➔](../08_docker-init/README.md) |
| :--- | :---: | ---: |
