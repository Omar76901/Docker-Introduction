from flask import Flask, jsonify
import psycopg2
import os
import time

app = Flask(__name__)

# Configurazione del database tramite variabili d'ambiente
DB_HOST = os.getenv('DB_HOST', 'db')
DB_NAME = os.getenv('DB_NAME', 'scuola')
DB_USER = os.getenv('DB_USER', 'postgres')
DB_PASS = os.getenv('DB_PASS', 'postgres')

def get_db_connection():
    # Tentativo di connessione con retry (utile per quando il DB non è ancora pronto)
    for i in range(5):
        try:
            conn = psycopg2.connect(
                host=DB_HOST,
                database=DB_NAME,
                user=DB_USER,
                password=DB_PASS
            )
            # flush=True: senza, Python tiene il testo in memoria e "docker logs" non lo mostra
            print(f"Connessione al database {DB_NAME} su {DB_HOST} riuscita!", flush=True)
            return conn
        except Exception as e:
            print(f"Tentativo {i+1} fallito. Il database non è ancora pronto. Riprovo in 2 secondi...", flush=True)
            time.sleep(2)
    return None

@app.route('/')
def home():
    return jsonify({
        "message": "Benvenuti alla nostra API collegata a PostgreSQL!",
        "status": "Online",
        "endpoints": ["/studenti"]
    })

@app.route('/studenti')
def get_studenti():
    conn = get_db_connection()
    if not conn:
        return jsonify({"error": "Errore di connessione al database"}), 500
    
    cur = conn.cursor()
    cur.execute('SELECT id, nome, cognome, classe FROM studenti;')
    studenti = cur.fetchall()
    
    cur.close()
    conn.close()
    
    # Formattazione del risultato
    risultato = []
    for s in studenti:
        risultato.append({
            "id": str(s[0]),
            "nome": s[1],
            "cognome": s[2],
            "classe": s[3]
        })
        
    return jsonify(risultato)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
