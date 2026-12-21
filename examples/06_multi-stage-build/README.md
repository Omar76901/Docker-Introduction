# Livello 6: Multi-stage Builds & Ottimizzazione

**Obiettivo**: Imparare a creare immagini Docker professionali, sicure e incredibilmente leggere utilizzando il concetto di **Multi-stage Build**.

## 🤔 Il Problema
Quando sviluppiamo applicazioni in linguaggi compilati (come Go, Rust, Java o C++), abbiamo bisogno di molti strumenti per la compilazione (compilatori, librerie di sviluppo, cache). Tuttavia, per **eseguire** l'applicazione, ci serve solo il file binario finale.

Se usiamo un solo Dockerfile tradizionale, l'immagine finale conterrà tutti i tool di build, occupando centinaia di MB inutilmente.

## 💡 La Soluzione: Multi-stage Build
Con Docker possiamo definire più fasi (stage) nello stesso Dockerfile. Possiamo usare un'immagine "pesante" per compilare e poi copiare solo il risultato in un'immagine "leggera" per l'esecuzione.

## 📁 Struttura del Progetto
```
06_multi-stage-build/ 
├── app/ 
│   └── main.go        # Semplice web server in Go 
├── Dockerfile         # Il cuore dell'ottimizzazione 
└── README.md          # Questa guida
```

## 🚀 Sperimentiamo la differenza

### 1. Build dell'immagine ottimizzata
```bash
cd examples/06_multi-stage-build
docker build -t go-app-optimized .
```

### 2. Verifica la dimensione
Controlla quanto spazio occupa l'immagine appena creata:
```bash
docker images go-app-optimized
```
*Dovrebbe essere intorno ai 15-20 MB!*

### 3. Confronto (Teorico)
Se avessimo usato solo l'immagine base di Go (`golang:1.27`), l'immagine sarebbe stata di circa **800 MB**. 
Grazie al Multi-stage build, abbiamo ridotto la dimensione del **98%**!

## 🔍 Analisi del Dockerfile

```dockerfile
# STAGE 1: Compilazione
FROM golang:1.27-alpine AS builder
WORKDIR /app
COPY app/main.go .
RUN go build -o myapp main.go

# STAGE 2: Esecuzione
FROM alpine:3.25
RUN apk upgrade --no-cache
WORKDIR /root/
COPY --from=builder /app/myapp .
CMD ["./myapp"]
```

1.  **`AS builder`**: Diamo un nome alla prima fase.
2.  **`FROM alpine`**: Iniziamo una nuova fase da zero con un'immagine minuscola (circa 5MB).
3.  **`COPY --from=builder`**: Questo è il comando magico. Copia un file da una fase precedente a quella attuale.
4.  **`alpine:3.25` invece di `alpine:latest`**: fissare la versione rende la build ripetibile (oggi e tra sei mesi ottieni la stessa base).
5.  **`apk upgrade --no-cache`**: installa le patch di sicurezza uscite dopo la pubblicazione dell'immagine base. Senza, Trivy (Livello 9) trova vulnerabilità già risolte.

## ✅ Vantaggi
1.  **Velocità**: Immagini più piccole si scaricano e si avviano più velocemente.
2.  **Sicurezza**: Meno file ci sono nel container, meno vulnerabilità ci sono (riduzione della "superficie di attacco").
3.  **Pulizia**: Non lasciamo codice sorgente o chiavi SSH usate durante la build dentro l'immagine finale.

## 🧪 Esperimenti Pratici

### Esperimento 1: Avvia l'app
```bash
docker run -d -p 8081:8080 --name my-go-app go-app-optimized
```
Vai su [http://localhost:8081](http://localhost:8081) e verifica che funzioni!

### Esperimento 2: Ispezione interna
Prova ad entrare nel container:
```bash
docker exec -it my-go-app sh
```
Cerca il compilatore `go`. Non lo troverai! L'ambiente è pulito e contiene solo il tuo binario.

##  Tabella Riassuntiva Comandi

| Comando | Descrizione |
| :--- | :--- |
| `FROM ... AS <nome>` | Definisce una fase di build con un nome |
| `COPY --from=<nome>` | Copia file da una fase precedente |
| `docker images` | Controlla la dimensione delle immagini |
| `docker history <img>` | Mostra i livelli che compongono l'immagine |

---
**Prossimo Passo**: Ora che le tue immagini sono leggere, impariamo a gestire le configurazioni sensibili in modo sicuro con le variabili d'ambiente!

---

---

## 🏁 Missione Finale (Sblocca Badge)
Quanto è diventata piccola la tua immagine?
1. Esegui `docker images go-app-optimized`.
2. Fai uno screenshot del terminale che mostra la colonna `SIZE`.

> **Badge Sbloccato**: [Optimization Ninja](https://img.shields.io/badge/Optimization-Ninja-lightgrey?style=for-the-badge&logo=go)

---

## 🗺️ Navigazione
| [⬅️ Livello 5: Networking](../05_multi-container-app/README.md) | [🏠 Home](../../README.md) | [Livello 7: Env & Security ➔](../07_env-variables/README.md) |
| :--- | :---: | ---: |
