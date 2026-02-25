CREATE EXTENSION IF NOT EXISTS pgcrypto;

CREATE TABLE studenti (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    nome VARCHAR(100) NOT NULL,
    cognome VARCHAR(100) NOT NULL,
    classe VARCHAR(50) NOT NULL
);

INSERT INTO studenti (nome, cognome, classe) 
VALUES 
    ('Omar', 'Nespoli', '5FT-I'),
    ('Luca', 'Verdi', '4A'),
    ('Giulia', 'Bianchi', '3B');
