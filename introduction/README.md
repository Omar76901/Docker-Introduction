# Livello 0: Introduzione a Docker

##  Cos'è Docker?

Docker è una piattaforma che consente di sviluppare, distribuire ed eseguire applicazioni utilizzando la **containerizzazione**. 

### Analogia Semplice
Pensa a Docker come a delle "scatole magiche" (container) che contengono tutto il necessario per far funzionare un'applicazione: codice, librerie, dipendenze, configurazioni.

##  Perché Usare Docker?

### Problemi che Risolve
- **"Funziona sulla mia macchina"** - Con Docker funziona ovunque!
- **Dipendenze complicate** - Tutto è incluso nel container
- **Configurazioni diverse** - Ambiente standardizzato
- **Deployment complicato** - Deploy semplificato

### Vantaggi Principali
1. **Portabilità**: Gira uguale su Windows, Mac, Linux
2. **Isolamento**: Ogni applicazione nel suo ambiente
3. **Efficienza**: Condivisione risorse, avvio rapido
4. **Scalabilità**: Facile creare più istanze
5. **Consistenza**: Stesso ambiente in sviluppo e produzione

## ️ Architettura Docker

```


┌─────────────────┐ ┌─────────────────┐ ┌─────────────────┐ 
│ Container 1     │ │ Container 2     │ │ Container 3     │ 
│ (Web App)       │ │ (Database)      │ │ (Cache)         │ 
└─────────────────┘ └─────────────────┘ └─────────────────┘ 
───────────────────────────────────────────────────────────────── 
│ Docker Engine │ 
───────────────────────────────────────────────────────────────── 
│ Sistema Operativo │ 
─────────────────────────────────────────────────────────────────
```

### Componenti Principali

- **Docker Engine**: Il motore che gestisce i container
- **Docker Image**: Template per creare container (come una "ricetta")
- **Docker Container**: Istanza in esecuzione di un'immagine
- **Dockerfile**: File di testo con istruzioni per creare un'immagine
- **Docker Hub**: Registry pubblico di immagini

##  Docker vs Macchine Virtuali

| Caratteristica | Docker Container  | Macchina Virtuale      |
|----------------|-------------------|------------------------|
| **Peso**       | Leggero (MB)      | Pesante (GB)           |
| **Avvio**      | Secondi           | Minuti                 |
| **Risorse**    | Condivise         | Dedicate               |
| **OS**         | Condivide host OS | OS completo            |
| **Isolamento** | Processo          | Hardware virtualizzato |

##  Casi d'Uso Comuni

### Sviluppo
- Ambiente consistente per il team
- Test su versioni diverse
- Microservizi

### Produzione
- Deploy semplificato
- Scaling automatico
- CI/CD pipeline

### Apprendimento
- Prova tecnologie senza "sporcare" il sistema
- Esperimenti isolati
- Tutorial e corsi (come questo!)

## ️ Installazione Docker

### Windows/Mac
1. Scarica Docker Desktop dal sito ufficiale
2. Installa e avvia
3. Verifica con: `docker --version`

### Linux (Ubuntu)
``` bash
sudo apt update
sudo apt install docker.io
sudo systemctl start docker
sudo usermod -aG docker $USER
```

✅ Verifica Installazione 
``` bash
# Verifica versione
docker --version

# Test di funzionamento
docker run hello-world

# Vedere container attivi
docker ps

# Vedere tutte le immagini
docker images
```

## Concetti da Ricordare
1. **Container ≠ Immagine**: L'immagine è il template, il container è l'istanza in esecuzione
2. **Stateless**: I container dovrebbero essere "usa e getta"
3. **Un processo per container**: Best practice per mantenibilità
4. **Dati persistenti**: Usa volumi per i dati importanti

## Prossimo Passo
Ora che conosci la teoria, è ora di sporcarsi le mani! Vai al [Livello 1](../examples/level-1/README.md) per creare il tuo primo container. 

**Ricorda**: Docker può sembrare complicato all'inizio, ma con la pratica diventa naturale!