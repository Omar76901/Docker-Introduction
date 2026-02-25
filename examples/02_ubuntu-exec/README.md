# Livello 2: Ubuntu e il Comando Exec

**Obiettivo**: Imparare come interagire con i container in esecuzione tramite il comando `exec` e familiarizzare con i container basati su Ubuntu.

##  Esperimento 1: Ubuntu Container

Il modo migliore per sperimentare il comando `exec` è con un container Ubuntu in esecuzione:

Avviamo un container Ubuntu in modalità detached (background)
```bash
docker run -d --name ubuntu-container ubuntu:latest sleep infinity
```

### Perché `sleep infinity`?
I container Docker si fermano quando il processo principale termina. Il comando `sleep infinity`
mantiene il container in esecuzione indefinitamente, così possiamo interagire con esso.

##  Entrare nel Container con Exec

Il comando `exec` ci permette di "entrare" in un container in esecuzione e interagire con esso:
Entrare nel container con una shell interattiva
```bash
docker exec -it ubuntu-container bash
``` 

### Parametri Spiegati:
- `-i`: Mantiene lo STDIN aperto anche se non collegato (interattivo)
- `-t`: Alloca un pseudo-TTY (terminale)
- `ubuntu-container`: Il nome del container
- `bash`: Il comando da eseguire nel container (una shell Bash)

### Cosa puoi fare dentro il container:

```bash
# Controllare la versione di Ubuntu
cat /etc/os-release

# Aggiornare il package manager
apt update

# Installare software (esempio con ping)
apt install -y iputils-ping

# Provare il ping a Google
ping -c 3 google.com

# Verificare il file system
ls -la /

# Uscire dalla shell del container (o premi Ctrl+D)
exit
```

##  Tabella Riassuntiva Comandi

| Comando | Descrizione |
| :--- | :--- |
| `docker run -d --name <nome> <immagine>` | Avvia un container in background (detached) |
| `docker exec -it <nome> <comando>` | Esegue un comando interattivo in un container attivo |
| `docker stop <nome>` | Ferma un container in esecuzione |
| `docker start <nome>` | Fa ripartire un container fermo |
| `docker rm -f <nome>` | Ferma e rimuove forzatamente un container |

##  Eseguire Comandi Singoli

Non è necessario entrare in una shell interattiva. Possiamo anche eseguire comandi singoli:
```bash
#Controllare l'utente corrente nel container
docker exec ubuntu-container whoami

#Verificare la directory corrente
docker exec ubuntu-container pwd

#Creare un file
docker exec ubuntu-container touch /tmp/test-file.txt

#Verificare che il file sia stato creato
docker exec ubuntu-container ls -la /tmp
```

##  Considerazioni Pratiche

### Persistenza
Ricorda che qualsiasi modifica all'interno del container viene persa quando il container viene rimosso.

### Casi d'uso comuni per `exec`:
- Debug di container in esecuzione
- Configurazione manuale di servizi
- Installazione temporanea di strumenti di diagnostica
- Verifica di configurazioni e file
- Ispezione dei log interni

---

---

## 🏁 Missione Finale (Sblocca Badge)
Dimostra di saper interagire con il sistema operativo del container.
1. Entra nel container Ubuntu.
2. Esegui `cat /etc/os-release`.
3. Copia l'output (o fai uno screenshot) che mostra la versione di Ubuntu in esecuzione.

> **Badge Sbloccato**: [Shell Master](https://img.shields.io/badge/Shell-Master-yellow?style=for-the-badge&logo=gnubash)

---

## 🗺️ Navigazione
| [⬅️ Livello 1: Hello World](../01_hello-docker/README.md) | [🏠 Home](../../README.md) | [Livello 3: Web Server ➔](../03_web-server/README.md) |
| :--- | :---: | ---: |

