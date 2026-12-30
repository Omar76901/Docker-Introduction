# Livello 5: Docker Networking & Multi-container

**Obiettivo**: Imparare come far comunicare due o più container tra loro utilizzando una rete Docker dedicata e Docker Compose.

## 📦 Cosa Costruiremo

Un'architettura completa composta da:
1.  **Un Database (PostgreSQL)**: Per memorizzare i dati.
2.  **Un'Applicazione API (Python Flask)**: Che si connette al database per leggere i dati.
3.  **Una Rete Docker (Bridge)**: Che permette ai due container di "parlarsi" usando i nomi dei servizi come indirizzi.

## 📁 Struttura del Progetto

```
05_multi-container-app/ 
├── app/                  # Codice dell'applicazione Python
│   ├── Dockerfile        # Ricetta per buildare l'app
│   ├── main.py           # Codice Flask
│   └── requirements.txt  # Dipendenze Python
├── database/             # Script SQL
│   └── init.sql          # Inizializzazione DB
├── docker-compose.yml    # Orchestrazione della stack
└── README.md             # Questa guida
```

## 🚀 Lanciamo la Stack

Assicurati di essere nella cartella corretta:
```bash
cd examples/05_multi-container-app
```

Avvia tutto con un solo comando:
```bash
docker compose up -d
```

### Cosa succede durante l'avvio?
1.  Docker crea la rete `app-network`.
2.  Scarica l'immagine di Postgres e avvia il container `db`.
3.  **Costruisce (build)** l'immagine dell'app Python partendo dal `Dockerfile`.
4.  Avvia il container `app`.

## 🔍 Verifica il funzionamento

### 1. Controlla i log
L'app si collega al database solo quando apri `/studenti` (punto 2): lascia aperti i log e guarda comparire la riga `Connessione al database ... riuscita!`. Per uscire dai log premi `Ctrl+C`.
```bash
docker logs -f flask-app
```

### 2. Accedi all'API
Apri il browser o usa `curl` per testare l'applicazione:

- **Home**: [http://localhost:5000/](http://localhost:5000/)
- **Lista Studenti**: [http://localhost:5000/studenti](http://localhost:5000/studenti) (Dati presi dal DB!)

## 🔧 Concetti Chiave Imparati

### 1. DNS Interno di Docker
Nel file `docker-compose.yml`, abbiamo impostato l'host del database come `db`. 
Docker associa automaticamente il nome del servizio all'indirizzo IP del container all'interno della rete. L'app non ha bisogno di conoscere l'IP reale, le basta il nome!

### 2. Isolamento
Nota che nel servizio `db` **non** abbiamo esposto la porta `5432`. 
- Il database è raggiungibile dall'app (perché sono sulla stessa rete).
- Il database **NON** è raggiungibile dal tuo computer host. 
Questa è una best practice di sicurezza!

### 3. Healthchecks (Auto-guarigione)
Abbiamo aggiunto un `healthcheck` al database. Questo comando (`pg_isready`) controlla se il database è effettivamente pronto a ricevere connessioni. 
L'app Flask usa `condition: service_healthy` nel `depends_on`, il che significa che Docker aspetterà che il DB sia "sano" prima di avviare l'applicazione. Niente più errori di connessione all'avvio!

### 4. Build Automatizzata
Invece di usare un'immagine già pronta, abbiamo usato `build: ./app`. Docker crea l'immagine personalizzata per noi ogni volta che la stack viene avviata (se non esiste già).

## 🧪 Esperimenti Pratici

### Esperimento 1: Scalabilità (Teorico)
Immagina di voler aggiungere un secondo container per l'app. Docker gestirebbe il traffico verso lo stesso DB senza conflitti.

### Esperimento 2: Modifica il Codice
1.  Modifica il messaggio in `app/main.py`.
2.  Riavvia con `docker compose up -d --build`.
3.  Nota come Docker ricostruisce solo l'immagine dell'app e non tocca il DB.

##  Tabella Riassuntiva Comandi

| Comando | Descrizione |
| :--- | :--- |
| `docker compose up -d --build` | Avvia e forza la ricostruzione delle immagini |
| `docker network ls` | Elenca le reti Docker create |
| `docker network inspect <nome>` | Mostra i container collegati a una rete |
| `docker compose logs -f` | Segue i log di tutti i servizi della stack |

## 🎯 Prossimo Passo
Ora che sai come far comunicare i container, nel prossimo livello vedremo come ottimizzare le immagini per renderle minuscole e veloci!

---

---

## 🏁 Missione Finale (Sblocca Badge)
I container si parlano?
1. Apri [http://localhost:5000/studenti](http://localhost:5000/studenti), poi controlla i log con `docker logs flask-app`.
2. Trova la riga che conferma la connessione al database Postgres.
3. Fai uno screenshot del terminale.
4. Quando hai finito, spegni tutto con `docker compose down`: il Livello 8 usa la stessa porta 5000.

> **Badge Sbloccato**: [Net Architect](https://img.shields.io/badge/Net-Architect-red?style=for-the-badge&logo=flask)

---

## 🗺️ Navigazione
| [⬅️ Livello 4: Database](../04_postgres-volume/README.md) | [🏠 Home](../../README.md) | [Livello 6: Multi-stage ➔](../06_multi-stage-build/README.md) |
| :--- | :---: | ---: |
