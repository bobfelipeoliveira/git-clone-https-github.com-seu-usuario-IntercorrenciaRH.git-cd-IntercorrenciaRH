"""
Utilitários gerais — IntercorrênciaRH
"""

import hashlib
import pandas as pd
from datetime import datetime, date, timedelta
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from database.db import get_conn


def hash_senha(senha: str) -> str:
    return hashlib.sha256(senha.encode()).hexdigest()


def autenticar(username: str, senha: str):
    conn = get_conn()
    row = conn.execute(
        "SELECT * FROM usuarios WHERE username=? AND senha_hash=? AND ativo=1",
        (username, hash_senha(senha))
    ).fetchone()
    conn.close()
    return dict(row) if row else None


def get_colaboradores_df() -> pd.DataFrame:
    conn = get_conn()
    df = pd.read_sql("SELECT * FROM colaboradores ORDER BY nome", conn)
    conn.close()
    return df


def get_colaboradores_ativos() -> list:
    conn = get_conn()
    rows = conn.execute(
        "SELECT * FROM colaboradores WHERE status != 'Desligado' ORDER BY nome"
    ).fetchall()
    conn.close()
    return [dict(r) for r in rows]


def get_colaborador_por_id(cid: int) -> dict:
    conn = get_conn()
    row = conn.execute("SELECT * FROM colaboradores WHERE id=?", (cid,)).fetchone()
    conn.close()
    return dict(row) if row else {}


def calcular_tempo_empresa(data_admissao: str) -> str:
    if not data_admissao:
        return "—"
    try:
        adm = datetime.strptime(str(data_admissao)[:10], "%Y-%m-%d").date()
        delta = date.today() - adm
        anos = delta.days // 365
        meses = (delta.days % 365) // 30
        if anos > 0:
            return f"{anos} ano{'s' if anos > 1 else ''} e {meses} mês{'es' if meses > 1 else ''}"
        return f"{meses} mês{'es' if meses > 1 else ''}"
    except:
        return "—"


def get_stats_colaborador(cid: int) -> dict:
    conn = get_conn()
    hoje = date.today()
    mes_ini = hoje.replace(day=1).strftime("%Y-%m-%d")
    mes_fim = hoje.strftime("%Y-%m-%d")

    faltas = conn.execute(
        "SELECT COUNT(*) FROM faltas WHERE colaborador_id=? AND data >= ?",
        (cid, mes_ini)
    ).fetchone()[0]

    coberturas_feitas = conn.execute(
        "SELECT COUNT(*), COALESCE(SUM(horas),0) FROM coberturas WHERE cobriu_id=? AND data >= ?",
        (cid, mes_ini)
    ).fetchone()

    coberturas_recebidas = conn.execute(
        "SELECT COUNT(*) FROM coberturas WHERE coberto_id=? AND data >= ?",
        (cid, mes_ini)
    ).fetchone()[0]

    trocas = conn.execute(
        "SELECT COUNT(*) FROM trocas WHERE (colaborador_a_id=? OR colaborador_b_id=?) AND data_troca >= ?",
        (cid, cid, mes_ini)
    ).fetchone()[0]

    he = conn.execute(
        "SELECT COALESCE(SUM(horas),0) FROM horas_extras WHERE colaborador_id=? AND data >= ?",
        (cid, mes_ini)
    ).fetchone()[0]

    bh = conn.execute(
        "SELECT banco_horas FROM colaboradores WHERE id=?", (cid,)
    ).fetchone()

    adv = conn.execute(
        "SELECT COUNT(*) FROM advertencias WHERE colaborador_id=?", (cid,)
    ).fetchone()[0]

    conn.close()
    return {
        "faltas_mes": faltas,
        "coberturas_feitas": coberturas_feitas[0],
        "horas_cobertura": coberturas_feitas[1],
        "coberturas_recebidas": coberturas_recebidas,
        "trocas_mes": trocas,
        "horas_extras_mes": he,
        "banco_horas": bh["banco_horas"] if bh else 0.0,
        "advertencias": adv,
    }


def get_dashboard_stats() -> dict:
    conn = get_conn()
    hoje = date.today()
    mes_ini = hoje.replace(day=1).strftime("%Y-%m-%d")

    total = conn.execute("SELECT COUNT(*) FROM colaboradores WHERE status != 'Desligado'").fetchone()[0]
    ativos = conn.execute("SELECT COUNT(*) FROM colaboradores WHERE status = 'Ativo'").fetchone()[0]
    ferias = conn.execute("SELECT COUNT(*) FROM colaboradores WHERE status = 'Férias'").fetchone()[0]
    afastados = conn.execute("SELECT COUNT(*) FROM colaboradores WHERE status = 'Afastado'").fetchone()[0]
    licenca = conn.execute("SELECT COUNT(*) FROM colaboradores WHERE status = 'Licença'").fetchone()[0]
    faltas_mes = conn.execute("SELECT COUNT(*) FROM faltas WHERE data >= ?", (mes_ini,)).fetchone()[0]
    coberturas_mes = conn.execute("SELECT COUNT(*) FROM coberturas WHERE data >= ?", (mes_ini,)).fetchone()[0]
    trocas_mes = conn.execute("SELECT COUNT(*) FROM trocas WHERE data_troca >= ?", (mes_ini,)).fetchone()[0]
    he_mes = conn.execute("SELECT COALESCE(SUM(horas),0) FROM horas_extras WHERE data >= ?", (mes_ini,)).fetchone()[0]
    adv_total = conn.execute("SELECT COUNT(*) FROM advertencias").fetchone()[0]

    # Aniversariantes do mês
    mes_atual = hoje.strftime("-%m-")
    aniversariantes = conn.execute(
        "SELECT nome FROM colaboradores WHERE data_aniversario LIKE ?", (f"%{mes_atual}%",)
    ).fetchall()

    conn.close()
    return {
        "total": total,
        "ativos": ativos,
        "ferias": ferias,
        "afastados": afastados,
        "licenca": licenca,
        "faltas_mes": faltas_mes,
        "coberturas_mes": coberturas_mes,
        "trocas_mes": trocas_mes,
        "horas_extras_mes": he_mes,
        "advertencias": adv_total,
        "aniversariantes": [r[0] for r in aniversariantes],
    }


def get_historico_colaborador(cid: int) -> list:
    conn = get_conn()
    rows = conn.execute(
        "SELECT * FROM historico WHERE colaborador_id=? ORDER BY data_ocorrencia DESC, criado_em DESC LIMIT 100",
        (cid,)
    ).fetchall()
    conn.close()
    return [dict(r) for r in rows]


def nome_abreviado(nome: str) -> str:
    partes = nome.strip().split()
    if len(partes) == 0:
        return nome
    if len(partes) == 1:
        return partes[0].title()
    return f"{partes[0].title()} {partes[-1].title()}"


def get_alertas_ativos() -> list:
    conn = get_conn()
    alertas = []

    # Banco de horas > 30h
    rows = conn.execute(
        "SELECT id, nome, banco_horas FROM colaboradores WHERE banco_horas > 30 AND status='Ativo'"
    ).fetchall()
    for r in rows:
        alertas.append({
            "tipo": "banco_horas",
            "prioridade": "Alta",
            "mensagem": f"⏱️ {r['nome']} com banco de horas elevado: {r['banco_horas']:.1f}h",
            "colaborador_id": r["id"]
        })

    # Mais de 2 faltas no mês
    mes_ini = date.today().replace(day=1).strftime("%Y-%m-%d")
    rows = conn.execute("""
        SELECT c.id, c.nome, COUNT(f.id) as qtd 
        FROM colaboradores c
        JOIN faltas f ON f.colaborador_id = c.id
        WHERE f.data >= ? 
        GROUP BY c.id HAVING qtd >= 2
    """, (mes_ini,)).fetchall()
    for r in rows:
        alertas.append({
            "tipo": "faltas",
            "prioridade": "Alta" if r["qtd"] >= 3 else "Media",
            "mensagem": f"🚨 {r['nome']} com {r['qtd']} falta(s) no mês",
            "colaborador_id": r["id"]
        })

    # Afastados INSS
    rows = conn.execute(
        "SELECT id, nome FROM colaboradores WHERE status IN ('Afastado','Licença')"
    ).fetchall()
    for r in rows:
        alertas.append({
            "tipo": "afastamento",
            "prioridade": "Media",
            "mensagem": f"⚠️ {r['nome']} está afastado/em licença",
            "colaborador_id": r["id"]
        })

    conn.close()
    return alertas
