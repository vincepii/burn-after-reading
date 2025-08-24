import sqlite3

DATABASE_NAME = 'secrets.db'

def get_db_connection():
    """Creates a connection to the SQLite database."""
    conn = sqlite3.connect(DATABASE_NAME)
    # This line makes the database return rows that can be accessed by column name
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    """Initializes the database and creates the secrets table if it doesn't exist."""
    conn = get_db_connection()
    # Use a 'with' statement to ensure the connection is closed
    with conn:
        conn.execute('''
            CREATE TABLE IF NOT EXISTS secrets (
                id TEXT PRIMARY KEY,
                secret TEXT NOT NULL
            )
        ''')
    print("Database initialized.")

def save_secret(secret_id, secret_text):
    """Saves a new secret to the database."""
    conn = get_db_connection()
    with conn:
        conn.execute('INSERT INTO secrets (id, secret) VALUES (?, ?)',
                     (secret_id, secret_text))
    print(f"Secret with ID {secret_id} saved.")

def get_and_delete_secret(secret_id):
    """
    Retrieves a secret by its ID and immediately deletes it.
    This is the core "burn-after-reading" logic.
    """
    conn = get_db_connection()
    secret = None
    with conn:
        # 1. First, find the secret
        cursor = conn.cursor()
        cursor.execute('SELECT secret FROM secrets WHERE id = ?', (secret_id,))
        result = cursor.fetchone()

        # 2. If we found it, store the text and delete the row
        if result:
            secret = result['secret']
            print(f"Secret with ID {secret_id} found. Deleting it now.")
            conn.execute('DELETE FROM secrets WHERE id = ?', (secret_id,))
        else:
            print(f"Secret with ID {secret_id} not found.")
            
    return secret
