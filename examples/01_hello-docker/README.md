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

##  Analisi del Primo Container

Vediamo cosa è successo:

```bash
# Vedere tutti i container (anche quelli fermati)
docker ps -a

# Vedere le immagini scaricate
docker images

# Informazioni dettagliate su un container
docker inspect <container-id>
```