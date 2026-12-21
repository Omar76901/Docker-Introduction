# Livello 10: CI/CD con GitHub Actions 🚀

**Obiettivo**: Automatizzare il processo di build e sicurezza. Imparerai come far sì che GitHub buildi la tua immagine Docker e la scansioni automaticamente ad ogni "push" del codice.

## 🤖 Cos'è il CI/CD?
- **CI (Continuous Integration)**: Ad ogni modifica del codice, il sistema builda l'immagine e esegue i test (e gli scan di sicurezza).
- **CD (Continuous Deployment)**: Se i test passano, l'immagine viene inviata automaticamente a un registry (come Docker Hub) o pubblicata in produzione.

## 🛠️ GitHub Actions
GitHub Actions è uno strumento potente integrato in GitHub che permette di creare dei "workflow" (flussi di lavoro) automatizzati.

### La nostra Pipeline
In questo repository c'è un file speciale: `.github/workflows/docker-ci.yml`. Ad ogni push (e ad ogni Pull Request) dice a GitHub di:
1. Scaricare il codice.
2. **Buildare** le immagini Docker del corso.
3. **Scansionarle** con Trivy (lo stesso tool del Livello 9).

Il workflow ha **due job**, perché le immagini del corso non sono tutte uguali:

| Job | Cosa scansiona | Se trova vulnerabilità gravi... |
| :--- | :--- | :--- |
| **Demo scan** | L'immagine del Livello 9, **volutamente** vecchia (`python:3.4-slim`) | Scrive il report nel riepilogo della run, ma **non** blocca la pipeline: lì le vulnerabilità servono per l'esercizio |
| **Security gate** | Le immagini "vere": sito del Livello 0, app del Livello 5, Go del Livello 6 | La pipeline **fallisce** ❌ finché non le sistemi |

## 📂 Struttura del Workflow
Ecco una versione semplificata del job "Security gate":

```yaml
name: Docker CI

on:
  push:
    branches: [ "main" ]
  pull_request:
    branches: [ "main" ]

permissions:
  contents: read # il workflow può solo leggere il codice, niente di più

jobs:
  security-gate:
    runs-on: ubuntu-latest
    steps:
      - name: Checkout code
        uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1

      - name: Build Docker image
        run: docker build -t my-app:latest ./examples/06_multi-stage-build

      - name: Run Trivy vulnerability scanner
        uses: aquasecurity/trivy-action@ed142fd0673e97e23eac54620cfb913e5ce36c25 # v0.36.0
        with:
          image-ref: 'my-app:latest'
          format: 'table'
          exit-code: '1'        # fa fallire la pipeline se trova vulnerabilità gravi
          ignore-unfixed: true  # ignora quelle per cui non esiste ancora una patch
          severity: 'CRITICAL,HIGH'
```

### 🔒 Perché quella stringa lunghissima dopo la `@`?
Dopo `uses:` scegli **quale versione** dell'action usare. Hai tre possibilità:

| Riferimento | Esempio | Rischio |
| :--- | :--- | :--- |
| Un branch | `@master` | Prendi **qualsiasi cosa** venga pubblicata domani, anche codice malevolo |
| Un tag | `@v0.36.0` | Meglio, ma un tag **si può spostare** su un altro commit |
| Lo SHA del commit | `@ed142fd...` | Identifica **esattamente** quel codice: non si può cambiare |

Non è un rischio teorico. Il **19 marzo 2026** qualcuno ha rubato le credenziali dei manutentori di Trivy e ha spostato **76 tag su 77** di `aquasecurity/trivy-action` su codice che rubava i segreti dalle pipeline ([advisory GHSA-69fq-xp46-6x23](https://github.com/advisories/GHSA-69fq-xp46-6x23)). Per circa 12 ore chi usava `@master` o un tag ha eseguito il malware senza accorgersene. Chi usava lo **SHA** di un commit sicuro non ha avuto nessun problema.

Il commento `# v0.36.0` serve a noi umani per capire che versione è. Per non dover aggiornare gli SHA a mano, il file `.github/dependabot.yml` chiede a **Dependabot** di proporre gli aggiornamenti ogni settimana con una Pull Request.

### 🕵️ E se Trivy sbaglia? (falsi positivi)
Gli scanner non sono perfetti. Nell'immagine del Livello 5 Trivy segnala `setuptools 70.3.0` con la vulnerabilità **CVE-2025-47273**, ma setuptools non è nemmeno installato: è la versione che **pip** dichiara per un pezzetto di codice che si porta dentro (`pkg_resources`), e la parte vulnerabile (`PackageIndex`) lì non c'è.

Cosa **non** fare: abbassare la severità, mettere `exit-code: '0'` o ignorare la CVE ovunque.
Cosa fare: un'eccezione **precisa, motivata e con scadenza** nel file `.trivyignore.yaml`:

```yaml
vulnerabilities:
  - id: CVE-2025-47273
    purls:
      - "pkg:pypi/setuptools@70.3.0"  # solo questo pacchetto, solo questa versione
    statement: "Falso positivo: ..."  # il perché, scritto per chi verrà dopo
    expired_at: 2027-06-30            # dopo questa data l'eccezione smette di valere
```

## 🚀 Come testarlo?
Poiché GitHub Actions gira sui server di GitHub, per vederlo in funzione dovresti:
1. Fare il **Push** di questo repository sul tuo account GitHub.
2. Andare nella tab **"Actions"** del tuo repository.
3. Vedrai il workflow "Docker CI" che parte automaticamente!
4. Apri la run e scorri il **riepilogo** (Summary): troverai la tabella di Trivy del job "Demo scan".

## 🧪 Esperimenti Pratici

### Esperimento 1: Rompi il gate
Nel `Dockerfile` del Livello 6 cambia `FROM golang:1.27-alpine` in `FROM golang:1.21-alpine` (una versione di Go vecchia e non più supportata) e fai push. Il job **Security gate (multi-stage-build)** diventerà rosso: Trivy trova decine di vulnerabilità nella libreria standard di Go. Rimetti la versione giusta e torna verde.

### Esperimento 2: Report o blocco?
Nel file `.github/workflows/docker-ci.yml` cambia `exit-code: '1'` in `exit-code: '0'` nel job "Security gate". Ora, anche se Trivy trova errori, la pipeline risulterà "verde". *Nota: In produzione vogliamo che fallisca se ci sono rischi critici! Il report senza blocco ha senso solo per casi come la nostra demo.*

## 🌍 Bonus: pubblicare il sito introduttivo con GitHub Actions

Il CI/CD non serve solo a buildare e scansionare immagini: può anche **pubblicare un sito** automaticamente. Questo repository include un secondo workflow, `.github/workflows/deploy-pages.yml`, che pubblica il sito interattivo del Livello 0 (`introduction/site/`) su **GitHub Pages** ad ogni push su `main`/`master` — utile per chi vuole vedere le slide introduttive senza dover clonare il repo e lanciare un container.

```yaml
name: Deploy Pages

on:
  push:
    branches: [ "main", "master" ]
    paths:
      - "introduction/site/**"
      - ".github/workflows/deploy-pages.yml"
  workflow_dispatch:

permissions:
  contents: read

jobs:
  deploy:
    runs-on: ubuntu-latest
    permissions:
      contents: read
      pages: write    # serve per pubblicare su GitHub Pages
      id-token: write # serve a deploy-pages per autenticarsi
    environment:
      name: github-pages
      url: ${{ steps.deployment.outputs.page_url }}
    steps:
      - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
        with:
          persist-credentials: false
      - uses: actions/configure-pages@45bfe0192ca1faeb007ade9deae92b16b8254a0d # v6.0.0
      - uses: actions/upload-pages-artifact@184611a949513b20f61dfa428290541c8711cfdf # v5.0.1
        with:
          path: introduction/site
      - id: deployment
        uses: actions/deploy-pages@368f82528645a54fb793d4d04e342629a3f51346 # v5.0.1
```

**Come funziona:**
- Si attiva solo quando cambia qualcosa dentro `introduction/site/` (così non rifà il deploy ad ogni commit del corso), oppure manualmente da **Actions → Deploy Pages → Run workflow**
- `upload-pages-artifact` impacchetta solo la cartella `introduction/site` (non l'intero repo)
- `deploy-pages` pubblica quel pacchetto sull'URL di GitHub Pages del repository

**Per attivarlo sul tuo repository** (richiede repo pubblica, o GitHub Pro/Team per repo private):
1. Vai su **Settings → Pages**
2. In **Build and deployment → Source**, scegli **GitHub Actions** (non "Deploy from a branch")
3. Fai un push, o lancia il workflow manualmente da **Actions → Deploy Pages**
4. Dopo qualche secondo l'URL apparirà sia nella tab Pages che nell'output del job (`steps.deployment.outputs.page_url`)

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
