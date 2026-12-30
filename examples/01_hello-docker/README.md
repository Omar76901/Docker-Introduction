# Livello 1: Il Tuo Primo Container

**Obiettivo**: Creare ed eseguire il primo container Docker per capire i concetti base.

##  Esperimento 1: Hello World

Il modo più semplice per iniziare è con l'immagine `hello-world`:

```bash
docker run hello-world
```

### Cosa Succede?
1. Docker cerca l'immagine `hello-world` localmente
2. Non la trova, quindi la scarica da Docker Hub
3. Crea un container da quell'immagine
4. Esegue il container
5. Il container stampa il messaggio e si ferma

##  Pulizia

Dopo aver terminato l'esperimento, è buona norma rimuovere il container per non occupare spazio inutilmente (fallo **dopo** la Missione Finale: lì il container ti serve ancora):

```bash
# Rimuovere il container (usa l'ID o il nome trovato con ps -a)
docker rm <container-id>
```

##  Tabella Riassuntiva Comandi

| Comando | Descrizione |
| :--- | :--- |
| `docker run <image>` | Scarica (se necessario), crea ed esegue un container |
| `docker ps -a` | Mostra tutti i container (in esecuzione e fermi) |
| `docker images` | Elenca tutte le immagini scaricate localmente |
| `docker inspect <id>` | Mostra dettagli tecnici approfonditi sul container |
| `docker rm <id>` | Rimuove definitivamente un container fermo |

---

---

## 🏁 Missione Finale (Sblocca Badge)
Hai avviato il tuo primo container? Ottimo!
1. Esegui `docker ps -a`.
2. Dovresti vedere il container `hello-world` con lo stato `Exited`.
3. Fai uno screenshot per dimostrare che il container è stato eseguito correttamente.

> **Badge Sbloccato**: [Hello Container](https://img.shields.io/badge/Hello-Container-success?style=for-the-badge&logo=docker)

---

## 🗺️ Navigazione
| [⬅️ Livello 0: Teoria](../../introduction/README.md) | [🏠 Home](../../README.md) | [Livello 2: Ubuntu ➔](../02_ubuntu-exec/README.md) |
| :--- | :---: | ---: |