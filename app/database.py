import sqlite3
import os # Importante para garantir que a pasta exista

def conectar():
    # Garante que a pasta 'data' existe antes de conectar
    if not os.path.exists('data'):
        os.makedirs('data')
    conn = sqlite3.connect('data/sistema_tributario.db')
    return conn

def inicializar_banco():
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS empresas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            cnpj TEXT UNIQUE NOT NULL,
            nome_fantasia TEXT NOT NULL,
            faturamento_anual REAL NOT NULL
        )
    ''')
    conn.commit()
    conn.close()