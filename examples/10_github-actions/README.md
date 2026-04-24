# Livello 10: CI/CD con GitHub Actions 🚀

**Obiettivo**: Automatizzare il processo di build e sicurezza. Imparerai come far sì che GitHub buildi la tua immagine Docker e la scansioni automaticamente ad ogni "push" del codice.

## 🤖 Cos'è il CI/CD?
- **CI (Continuous Integration)**: Ad ogni modifica del codice, il sistema builda l'immagine e esegue i test (e gli scan di sicurezza).
- **CD (Continuous Deployment)**: Se i test passano, l'immagine viene inviata automaticamente a un registry (come Docker Hub) o pubblicata in produzione.

## 🛠️ GitHub Actions
GitHub Actions è uno strumento potente integrato in GitHub che permette di creare dei "workflow" (flussi di lavoro) automatizzati.

### La nostra Pipeline
In questo repository, abbiamo creato un file speciale: `.github/workflows/docker-ci.yml`. Questo file dice a GitHub di:
1. Scaricare il codice.
2. Eseguire il login su Docker Hub (opzionale).
3. **Buildare** l'immagine Docker.
4. **Scansionare** l'immagine con Trivy.

## 📂 Struttura del Workflow
Ecco come appare un semplice file di workflow:

```yaml
name: Docker CI

on:
  push:
    branches: [ "main" ]

jobs:
  build-and-scan:
    runs-on: ubuntu-latest
    steps:
      - name: Checkout code
        uses: actions/checkout@v4

      - name: Build Docker image
        run: docker build -t my-app:latest ./examples/09_security-trivy

      - name: Run Trivy vulnerability scanner
        uses: aquasecurity/trivy-action@master
        with:
          image-ref: 'my-app:latest'
          format: 'table'
          exit-code: '1' # Fa fallire la pipeline se trova vulnerabilità gravi
          severity: 'CRITICAL,HIGH'
```

## 🚀 Come testarlo?
Poiché GitHub Actions gira sui server di GitHub, per vederlo in funzione dovresti:
1. Fare il **Push** di questo repository sul tuo account GitHub.
2. Andare nella tab **"Actions"** del tuo repository.
3. Vedrai il workflow "Docker CI" che parte automaticamente!

## 🧪 Esperimento Pratico
Prova a modificare la severità in `exit-code: '0'` nel file `.github/workflows/docker-ci.yml`. In questo modo, anche se Trivy trova errori, la pipeline risulterà "verde". *Nota: In produzione, vogliamo che fallisca se ci sono rischi critici!*

---

## 🏁 Missione Finale (Sblocca Badge)
Hai automatizzato il tuo lavoro?
1. Apri la tab **Actions** sul tuo repository GitHub (dopo aver fatto il push).
2. Se il workflow è passato (o anche se è fallito per motivi di sicurezza, ma è partito!), fai uno screenshot della pagina.

> **Badge Sbloccato**: [DevOps Hero](https://img.shields.io/badge/DevOps-Hero-green?style=for-the-badge&logo=githubactions)

---

## 🗺️ Navigazione
| [⬅️ Livello 9: Security Scan](../09_security-trivy/README.md) | [🏠 Home](../../README.md) | [🏅 Sblocca Badge ➔](../../BADGES.md) |
| :--- | :---: | ---: |
