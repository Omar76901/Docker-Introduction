# Livello 9: Security Scan con Trivy 🛡️

**Obiettivo**: Imparare a identificare vulnerabilità nelle tue immagini Docker utilizzando **Trivy**, uno dei tool di sicurezza più popolari nel mondo cloud-native.

## 🤔 Perché la sicurezza è importante?
Spesso le immagini che usiamo come base (`FROM python`, `FROM node`, ecc.) contengono pacchetti di sistema obsoleti con vulnerabilità note (CVE). Se non controlliamo le nostre immagini, potremmo distribuire applicazioni facilmente attaccabili.

## 🛠️ Cos'è Trivy?
Trivy è uno scanner di vulnerabilità completo e facile da usare. La cosa fantastica è che puoi usarlo **tramite Docker** senza dover installare nulla sul tuo computer!

## 🚀 Mettiamoci alla prova

In questa cartella abbiamo un `Dockerfile` che usa un'immagine base molto vecchia (`python:3.4-slim`). Vediamo cosa scopre Trivy.

### 1. Build dell'immagine "vulnerabile"
```bash
cd examples/09_security-trivy
docker build -t vulnerable-app .
```

### 2. Esegui lo Scan con Trivy
Invece di installare Trivy, usiamo il container ufficiale per scansionare la nostra immagine locale:

```bash
docker run --rm -v /var/run/docker.sock:/var/run/docker.sock aquasec/trivy:latest image vulnerable-app
```

> 💡 **Nota su Windows**: in **Git Bash** il comando sopra può fallire perché Git Bash riscrive automaticamente il path `/var/run/docker.sock` come se fosse un path Windows. Se ottieni un errore legato al socket, usa invece **PowerShell** con questa variante (path scritto con doppio slash iniziale per evitare la conversione):
> ```powershell
> docker run --rm -v //var/run/docker.sock:/var/run/docker.sock aquasec/trivy:latest image vulnerable-app
> ```
> Se anche questo non funziona (capita con alcune configurazioni di Docker Desktop), in alternativa puoi esportare l'immagine e farla scansionare a Trivy senza montare il socket:
> ```bash
> docker save vulnerable-app -o vulnerable-app.tar
> docker run --rm -v "${PWD}:/work" aquasec/trivy:latest image --input /work/vulnerable-app.tar
> ```

### 3. Analizza i risultati
Vedrai una tabella con diverse categorie di rischio:
- **UNKNOWN / LOW**: Trascurabili.
- **MEDIUM / HIGH**: Da tenere d'occhio.
- **CRITICAL**: Da risolvere immediatamente!

## 🔧 Come risolvere le vulnerabilità?
La soluzione più semplice è quasi sempre:
1. **Aggiornare l'immagine base**: Passa a versioni più recenti (es. `python:3.11-slim` o `alpine`).
2. **Multi-stage builds**: Come abbiamo visto nel Livello 6, rimuovere i tool di build riduce drasticamente la superficie di attacco.

## 🧪 Esperimento Pratico
1. Modifica il `Dockerfile` cambiando l'immagine base in `python:3.11-slim`.
2. Riesegui la build: `docker build -t safe-app .`.
3. Riesegui lo scan: `docker run --rm -v /var/run/docker.sock:/var/run/docker.sock aquasec/trivy:latest image safe-app`.
4. Nota come il numero di vulnerabilità critiche scende drasticamente (o sparisce!).

---

## 🏁 Missione Finale (Sblocca Badge)
Hai trovato i "bug" di sicurezza?
1. Esegui lo scan sull'immagine `vulnerable-app`.
2. Fai uno screenshot della tabella dei risultati di Trivy che mostra almeno una vulnerabilità "CRITICAL".

> **Badge Sbloccato**: [Security Officer](https://img.shields.io/badge/Security-Officer-blueviolet?style=for-the-badge&logo=trivy)

---

## 🗺️ Navigazione
| [⬅️ Livello 8: Docker Init](../08_docker-init/README.md) | [🏠 Home](../../README.md) | [Livello 10: GitHub Actions ➔](../10_github-actions/README.md) |
| :--- | :---: | ---: |
