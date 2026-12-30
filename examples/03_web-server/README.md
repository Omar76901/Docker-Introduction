# Livello 3: Container con File e Porte

**Obiettivo**: Creare un server web Apache che serve file dalla nostra macchina e sia accessibile dal browser.

##  Cosa Costruiremo

Un server Apache che:
- Serve file HTML dalla nostra cartella locale
- È accessibile dal browser su `http://localhost:8080`
- Dimostra il mapping di porte e volumi

##  Preparazione

In questo repo la struttura e i file sono gia' pronti. Vai nella cartella dell'esempio:

```bash
cd examples/03_web-server
```

##  Creiamo il Nostro Sito

### Index.html
```html
<!DOCTYPE html>
<html lang="it">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Il Mio Primo Sito Docker</title>
    <style>
        body {
            font-family: Arial, sans-serif;
            max-width: 800px;
            margin: 50px auto;
            padding: 20px;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
        }
        .container {
            background: rgba(255,255,255,0.1);
            padding: 30px;
            border-radius: 10px;
            backdrop-filter: blur(10px);
        }
        h1 { color: #fff; text-align: center; }
        .docker-info {
            background: rgba(0,0,0,0.2);
            padding: 15px;
            border-radius: 5px;
            margin: 20px 0;
        }
    </style>
</head>
<body>
    <div class="container">
        <h1> Benvenuto nel Mio Primo Sito Docker!</h1>
        
        <div class="docker-info">
            <h3> Info Container</h3>
            <p><strong>Server:</strong> Apache HTTP Server</p>
            <p><strong>Container:</strong> docker-apache</p>
            <p><strong>Porta:</strong> 8080 → 80</p>
            <p><strong>Timestamp:</strong> <span id="timestamp"></span></p>
        </div>

        <h3>✅ Hai imparato:</h3>
        <ul>
            <li>Mapping delle porte Docker</li>
            <li>Mount di cartelle locali</li>
            <li>Esecuzione di servizi web</li>
            <li>File sharing tra host e container</li>
        </ul>

        <h3> Prova ora:</h3>
        <ol>
            <li>Modifica questo file HTML</li>
            <li>Ricarica la pagina (F5)</li>
            <li>Vedi le modifiche dal vivo!</li>
        </ol>
    </div>

    <script>
        document.getElementById('timestamp').textContent = new Date().toLocaleString();
        
        // Aggiorna ogni secondo
        setInterval(() => {
            document.getElementById('timestamp').textContent = new Date().toLocaleString();
        }, 1000);
    </script>
</body>
</html>
```

### About.html

```html
<!DOCTYPE html>
<html lang="it">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>About - Docker Apache</title>
    <link rel="stylesheet" href="styles.css">
</head>
<body>
    <div class="container">
        <h1> About Docker</h1>
        
        <nav>
            <a href="index.html">Home</a> | 
            <a href="about.html">About</a>
        </nav>

        <h3> Questo è un esempio di:</h3>
        <ul>
            <li><strong>Volume Mounting:</strong> I file HTML sono nella tua cartella locale</li>
            <li><strong>Port Mapping:</strong> Porta 8080 del host → Porta 80 del container</li>
            <li><strong>Live Editing:</strong> Modifica i file e vedrai i cambiamenti subito</li>
        </ul>

        <h3> Comando utilizzato:</h3>
        <code>
            docker run -d --name apache-server -p 8080:80 -v $(pwd)/html:/usr/local/apache2/htdocs/ httpd:2.4
        </code>
    </div>
</body>
</html>
```

### Styles.css

```css
body {
    font-family: Arial, sans-serif;
    max-width: 800px;
    margin: 50px auto;
    padding: 20px;
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    color: white;
}

nav {
    text-align: center;
    margin: 20px 0;
}

nav a {
    color: #fff;
    text-decoration: none;
    padding: 10px 15px;
    background: rgba(255,255,255,0.2);
    border-radius: 5px;
    margin: 0 5px;
}

code {
    background: rgba(0,0,0,0.3);
    padding: 15px;
    display: block;
    border-radius: 5px;
    overflow-x: auto;
    margin: 10px 0;
    font-family: 'Courier New', monospace;
}
```

##  Lanciamo il Server

> ⚠️ **La porta 8080 deve essere libera.** Se il sito del Livello 0 è ancora acceso, rimuovilo prima: `docker rm -f intro-docker-site intro-docker-dev`. Altrimenti otterrai l'errore `port is already allocated`.

### Opzione 1: Docker CLI
```bash
# Avviare Apache con volume e port mapping
# Bash / Git Bash
docker run -d \
  --name apache-server \
  -p 8080:80 \
  -v "$(pwd)/html:/usr/local/apache2/htdocs/" \
  httpd:2.4

# PowerShell
docker run -d `
  --name apache-server `
  -p 8080:80 `
  -v "${PWD}/html:/usr/local/apache2/htdocs/" `
  httpd:2.4
```

> ⚠️ **Quale comando usare?** Usa il blocco "Bash / Git Bash" solo se hai aperto un terminale Bash o Git Bash. Usa il blocco "PowerShell" solo se hai aperto PowerShell. Mischiarli (es. copiare il comando Bash dentro PowerShell) produce errori perché per andare a capo Bash usa `\` e PowerShell usa il backtick `` ` ``: con il simbolo sbagliato il comando viene spezzato a metà.

### Parametri Spiegati:

- `-d`: Esecuzione in background (detached)
- `--name apache-server`: Nome del container
- `-p 8080:80`: Mappa le porte (Porta Host : Porta Container)
  - `8080`: La porta sul tuo computer (Host)
  - `80`: La porta interna al container (Default di Apache)
- `-v ...:/usr/local/apache2/htdocs/`: Monta la cartella locale nel container
- `httpd:2.4`: Immagine Apache HTTP Server

### Opzione 2: Docker Compose

In alternativa puoi usare il file `webServer.yml` gia' presente (se hai già provato l'Opzione 1, rimuovi prima quel container, perché il nome è lo stesso):

```bash
docker rm -f apache-server
docker compose -f webServer.yml up -d
```

##  Tabella Riassuntiva Comandi

| Comando                      | Descrizione                                    |
|:-----------------------------|:-----------------------------------------------|
| `-p <host>:<container>`      | Collega una porta locale a una del container   |
| `-v <host-path>:<cont-path>` | Condivide una cartella locale col container    |
| `docker logs <nome>`         | Mostra i log del server web                    |
| `docker top <nome>`          | Mostra i processi in esecuzione nel container  |
| `docker stats <nome>`        | Mostra l'uso di CPU, RAM e Rete in tempo reale |

##  Testiamo il Sito

1. **Apri il browser** e vai su: `http://localhost:8080`
2. **Dovresti vedere** la tua pagina HTML!
3. **Prova la pagina About**: `http://localhost:8080/about.html`

##  Esperimenti Pratici

### Esperimento 1: Modifica Live
1. Modifica il file `html/index.html`
2. Cambia il titolo o aggiungi del contenuto
3. Ricarica la pagina nel browser
4. **Magia!** Le modifiche sono visibili subito!

---

---

## 🏁 Missione Finale (Sblocca Badge)
Dimostra di aver configurato correttamente il Web Server e i volumi.
1. Fai una modifica al file `html/index.html` (es. aggiungi il tuo nome).
2. Apri il browser su `http://localhost:8080`.
3. Fai uno screenshot della pagina web che mostra la tua modifica.

> **Badge Sbloccato**: [Port Mapper](https://img.shields.io/badge/Port-Mapper-orange?style=for-the-badge&logo=nginx)

---

## 🗺️ Navigazione
| [⬅️ Livello 2: Ubuntu](../02_ubuntu-exec/README.md) | [🏠 Home](../../README.md) | [Livello 4: Database ➔](../04_postgres-volume/README.md) |
|:----------------------------------------------------|:--------------------------:|---------------------------------------------------------:|
