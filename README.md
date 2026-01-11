
# FastAPI Book Management API

Progetto FastAPI per la gestione di libri e autori con database PostgreSQL e autenticazione JWT.

## Struttura del progetto

```
├─ app/
│  ├─ main.py              # Entrypoint FastAPI
│  ├─ core/
│  │  ├─ config.py         # Configurazioni globali
│  │  ├─ deps.py           # Dipendenze comuni
│  │  └─ security.py       # Utility sicurezza JWT
│  ├─ db/
│  │  ├─ base.py           # Base SQLAlchemy
│  │  ├─ models.py         # Modelli ORM (Book, Author)
│  │  ├─ models_user.py    # Modello ORM User
│  │  └─ session.py        # Connessione/sessione async
│  ├─ routers/
│  │  ├─ books.py          # Endpoint CRUD libri
│  │  ├─ authors.py        # Endpoint CRUD autori
│  │  └─ auth.py           # Endpoint login/registrazione
│  ├─ schemas/
│  │  ├─ books.py          # Schema Pydantic libri
│  │  ├─ authors.py        # Schema Pydantic autori
│  │  └─ users.py          # Schema Pydantic utenti
│  └─ services/
│     ├─ books.py          # Logica di business libri
│     ├─ authors.py        # Logica di business autori
│     └─ users.py          # Logica di business utenti
├─ tests/
│  └─ test_books.py        # Test unitari (pytest)
├─ .env                    # Variabili ambiente (DB_URL)
├─ requirements.txt        # Dipendenze
└─ README.md               # Documentazione progetto
```

## Sicurezza e autenticazione

Questa API utilizza OAuth2 con JWT per proteggere le operazioni di creazione, modifica ed eliminazione su libri e autori.

- Gli endpoint protetti richiedono un token Bearer JWT.
- Per ottenere un token, registrarsi tramite `/register` e poi autenticarsi tramite `/login`.
- Gli endpoint di sola lettura (GET) restano pubblici.

### Esempio di autenticazione

1. **Registrazione**
   ```http
   POST /register
   {
     "username": "tuo_username",
     "password": "tua_password"
   }
   ```
2. **Login**
   ```http
   POST /login
   Content-Type: application/x-www-form-urlencoded
   username=tuo_username&password=tua_password
   ```
   La risposta conterrà `access_token` da usare come Bearer Token.

3. **Chiamata a endpoint protetto**
   ```http
   Authorization: Bearer <access_token>
   ```

#### Note Swagger UI

- Puoi autenticarti sia tramite il pulsante "Authorize" (inserendo username e password) sia incollando direttamente il token JWT come Bearer Token.
- Dopo l'autenticazione, puoi accedere agli endpoint protetti direttamente dalla documentazione interattiva.

## Setup

1. Crea un virtual environment:
   ```bash
   python -m venv .venv
   .venv\Scripts\activate  # Windows
   ```

2. Installa le dipendenze:
   ```bash
   pip install -r requirements.txt
   ```

3. Configura il file `.env` con le tue credenziali del database

4. Avvia il server:
   ```bash
   uvicorn app.main:app --reload
   ```

## Testing

```bash
pytest
```

## Setup

1. Crea un virtual environment:
   ```bash
   python -m venv .venv
   .venv\Scripts\activate  # Windows
   ```

2. Installa le dipendenze:
   ```bash
   pip install -r requirements.txt
   ```

3. Configura il file `.env` con le tue credenziali del database

4. Avvia il server:
   ```bash
   uvicorn app.main:app --reload
   ```

