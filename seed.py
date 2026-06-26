"""
Importação inicial dos colaboradores do arquivo Excel da Intercorrência
"""

import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from database.db import get_conn, init_db
from datetime import datetime
import pandas as pd


COLABORADORES_INICIAIS = [
    {"nome": "ALCIMEIRE GLORIA DA CONCEICAO CIPRIANO", "data_admissao": "2021-01-19", "funcao": "Técnico de Enfermagem", "atuacao": "Interno", "turno": "Diurno", "lotacao": "Barra", "paridade": "Ímpar", "status": "Ativo"},
    {"nome": "ALINE LACERDA DA SILVA DOS SANTOS", "data_admissao": "2018-10-15", "funcao": "Técnico de Enfermagem", "atuacao": "Interno", "turno": "Noturno", "lotacao": "Barra", "paridade": "Ímpar", "status": "Ativo"},
    {"nome": "AURIMAR DA CRUZ ALVES", "data_admissao": "2022-04-25", "funcao": "Enfermeiro da Intercorrência", "atuacao": "Interno", "turno": "Diurno", "lotacao": "Barra", "paridade": "—", "status": "Férias"},
    {"nome": "CARLOS HENRIQUE RODRIGUES DE OLIVEIRA", "data_admissao": "2026-06-01", "funcao": "Enfermeiro de Rota", "atuacao": "Externo", "turno": "Diurno", "lotacao": "São Cristóvão", "paridade": "Par", "status": "Ativo"},
    {"nome": "CHRISTINE DA COSTA SOARES", "data_admissao": "2022-11-09", "funcao": "Enfermeiro da Intercorrência", "atuacao": "ATB", "turno": "Diurno", "lotacao": "Barra", "paridade": "—", "status": "Ativo"},
    {"nome": "FELIPE RODRIGUES DA SILVA", "data_admissao": "2024-03-20", "funcao": "Enfermeiro de Rota", "atuacao": "Externo", "turno": "Noturno", "lotacao": "Barra", "paridade": "Ímpar", "status": "Ativo"},
    {"nome": "JOANA DARC RAMOS FERNANDES", "data_admissao": "2022-02-03", "funcao": "Técnico de Enfermagem", "atuacao": "Interno", "turno": "Noturno", "lotacao": "Barra", "paridade": "Ímpar", "status": "Ativo"},
    {"nome": "JONATHAS ALVES BOMFIM", "data_admissao": "2025-01-15", "funcao": "Enfermeiro de Rota", "atuacao": "Externo", "turno": "Noturno", "lotacao": "Barra", "paridade": "Par", "status": "Ativo"},
    {"nome": "JULIANA MARINHO FERREIRA DA SILVA", "data_admissao": "2023-04-17", "funcao": "Enfermeiro de Rota", "atuacao": "Externo", "turno": "Diurno", "lotacao": "São Cristóvão", "paridade": "Par", "status": "Ativo"},
    {"nome": "KEZIA CRISTINA PACHECO SANT'ANNA PINTO", "data_admissao": "2024-11-05", "funcao": "Enfermeiro de Rota", "atuacao": "Externo", "turno": "Diurno", "lotacao": "São Cristóvão", "paridade": "Par", "status": "Licença", "observacoes": "Aguardando início licença maternidade"},
    {"nome": "LILIAN THOMAZINHO DE LACERDA", "data_admissao": "2024-01-18", "funcao": "Enfermeiro de Rota", "atuacao": "Externo", "turno": "Diurno", "lotacao": "São Cristóvão", "paridade": "Ímpar", "status": "Ativo"},
    {"nome": "LILIANE APARECIDA DA SILVA DOS SANTOS", "data_admissao": "2026-03-09", "funcao": "Técnico de Enfermagem", "atuacao": "Interno", "turno": "Diurno", "lotacao": "Barra", "paridade": "Ímpar", "status": "Ativo"},
    {"nome": "LORRANA CRISTINA NUNES AMARAL", "data_admissao": "2021-04-20", "funcao": "Técnico de Enfermagem", "atuacao": "Interno", "turno": "Noturno", "lotacao": "Barra", "paridade": "Par", "status": "Ativo"},
    {"nome": "MONIQUE DA SILVA MONTEIRO", "data_admissao": "2026-04-07", "funcao": "Técnico de Enfermagem", "atuacao": "Interno", "turno": "Diurno", "lotacao": "Barra", "paridade": "Ímpar", "status": "Ativo"},
    {"nome": "PATRICIA CRISTINA DA SILVA ALVES NEVES", "data_admissao": "2022-04-13", "funcao": "Enfermeiro de Rota", "atuacao": "Externo", "turno": "Diurno", "lotacao": "São Cristóvão", "paridade": "Ímpar", "status": "Ativo"},
    {"nome": "RAYANE CRISTINA CARVALHO FERREIRA", "data_admissao": "2026-02-02", "funcao": "Técnico de Enfermagem", "atuacao": "Interno", "turno": "Diurno", "lotacao": "Barra", "paridade": "Par", "status": "Ativo", "observacoes": "Atestado 10/06/2026 - banco horas compensação"},
    {"nome": "REBECA LUCIA ALVES DOS SANTOS", "data_admissao": "2023-08-01", "funcao": "Técnico de Enfermagem", "atuacao": "Interno", "turno": "Diurno", "lotacao": "Barra", "paridade": "Par", "status": "Ativo"},
    {"nome": "REJANE CLACINO DE OLIVEIRA", "data_admissao": "2022-11-03", "funcao": "Enfermeiro de Rota", "atuacao": "Externo", "turno": "Diurno", "lotacao": "São Cristóvão", "paridade": "Ímpar", "status": "Ativo"},
    {"nome": "RENATA SILVA DA CRUZ", "data_admissao": "2018-10-15", "funcao": "Técnico de Enfermagem", "atuacao": "Interno", "turno": "Noturno", "lotacao": "Barra", "paridade": "Par", "status": "Ativo"},
    {"nome": "RENATA VIEIRA DE SA ROCHA", "data_admissao": "2025-06-11", "funcao": "Enfermeiro da Intercorrência", "atuacao": "Interno", "turno": "Diurno", "lotacao": "Barra", "paridade": "Par", "status": "Ativo"},
    {"nome": "RITA DE CASSIA TORRES COUTINHO", "data_admissao": "2022-02-03", "funcao": "Enfermeiro da Intercorrência", "atuacao": "Interno", "turno": "Diurno", "lotacao": "Barra", "paridade": "—", "status": "Afastado", "observacoes": "Afastamento INSS"},
    {"nome": "ROSICLEIA DE OLIVEIRA NASCIMENTO", "data_admissao": "2025-08-27", "funcao": "Enfermeiro", "atuacao": "Interno", "turno": "Diurno", "lotacao": "Barra", "paridade": "Ímpar", "status": "Ativo"},
    {"nome": "SABRINA GOMES MOREIRA ARAUJO", "data_admissao": "2023-01-03", "funcao": "Técnico de Enfermagem", "atuacao": "Interno", "turno": "Diurno", "lotacao": "Barra", "paridade": "Par", "status": "Ativo"},
    {"nome": "THAIS ARAUJO ROQUE DA SILVA TAVARES", "data_admissao": "2026-02-02", "funcao": "Técnico de Enfermagem", "atuacao": "Interno", "turno": "Diurno", "lotacao": "Barra", "paridade": "Ímpar", "status": "Ativo"},
    {"nome": "THAYNA MENANE FREIRE DE MATTOS", "data_admissao": "2024-10-08", "funcao": "Enfermeiro da Intercorrência", "atuacao": "ATB", "turno": "Diurno", "lotacao": "Barra", "paridade": "—", "status": "Férias", "observacoes": "Férias 25/05 a 08/06"},
]


def seed_colaboradores():
    conn = get_conn()
    count = conn.execute("SELECT COUNT(*) FROM colaboradores").fetchone()[0]
    if count > 0:
        conn.close()
        return

    for c in COLABORADORES_INICIAIS:
        conn.execute("""
            INSERT INTO colaboradores (nome, data_admissao, departamento, funcao, atuacao, turno, lotacao, paridade, status, observacoes)
            VALUES (?,?,?,?,?,?,?,?,?,?)
        """, (
            c["nome"], c.get("data_admissao"), "INTERCORRÊNCIA",
            c.get("funcao"), c.get("atuacao"), c.get("turno"),
            c.get("lotacao"), c.get("paridade", "—"),
            c.get("status", "Ativo"), c.get("observacoes", "")
        ))
    conn.commit()
    conn.close()
    print(f"✅ {len(COLABORADORES_INICIAIS)} colaboradores importados.")


if __name__ == "__main__":
    init_db()
    seed_colaboradores()
    print("Banco de dados inicializado com sucesso!")
