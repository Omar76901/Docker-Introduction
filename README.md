# 🐳 Docker Introduction: Da Zero a Eroe 🚀

Benvenuti nel corso pratico di Docker! Questo repository è progettato per guidarti passo dopo passo nel mondo della containerizzazione, trasformando concetti complessi in esperimenti pratici e divertenti.

---

## 🎯 Obiettivi del Percorso

Il corso è strutturato per farti acquisire competenze reali attraverso il "fare":
- ✅ **Padronanza della CLI**: Impara i comandi fondamentali per gestire container e immagini.
- 🌐 **Networking & Orchestrazione**: Crea stack complesse dove i servizi comunicano tra loro.
- 💾 **Persistenza & Volumi**: Gestisci i dati in modo professionale e sicuro.
- ⚡ **Ottimizzazione**: Costruisci immagini ultra-leggere e sicure per la produzione.

---

## 🗺️ Mappa del Corso (Livelli Progressivi)

| Livello | Argomento | Cosa Imparerai? | Link |
| :--- | :--- | :--- | :--- |
| **0** | 📘 **Teoria & Setup** | Architettura, installazione e concetti base. | [Vai ➔](introduction/README.md) |
| **1** | 👋 **Hello World** | Il tuo primo container e il ciclo di vita base. | [Vai ➔](examples/01_hello-docker/README.md) |
| **2** | 🐚 **Ubuntu & Bash** | Interazione diretta con la shell di un container. | [Vai ➔](examples/02_ubuntu-exec/README.md) |
| **3** | 🌐 **Web Server** | Mapping porte, volumi e condivisione file host-guest. | [Vai ➔](examples/03_web-server/README.md) |
| **4** | 🐘 **Databases** | Persistenza dati con PostgreSQL e init scripts. | [Vai ➔](examples/04_postgres-volume/README.md) |
| **5** | 🔌 **Networking** | Stack Flask + Postgres in una rete dedicata. | [Vai ➔](examples/05_multi-container-app/README.md) |
| **6** | 🏗️ **Multi-stage** | Ottimizzazione estrema delle immagini (Go + Alpine). | [Vai ➔](examples/06_multi-stage-build/README.md) |
| **7** | 🔐 **Security & Env** | Gestione sicura dei segreti e variabili d'ambiente. | [Vai ➔](examples/07_env-variables/README.md) |
| **8** | 🪄 **Docker Init** | Generazione automatica di configurazioni Docker. | [Vai ➔](examples/08_docker-init/README.md) |
| **9** | 🛡️ **Security Scan** | Scansione vulnerabilità con Trivy. | [Vai ➔](examples/09_security-trivy/README.md) |
| **10** | 🚀 **GH Actions** | Automazione CI/CD e Build & Scan automatici. | [Vai ➔](examples/10_github-actions/README.md) |
| **Extra**| 🎮 **Minecraft** | Un server Minecraft completo gestito con Docker. | [Vai ➔](bonus/01_minecraft-server/README.md) |
| **Badge** | 🏅 **Sblocca Badge** | Guadagna badge completando i vari livelli! | [Vai ➔](BADGES.md) |

---

## 📂 Organizzazione del Repository

```text
Docker-Introduction/
├── 📘 introduction/          # Teoria e sito interattivo
├── 🛠️ examples/              # Core del corso (01-10)
│   ├── 01_hello-docker/      # Primo approccio
│   ├── ...                   # Livelli intermedi
│   ├── 08_docker-init/       # Automazione moderna
│   ├── 09_security-trivy/    # Sicurezza con Trivy
│   └── 10_github-actions/    # CI/CD con GitHub Actions
├── 🎁 bonus/                 # Progetti extra creativi
└── 📜 README.md              # La tua bussola (questo file)
```

---

## 🚀 Guida Rapida alla Sopravvivenza

Sei pronto? Ecco i comandi "salvavita" che userai più spesso:

### 🔍 Monitoraggio
```bash
docker ps              # Cosa sta girando ora?
docker images          # Quali immagini ho scaricato?
docker stats           # Quante risorse sto consumando?
```

### 🧹 Pulizia (Falla spesso!)
```bash
docker stop <name>     # Ferma un container
docker rm <name>       # Rimuovi un container (libera spazio su disco)
docker system prune -a # PULIZIA TOTALE (Rimuove tutto ciò che non è usato)
```

---

## 💡 Suggerimenti per l'Apprendimento

1.  **Sperimenta**: Non limitarti a copiare i comandi. Cambia le porte, rinomina i container, rompi le cose (tanto sono container!).
2.  **Usa i Log**: Se qualcosa non va, `docker logs <container>` è il tuo migliore amico.
3.  **Leggi i README**: Ogni livello ha una guida dettagliata con "Esperimenti Pratici" consigliati.

---

## 🤝 Supporto & Risorse

- 📖 [Documentazione Ufficiale Docker](https://docs.docker.com/)
- 🐳 [Docker Hub](https://hub.docker.com/) (Il "Play Store" delle immagini)
- 🎓 **Chiedi aiuto**: Non esitare a contattare il docente se rimani bloccato!

---

## 📜 Licenza

Questo corso è distribuito sotto licenza [Creative Commons BY-NC 4.0](LICENSE.md): puoi usarlo, modificarlo e condividerlo liberamente citando l'autore, ma **non puoi venderlo né usarlo a scopo commerciale**.

---

**Buon divertimento con Docker!** 🐳🚀
