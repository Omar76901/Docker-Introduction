# Livello 4: PostgreSQL con Volumi Persistenti

**Obiettivo**: Creare un database PostgreSQL con dati persistenti e script di inizializzazione, utilizzando Docker Compose.

## 📦 Cosa Costruiremo

Un database PostgreSQL che:
- Persiste i dati anche dopo il riavvio del container
- Si inizializza automaticamente con uno script SQL
- È accessibile dall'host sulla porta 5432
- Utilizza Docker Compose per la configurazione

## 📋 Preparazione

La struttura del progetto è già pronta:
```
04_postgres-volume/ 
├── init.sql # Script di inizializzazione 
├── postgres-volume.yml # Configurazione Docker Compose 
└── README.md # Questa guida
```

## 🚀 Lanciamo il Database
```bash
#Avviare PostgreSQL con Docker Compose
docker compose -f postgres-volume.yml up -d
``` 

### Verifica che sia attivo:
```bash
#Vedere i container in esecuzione
docker ps
#Vedere i log del database
docker logs postgres
```

## 🔍 Connettiamoci al Database

### Opzione 1: Da CLI dentro il container
```bash
#Accedere al container
docker exec -it postgres psql -U postgres -d scuola
``` 

Una volta dentro:
```sql
-- Vedere le tabelle
\dt
-- Query sui dati
SELECT * FROM studenti;
-- Uscire
\q
```

### Opzione 2: Da client esterno

Usa un client SQL (es. DBeaver, pgAdmin, TablePlus) con queste credenziali:
- **Host**: localhost
- **Port**: 5432
- **Database**: scuola (definito in `postgres-volume.yml`)
- **User**: postgres
- **Password**: postgres

### Opzione 3: Da riga di comando dell'host
```bash
# Se hai psql installato localmente
psql -h localhost -p 5432 -U postgres -d scuola
``` 

## 🧪 Esperimenti Pratici

### Esperimento 1: Verifica Persistenza
1. Inserisci nuovi dati:
   ```bash
   docker exec -it postgres psql -U postgres -d scuola -c \
     "INSERT INTO studenti (nome, cognome, classe) VALUES ('Mario', 'Rossi', '3A');"
   ```

2. Ferma e rimuovi il container:
   ```bash
   docker compose -f postgres-volume.yml down
   ```

3. Riavvia il servizio:
   ```bash
   docker compose -f postgres-volume.yml up -d
   ```

4. Verifica che i dati siano ancora presenti:
   ```bash
   docker exec -it postgres psql -U postgres -d scuola -c "SELECT * FROM studenti;"
   ```

**Risultato**: I dati sono ancora lì! 🎉

### Esperimento 2: Query Complesse
```bash
# Contare gli studenti
docker exec -it postgres psql -U postgres -d scuola -c "SELECT COUNT(*) FROM studenti;"

# Cercare per cognome
docker exec -it postgres psql -U postgres -d scuola -c "SELECT * FROM studenti WHERE cognome = 'Nespoli';"
``` 

### Esperimento 3: Backup del Database
```bash
# Creare un backup
docker exec postgres pg_dump -U postgres scuola > backup.sql

# Ripristinare il backup su un altro database (vuoto)
docker exec postgres createdb -U postgres scuola_copia
docker exec -i postgres psql -U postgres scuola_copia < backup.sql
```
> ⚠️ Su Windows usa **Git Bash** per questo esperimento: PowerShell non supporta `<`.

## 🔧 Comandi Utili
```bash
#Fermare il servizio
docker compose -f postgres-volume.yml stop
#Avviare il servizio
docker compose -f postgres-volume.yml start
#Riavviare il servizio
docker compose -f postgres-volume.yml restart
#Fermare e rimuovere tutto (ATTENZIONE: mantiene il volume)
docker compose -f postgres-volume.yml down
#Fermare e rimuovere tutto inclusi i volumi (PERDE I DATI!)
docker compose -f postgres-volume.yml down -v
#Vedere i volumi
docker volume ls
#Ispezionare il volume dei dati
docker volume inspect 04_postgres-volume_postgres-data
``` 

##  Tabella Riassuntiva Comandi

| Comando | Descrizione |
| :--- | :--- |
| `docker compose up -d` | Avvia tutti i servizi definiti nel file yaml |
| `docker compose down` | Ferma e rimuove i container della stack |
| `docker compose down -v` | Rimuove container E volumi (cancella i dati) |
| `docker exec -it <db> psql` | Entra nella riga di comando del database |
| `docker volume ls` | Elenca tutti i volumi presenti |

## 📚 Cosa Hai Imparato

✅ **Volumi persistenti** con Docker
✅ **Docker Compose** per gestire servizi
✅ **Script di inizializzazione** automatici
✅ **Variabili d'ambiente** per configurazione
✅ **Port mapping** per database
✅ **Backup e restore** di database in container

## ⚠️ Note Importanti

- **Password**: In produzione, NON usare password in chiaro nei file YAML! Usa Docker secrets o variabili d'ambiente.
- **Volumi**: Il volume `postgres-data` persiste anche dopo `docker compose down`. Usa `-v` per eliminarlo.
- **Porte**: La porta 5432 deve essere libera sul tuo sistema.
- **Init script**: Lo script `init.sql` viene eseguito SOLO alla prima inizializzazione del database.

## 🎯 Prossimi Passi

- Prova ad aggiungere più tabelle
- Crea relazioni tra tabelle (foreign keys)
- Connetti un'applicazione al database
- Esplora pgAdmin per un'interfaccia grafica

---

---

## 🏁 Missione Finale (Sblocca Badge)
I dati del tuo DB sono al sicuro? Dimostralo!
1. Esegui la query `SELECT * FROM studenti;` all'interno del container Postgres.
2. Fai uno screenshot (o copia l'output) della tabella con i dati presenti.

> **Badge Sbloccato**: [Data Keeper](https://img.shields.io/badge/Data-Keeper-blueviolet?style=for-the-badge&logo=postgresql)

---

## 🗺️ Navigazione
| [⬅️ Livello 3: Web Server](../03_web-server/README.md) | [🏠 Home](../../README.md) | [Livello 5: Networking ➔](../05_multi-container-app/README.md) |
| :--- | :---: | ---: |
