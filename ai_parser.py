"""
Serviço de IA — Parser de Mensagens WhatsApp e Linguagem Natural
Usa API Anthropic para interpretar ocorrências operacionais
"""

import json
import re
from datetime import datetime


def parse_whatsapp_message(texto: str, colaboradores: list) -> dict:
    """
    Interpreta mensagem WhatsApp e retorna estrutura de ocorrência.
    Funciona com ou sem API Anthropic (fallback para regex).
    """
    try:
        import anthropic
        client = anthropic.Anthropic()
        
        nomes = [c["nome"] for c in colaboradores]
        nomes_str = "\n".join(f"- {n}" for n in nomes)
        hoje = datetime.now().strftime("%d/%m/%Y")

        prompt = f"""Você é um sistema de RH hospitalar. Analise a mensagem abaixo e extraia as informações de ocorrência operacional.

COLABORADORES CADASTRADOS:
{nomes_str}

HOJE: {hoje}

MENSAGEM:
{texto}

Retorne SOMENTE um JSON válido (sem markdown) com esta estrutura:
{{
  "tipo": "cobertura|troca|falta|hora_extra|folga|atestado|plantao_extra|banco_horas|ferias|advertencia|outro",
  "colaborador_principal": "nome exato do colaborador principal conforme lista acima ou null",
  "colaborador_secundario": "nome do segundo colaborador (em trocas/coberturas) ou null",
  "data": "DD/MM/YYYY ou null (use hoje se não informado)",
  "horas": número ou null,
  "motivo": "descrição do motivo ou null",
  "autorizado_por": "nome de quem autorizou ou null",
  "observacao": "observação adicional ou null",
  "confianca": 0.0 a 1.0,
  "resumo": "resumo em uma linha do que foi interpretado"
}}

Regras:
- Para cobertura: colaborador_principal = quem COBRIU, colaborador_secundario = quem foi COBERTO
- Para troca: ambos os colaboradores
- Para falta/atestado: colaborador_principal = quem faltou
- Para hora_extra/plantao_extra: colaborador_principal = quem trabalhou extra
- Normalize nomes para a lista de colaboradores (correspondência parcial)
- Se a data não for informada, use hoje ({hoje})"""

        response = client.messages.create(
            model="claude-sonnet-4-6",
            max_tokens=1000,
            messages=[{"role": "user", "content": prompt}]
        )
        
        raw = response.content[0].text.strip()
        # Limpar possíveis backticks
        raw = re.sub(r"```json|```", "", raw).strip()
        return json.loads(raw)

    except Exception as e:
        # Fallback: parsing por regex simples
        return _fallback_parser(texto, colaboradores)


def _fallback_parser(texto: str, colaboradores: list) -> dict:
    """Parser de fallback sem IA — usa regex e palavras-chave."""
    texto_lower = texto.lower()
    resultado = {
        "tipo": "outro",
        "colaborador_principal": None,
        "colaborador_secundario": None,
        "data": datetime.now().strftime("%d/%m/%Y"),
        "horas": None,
        "motivo": None,
        "autorizado_por": None,
        "observacao": texto,
        "confianca": 0.4,
        "resumo": "Ocorrência registrada (parsing básico)"
    }

    # Detectar tipo
    if any(p in texto_lower for p in ["cobriu", "cobertura", "cobrir", "ficou no lugar"]):
        resultado["tipo"] = "cobertura"
    elif any(p in texto_lower for p in ["trocou", "troca", "troco"]):
        resultado["tipo"] = "troca"
    elif any(p in texto_lower for p in ["faltou", "falta", "ausente", "ausência"]):
        resultado["tipo"] = "falta"
    elif any(p in texto_lower for p in ["atestado", "atestados"]):
        resultado["tipo"] = "atestado"
    elif any(p in texto_lower for p in ["hora extra", "horas extras", "extra"]):
        resultado["tipo"] = "hora_extra"
    elif any(p in texto_lower for p in ["plantão extra", "plantao extra"]):
        resultado["tipo"] = "plantao_extra"
    elif any(p in texto_lower for p in ["banco de horas", "banco horas"]):
        resultado["tipo"] = "banco_horas"
    elif any(p in texto_lower for p in ["férias", "ferias"]):
        resultado["tipo"] = "ferias"

    # Detectar horas
    match = re.search(r"(\d+)\s*h(?:oras?)?", texto_lower)
    if match:
        resultado["horas"] = float(match.group(1))

    # Detectar data
    match = re.search(r"(\d{1,2})[/\-](\d{1,2})(?:[/\-](\d{2,4}))?", texto)
    if match:
        d, m = match.group(1), match.group(2)
        y = match.group(3) or datetime.now().strftime("%Y")
        if len(y) == 2:
            y = "20" + y
        resultado["data"] = f"{d.zfill(2)}/{m.zfill(2)}/{y}"

    # Detectar colaboradores por correspondência parcial
    nomes_encontrados = []
    for c in colaboradores:
        partes = c["nome"].lower().split()
        for parte in partes:
            if len(parte) > 3 and parte in texto_lower:
                nomes_encontrados.append(c["nome"])
                break

    if nomes_encontrados:
        resultado["colaborador_principal"] = nomes_encontrados[0]
    if len(nomes_encontrados) > 1:
        resultado["colaborador_secundario"] = nomes_encontrados[1]

    if resultado["colaborador_principal"]:
        resultado["resumo"] = f"{resultado['tipo'].title()}: {resultado['colaborador_principal']}"
        resultado["confianca"] = 0.6

    return resultado


def parse_conversa_whatsapp(conversa: str, colaboradores: list) -> list:
    """
    Processa uma conversa inteira do WhatsApp e retorna lista de ocorrências.
    Divide por blocos/mensagens e processa cada uma.
    """
    try:
        import anthropic
        client = anthropic.Anthropic()
        
        nomes = [c["nome"] for c in colaboradores]
        nomes_str = "\n".join(f"- {n}" for n in nomes)
        hoje = datetime.now().strftime("%d/%m/%Y")

        prompt = f"""Você é um sistema de RH hospitalar. Analise a conversa do WhatsApp abaixo e extraia TODAS as ocorrências operacionais relevantes.

COLABORADORES CADASTRADOS:
{nomes_str}

HOJE: {hoje}

CONVERSA:
{conversa}

Retorne SOMENTE um JSON válido (sem markdown) com array de ocorrências:
[
  {{
    "tipo": "cobertura|troca|falta|hora_extra|folga|atestado|plantao_extra|banco_horas|ferias|advertencia",
    "colaborador_principal": "nome exato ou null",
    "colaborador_secundario": "nome ou null",
    "data": "DD/MM/YYYY",
    "horas": número ou null,
    "motivo": "motivo ou null",
    "autorizado_por": "quem autorizou ou null",
    "observacao": "observação ou null",
    "confianca": 0.0 a 1.0,
    "resumo": "resumo em uma linha"
  }}
]

Se não houver ocorrências relevantes, retorne array vazio []."""

        response = client.messages.create(
            model="claude-sonnet-4-6",
            max_tokens=2000,
            messages=[{"role": "user", "content": prompt}]
        )
        
        raw = response.content[0].text.strip()
        raw = re.sub(r"```json|```", "", raw).strip()
        result = json.loads(raw)
        return result if isinstance(result, list) else [result]

    except Exception as e:
        # Tentar parsear mensagem por mensagem
        linhas = conversa.strip().split("\n")
        blocos = []
        bloco_atual = []
        for linha in linhas:
            if re.match(r"\d{1,2}/\d{1,2}", linha) and bloco_atual:
                blocos.append("\n".join(bloco_atual))
                bloco_atual = [linha]
            else:
                bloco_atual.append(linha)
        if bloco_atual:
            blocos.append("\n".join(bloco_atual))

        resultados = []
        for bloco in blocos:
            if len(bloco.strip()) > 10:
                r = _fallback_parser(bloco, colaboradores)
                if r["tipo"] != "outro":
                    resultados.append(r)
        return resultados


def responder_pergunta_rh(pergunta: str, dados: dict) -> str:
    """
    Responde perguntas sobre a equipe usando IA contextual.
    """
    try:
        import anthropic
        client = anthropic.Anthropic()

        context = json.dumps(dados, ensure_ascii=False, indent=2, default=str)

        response = client.messages.create(
            model="claude-sonnet-4-6",
            max_tokens=1000,
            system="""Você é o assistente de RH da Intercorrência da Solar Cuidados.
Responda perguntas sobre a equipe de forma objetiva, profissional e em português.
Use os dados fornecidos. Se não souber, diga claramente.
Formate números e datas de forma legível.""",
            messages=[{
                "role": "user",
                "content": f"DADOS DA EQUIPE:\n{context}\n\nPERGUNTA: {pergunta}"
            }]
        )
        return response.content[0].text
    except Exception as e:
        return f"⚠️ Assistente temporariamente indisponível. ({str(e)[:80]})"
