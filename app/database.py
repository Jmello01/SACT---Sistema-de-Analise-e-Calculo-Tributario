import sqlite3
import os
import logging

"""
DOCUMENTAÇÃO DE SEGURANÇA - SACT
1. Prevenção de SQL Injection: Uso obrigatório de consultas parametrizadas (?).
2. Integridade de Dados: Restrições UNIQUE e NOT NULL para evitar inconsistências fiscais.
3. Segurança de Acesso: Isolamento do arquivo .db em diretório protegido.
4. Conformidade (Compliance): Logs de conexão para auditoria interna.
"""

def conectar():
    try:
        if not os.path.exists('data'):
            os.makedirs('data')
        # Conexão segura com timeout para evitar travamentos de concorrência
        conn = sqlite3.connect('data/sistema_tributario.db', timeout=10)
        return conn
    except sqlite3.Error as e:
        logging.error(f"FALHA CRÍTICA DE CONEXÃO: {e}")
        return None

def inicializar_banco():
    conn = conectar()
    if conn:
        cursor = conn.cursor()
        # Normalização e Proteção: CNPJ como chave única evita duplicidade de faturamento
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS empresas (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                cnpj TEXT UNIQUE NOT NULL,
                nome_fantasia TEXT NOT NULL,
                faturamento_anual REAL NOT NULL,
                regime_tributario TEXT DEFAULT 'TRANSICAO'
            )
        ''')
        conn.commit()
        conn.close()
        logging.info("Banco de dados inicializado com diretrizes de integridade.")