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
Avviare PostgreSQL con Docker Compose
docker-compose -f postgres-volume.yml up -d
``` 

### Verifica che sia attivo:
```bash
Vedere i container in esecuzione
docker ps
Vedere i log del database
docker logs postgres-db
```

## 🔍 Connettiamoci al Database

### Opzione 1: Da CLI dentro il container
```bash
Accedere al container
docker exec -it postgres-db psql -U admin -d myapp_db
``` 

Una volta dentro:
```sql 
-- Vedere le tabelle \dt
-- Query sui dati SELECT * FROM users;
-- Uscire \q
```

### Opzione 2: Da client esterno

Usa un client SQL (es. DBeaver, pgAdmin, TablePlus) con queste credenziali:
- **Host**: localhost
- **Port**: 5432
- **Database**: myapp_db
- **User**: admin
- **Password**: password123

### Opzione 3: Da riga di comando dell'host
```bash
Se hai psql installato localmente
psql -h localhost -p 5432 -U admin -d myapp_db
``` 

## 🧪 Esperimenti Pratici

### Esperimento 1: Verifica Persistenza
1. Inserisci nuovi dati:
   ```bash
   docker exec -it postgres-db psql -U admin -d myapp_db -c \
     "INSERT INTO users (username, email) VALUES ('test_user', 'test@example.com');"
   ```

2. Ferma e rimuovi il container:
   ```bash
   docker-compose -f postgres-volume.yml down
   ```

3. Riavvia il servizio:
   ```bash
   docker-compose -f postgres-volume.yml up -d
   ```

4. Verifica che i dati siano ancora presenti:
   ```bash
   docker exec -it postgres-db psql -U admin -d myapp_db -c "SELECT * FROM users;"
   ```

**Risultato**: I dati sono ancora lì! 🎉

### Esperimento 2: Query Complesse
```bash
Contare gli utenti
docker exec -it postgres-db psql -U admin -d myapp_db -c
"SELECT COUNT(*) FROM users;"
Filtrare per email
docker exec -it postgres-db psql -U admin -d myapp_db -c
"SELECT * FROM users WHERE email LIKE '%example.com';"``` 

### Esperimento 3: Backup del Database
```bash
Creare un backup
docker exec postgres-db pg_dump -U admin myapp_db > backup.sql
Ripristinare il backup (su un altro database)
docker exec -i postgres-db psql -U admin myapp_db < backup.sql
```

## 🔧 Comandi Utili
```bash
Fermare il servizio
docker-compose -f postgres-volume.yml stop
Avviare il servizio
docker-compose -f postgres-volume.yml start
Riavviare il servizio
docker-compose -f postgres-volume.yml restart
Fermare e rimuovere tutto (ATTENZIONE: mantiene il volume)
docker-compose -f postgres-volume.yml down
Fermare e rimuovere tutto inclusi i volumi (PERDE I DATI!)
docker-compose -f postgres-volume.yml down -v
Vedere i volumi
docker volume ls
Ispezionare il volume dei dati
docker volume inspect 04_postgres-volume_postgres_data
``` 

## 📚 Cosa Hai Imparato

✅ **Volumi persistenti** con Docker
✅ **Docker Compose** per gestire servizi
✅ **Script di inizializzazione** automatici
✅ **Variabili d'ambiente** per configurazione
✅ **Port mapping** per database
✅ **Backup e restore** di database in container

## ⚠️ Note Importanti

- **Password**: In produzione, NON usare password in chiaro nei file YAML! Usa Docker secrets o variabili d'ambiente.
- **Volumi**: Il volume `postgres_data` persiste anche dopo `docker-compose down`. Usa `-v` per eliminarlo.
- **Porte**: La porta 5432 deve essere libera sul tuo sistema.
- **Init script**: Lo script `init.sql` viene eseguito SOLO alla prima inizializzazione del database.

## 🎯 Prossimi Passi

- Prova ad aggiungere più tabelle
- Crea relazioni tra tabelle (foreign keys)
- Connetti un'applicazione al database
- Esplora pgAdmin per un'interfaccia grafica
