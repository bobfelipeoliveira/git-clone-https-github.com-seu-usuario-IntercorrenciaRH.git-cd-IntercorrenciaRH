"""
Módulo de banco de dados SQLite — IntercorrênciaRH
Solar Cuidados · Gestão Operacional
"""

import sqlite3
import os
from datetime import datetime, date

DB_PATH = os.path.join(os.path.dirname(__file__), "intercorrencia.db")


def get_conn():
    conn = sqlite3.connect(DB_PATH, check_same_thread=False)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA journal_mode=WAL")
    conn.execute("PRAGMA foreign_keys=ON")
    return conn


def init_db():
    conn = get_conn()
    c = conn.cursor()

    # ─── USUÁRIOS ───────────────────────────────────────────────────────────────
    c.execute("""
    CREATE TABLE IF NOT EXISTS usuarios (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE NOT NULL,
        senha_hash TEXT NOT NULL,
        nome TEXT NOT NULL,
        perfil TEXT NOT NULL DEFAULT 'visualizador',
        ativo INTEGER DEFAULT 1,
        criado_em TEXT DEFAULT (datetime('now','localtime'))
    )""")

    # ─── COLABORADORES ──────────────────────────────────────────────────────────
    c.execute("""
    CREATE TABLE IF NOT EXISTS colaboradores (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nome TEXT NOT NULL,
        foto_path TEXT,
        data_admissao TEXT,
        departamento TEXT DEFAULT 'INTERCORRÊNCIA',
        funcao TEXT,
        atuacao TEXT,
        turno TEXT,
        lotacao TEXT,
        paridade TEXT,
        escala TEXT DEFAULT '12x36',
        telefone TEXT,
        whatsapp TEXT,
        email TEXT,
        status TEXT DEFAULT 'Ativo',
        data_aniversario TEXT,
        gestor TEXT,
        observacoes TEXT,
        mes_ferias_1 TEXT,
        mes_ferias_2 TEXT,
        mes_ferias_3 TEXT,
        banco_horas REAL DEFAULT 0.0,
        criado_em TEXT DEFAULT (datetime('now','localtime')),
        atualizado_em TEXT DEFAULT (datetime('now','localtime'))
    )""")

    # ─── FALTAS ─────────────────────────────────────────────────────────────────
    c.execute("""
    CREATE TABLE IF NOT EXISTS faltas (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        colaborador_id INTEGER NOT NULL,
        data TEXT NOT NULL,
        tipo TEXT NOT NULL,
        horas REAL DEFAULT 12.0,
        justificativa TEXT,
        atestado_path TEXT,
        registrado_por TEXT,
        aprovado_por TEXT,
        observacoes TEXT,
        criado_em TEXT DEFAULT (datetime('now','localtime')),
        FOREIGN KEY(colaborador_id) REFERENCES colaboradores(id)
    )""")

    # ─── TROCAS ─────────────────────────────────────────────────────────────────
    c.execute("""
    CREATE TABLE IF NOT EXISTS trocas (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        colaborador_a_id INTEGER NOT NULL,
        colaborador_b_id INTEGER NOT NULL,
        data_troca TEXT NOT NULL,
        data_plantao_a TEXT,
        data_plantao_b TEXT,
        motivo TEXT,
        solicitado_por INTEGER,
        aprovado_por TEXT,
        status TEXT DEFAULT 'Pendente',
        observacoes TEXT,
        criado_em TEXT DEFAULT (datetime('now','localtime')),
        FOREIGN KEY(colaborador_a_id) REFERENCES colaboradores(id),
        FOREIGN KEY(colaborador_b_id) REFERENCES colaboradores(id)
    )""")

    # ─── COBERTURAS ─────────────────────────────────────────────────────────────
    c.execute("""
    CREATE TABLE IF NOT EXISTS coberturas (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        cobriu_id INTEGER NOT NULL,
        coberto_id INTEGER NOT NULL,
        data TEXT NOT NULL,
        horas REAL DEFAULT 12.0,
        unidade TEXT,
        motivo TEXT,
        autorizado_por TEXT,
        valor REAL DEFAULT 0.0,
        status TEXT DEFAULT 'Confirmada',
        observacoes TEXT,
        criado_em TEXT DEFAULT (datetime('now','localtime')),
        FOREIGN KEY(cobriu_id) REFERENCES colaboradores(id),
        FOREIGN KEY(coberto_id) REFERENCES colaboradores(id)
    )""")

    # ─── HORAS EXTRAS ───────────────────────────────────────────────────────────
    c.execute("""
    CREATE TABLE IF NOT EXISTS horas_extras (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        colaborador_id INTEGER NOT NULL,
        data TEXT NOT NULL,
        horas REAL NOT NULL,
        unidade TEXT,
        tipo TEXT DEFAULT 'Extra',
        aprovado_por TEXT,
        valor REAL DEFAULT 0.0,
        observacoes TEXT,
        criado_em TEXT DEFAULT (datetime('now','localtime')),
        FOREIGN KEY(colaborador_id) REFERENCES colaboradores(id)
    )""")

    # ─── BANCO DE HORAS ─────────────────────────────────────────────────────────
    c.execute("""
    CREATE TABLE IF NOT EXISTS banco_horas (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        colaborador_id INTEGER NOT NULL,
        data TEXT NOT NULL,
        tipo TEXT NOT NULL,
        horas REAL NOT NULL,
        descricao TEXT,
        saldo_atual REAL DEFAULT 0.0,
        criado_em TEXT DEFAULT (datetime('now','localtime')),
        FOREIGN KEY(colaborador_id) REFERENCES colaboradores(id)
    )""")

    # ─── FÉRIAS ─────────────────────────────────────────────────────────────────
    c.execute("""
    CREATE TABLE IF NOT EXISTS ferias (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        colaborador_id INTEGER NOT NULL,
        data_inicio TEXT NOT NULL,
        data_fim TEXT NOT NULL,
        dias INTEGER NOT NULL DEFAULT 30,
        periodo_aquisitivo_inicio TEXT,
        periodo_aquisitivo_fim TEXT,
        status TEXT DEFAULT 'Agendada',
        aprovado_por TEXT,
        observacoes TEXT,
        criado_em TEXT DEFAULT (datetime('now','localtime')),
        FOREIGN KEY(colaborador_id) REFERENCES colaboradores(id)
    )""")

    # ─── ADVERTÊNCIAS ───────────────────────────────────────────────────────────
    c.execute("""
    CREATE TABLE IF NOT EXISTS advertencias (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        colaborador_id INTEGER NOT NULL,
        data TEXT NOT NULL,
        tipo TEXT NOT NULL,
        motivo TEXT NOT NULL,
        descricao TEXT,
        aplicado_por TEXT,
        assinado INTEGER DEFAULT 0,
        observacoes TEXT,
        criado_em TEXT DEFAULT (datetime('now','localtime')),
        FOREIGN KEY(colaborador_id) REFERENCES colaboradores(id)
    )""")

    # ─── ESCALAS ────────────────────────────────────────────────────────────────
    c.execute("""
    CREATE TABLE IF NOT EXISTS escalas (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        colaborador_id INTEGER NOT NULL,
        data TEXT NOT NULL,
        turno TEXT NOT NULL,
        unidade TEXT,
        status TEXT DEFAULT 'Confirmado',
        observacoes TEXT,
        criado_em TEXT DEFAULT (datetime('now','localtime')),
        FOREIGN KEY(colaborador_id) REFERENCES colaboradores(id)
    )""")

    # ─── IMPORTAÇÕES WHATSAPP ────────────────────────────────────────────────────
    c.execute("""
    CREATE TABLE IF NOT EXISTS importacoes_whatsapp (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        texto_original TEXT NOT NULL,
        registros_criados INTEGER DEFAULT 0,
        processado_por TEXT,
        protocolo TEXT,
        status TEXT DEFAULT 'Processado',
        criado_em TEXT DEFAULT (datetime('now','localtime'))
    )""")

    # ─── TIMELINE / HISTÓRICO ────────────────────────────────────────────────────
    c.execute("""
    CREATE TABLE IF NOT EXISTS historico (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        colaborador_id INTEGER NOT NULL,
        tipo TEXT NOT NULL,
        descricao TEXT NOT NULL,
        referencia_id INTEGER,
        referencia_tabela TEXT,
        data_ocorrencia TEXT NOT NULL,
        registrado_por TEXT,
        criado_em TEXT DEFAULT (datetime('now','localtime')),
        FOREIGN KEY(colaborador_id) REFERENCES colaboradores(id)
    )""")

    # ─── ALERTAS ────────────────────────────────────────────────────────────────
    c.execute("""
    CREATE TABLE IF NOT EXISTS alertas (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        colaborador_id INTEGER,
        tipo TEXT NOT NULL,
        mensagem TEXT NOT NULL,
        prioridade TEXT DEFAULT 'Media',
        lido INTEGER DEFAULT 0,
        criado_em TEXT DEFAULT (datetime('now','localtime'))
    )""")

    conn.commit()

    # Inserir usuário admin padrão se não existir
    import hashlib
    senha_hash = hashlib.sha256("admin123".encode()).hexdigest()
    c.execute("INSERT OR IGNORE INTO usuarios (username, senha_hash, nome, perfil) VALUES (?,?,?,?)",
              ("admin", senha_hash, "Administrador", "admin"))
    c.execute("INSERT OR IGNORE INTO usuarios (username, senha_hash, nome, perfil) VALUES (?,?,?,?)",
              ("supervisor", hashlib.sha256("sup123".encode()).hexdigest(), "Supervisor", "supervisor"))
    conn.commit()
    conn.close()


def registrar_historico(colaborador_id, tipo, descricao, data_ocorrencia=None, ref_id=None, ref_tabela=None, registrado_por="Sistema"):
    conn = get_conn()
    if not data_ocorrencia:
        data_ocorrencia = datetime.now().strftime("%Y-%m-%d")
    conn.execute("""
        INSERT INTO historico (colaborador_id, tipo, descricao, referencia_id, referencia_tabela, data_ocorrencia, registrado_por)
        VALUES (?,?,?,?,?,?,?)
    """, (colaborador_id, tipo, descricao, ref_id, ref_tabela, data_ocorrencia, registrado_por))
    conn.commit()
    conn.close()


def atualizar_banco_horas(colaborador_id, horas, tipo, descricao, data=None):
    conn = get_conn()
    if not data:
        data = datetime.now().strftime("%Y-%m-%d")

    row = conn.execute("SELECT banco_horas FROM colaboradores WHERE id=?", (colaborador_id,)).fetchone()
    saldo_atual = row["banco_horas"] if row else 0.0

    if tipo in ("Entrada", "Extra", "Cobertura"):
        novo_saldo = saldo_atual + horas
    else:
        novo_saldo = saldo_atual - horas

    conn.execute("UPDATE colaboradores SET banco_horas=?, atualizado_em=datetime('now','localtime') WHERE id=?",
                 (novo_saldo, colaborador_id))
    conn.execute("""
        INSERT INTO banco_horas (colaborador_id, data, tipo, horas, descricao, saldo_atual)
        VALUES (?,?,?,?,?,?)
    """, (colaborador_id, data, tipo, horas, descricao, novo_saldo))
    conn.commit()
    conn.close()
    return novo_saldo
