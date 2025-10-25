# Corso Docker - Introduzione Pratica

Benvenuti al corso introduttivo di Docker! Questo corso è strutturato per fornire una comprensione progressiva di Docker attraverso esempi pratici e progetti reali.

##  Obiettivi del Corso

- Comprendere cos'è Docker e perché è utile
- Imparare i concetti base attraverso esempi pratici
- Acquisire esperienza con container, volumi e networking
- Divertirsi con progetti creativi come un server Minecraft!

##  Struttura del Corso

Il corso è organizzato in livelli progressivi di complessità:

### [Livello 0: Introduzione Teorica](introduction/README.md)
- Cos'è Docker?
- Vantaggi e casi d'uso
- Architettura base
- Installazione e primo avvio

### [Livello 1: Primo Container](examples/01_hello-docker/README.md)
- Docker Hello World
- Comandi base
- Ciclo di vita di un container
- Docker images vs containers

### [Livello 2: Ubuntu e comando Exec](examples/02_ubuntu-exec/README.md)
- Creazione di un container Ubuntu
- Comandi di base di linux
- Come "entrare" in un container
- Comandi di base di Docker

### [Livello 3: Container con File e Porte](examples/03_web-server/README.md)
- Creazione di un server Apache
- Mapping delle porte
- Condivisione di file con l'host
- Dockerfile personalizzato

### [Livello 4: Persistenza dei Dati](examples/04_postgres-volume/README.md)
- Database PostgreSQL con Docker
- Volumi Docker
- Persistenza dei dati
- Backup e restore

### [Livello extra: Progetto Divertente](bonus/01_minecraft-server/README.md)
- Server Minecraft con Docker
- Configurazioni avanzate
- Gestione della memoria
- Port forwarding per multiplayer

##  Come Iniziare

1. **Prerequisiti**: Assicurati di avere Docker installato sul tuo sistema
2. **Verifica installazione**: `docker --version`
3. **Inizia dal Livello 0**: Leggi la teoria di base
4. **Procedi gradualmente**: Completa ogni livello prima di passare al successivo
5. **Sperimenta**: Non aver paura di modificare gli esempi!

##  Struttura del Repository

```
Docker-Introduction/ 
├── slides/ # Materiale teorico 
├── examples/ # Esempi pratici per livelli 
│    ├── 01_hello-docker/ # Primo container 
│    ├── 02_web-server/ # Apache server 
│    └── 03_postgres-volume/ # PostgreSQL    
├── bonus/ # Progetti extra  
│    └── 01_minecraft-server/ 
└── README.md # Questo file
```

##  Suggerimenti per l'Apprendimento

- **Pratica sempre**: Esegui tutti gli esempi sul tuo computer
- **Sperimenta**: Modifica i parametri per vedere cosa succede
- **Documenta**: Prendi appunti sui comandi che usi più spesso
- **Chiedi aiuto**: Se qualcosa non funziona, controlla i log con `docker logs`

##  Comandi Docker Essenziali

Questi comandi ti serviranno durante tutto il corso:

```bash
# Vedere tutti i container
docker ps -a

# Vedere tutte le immagini
docker images

# Fermare un container
docker stop <container-name>

# Rimuovere un container
docker rm <container-name>

# Vedere i log di un container
docker logs <container-name>
```

## Supporto

Se hai domande o problemi:

- Controlla il README del livello specifico
- Verifica i log del container
- Consulta la documentazione ufficiale di Docker
- Chiedi aiuto al docente!

---

Buon divertimento con Docker !
