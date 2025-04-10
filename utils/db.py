import sqlite3
import pickle
import os

def init_db(path='voiceprints/voiceprints.db'):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    conn = sqlite3.connect(path)
    c = conn.cursor()
    c.execute('''
        CREATE TABLE IF NOT EXISTS users (
            username TEXT,
            passphrase TEXT,
            embedding BLOB,
            PRIMARY KEY (username, passphrase)
        )
    ''')
    conn.commit()
    return conn

def save_voiceprint(conn, username, passphrase, embedding):
    blob = pickle.dumps(embedding)
    conn.execute('REPLACE INTO users (username, passphrase, embedding) VALUES (?, ?, ?)', (username, passphrase, blob))
    conn.commit()

def get_voiceprint(conn, username):
    cursor = conn.execute('SELECT embedding, passphrase FROM users WHERE username=?', (username,))
    row = cursor.fetchone()
    return (pickle.loads(row[0]) if row else None, row[1] if row else None)