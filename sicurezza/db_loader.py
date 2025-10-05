import sqlite3

DB_PATH = "/home/emilio/Documents/Piattaforme/keystone_accessi.db"

def carica_accessi():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("SELECT mese, giorno, ora, ip FROM accessi")
    righe = cursor.fetchall()
    conn.close()
    return righe

