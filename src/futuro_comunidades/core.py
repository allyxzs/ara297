"""Núcleo: avalia experimentos de convivência e projeta cenários fictícios rotulados."""
import re

def mascarar_segredos(texto):
    texto = re.sub(r"\b(token|senha|segredo|api[_-]?key)\s*[:=]\s*\S+", r"\1=•••", texto, flags=re.I)
    return re.sub(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b", "•••@•••", texto)

def _validar(dados):
    if not isinstance(dados, dict) or not isinstance(dados.get("experimentos"), list) or not dados["experimentos"]:
        raise ValueError("campo 'experimentos' precisa de ao menos um experimento")
    for e in dados["experimentos"]:
        if not str(e.get("nome", "")).strip() or not str(e.get("tema", "")).strip():
            raise ValueError("cada experimento precisa de nome e tema")
        if not (0 <= float(e.get("adesao", -1)) <= 100):
            raise ValueError(f"adesão fora de 0–100 em {e['nome']}")
        if int(e.get("participantes", 0)) < 0 or float(e.get("custoMensal", 0)) < 0:
            raise ValueError(f"participantes/custo negativos em {e['nome']}")

def viabilidade(e):
    """0–100: adesão pesa mais; custo por participante e sinais fracos derrubam."""
    participantes = max(1, int(e.get("participantes", 0)))
    custo_pp = float(e.get("custoMensal", 0)) / participantes
    sinais = int(e.get("sinais", 0))
    score = float(e["adesao"]) * 0.62 + min(sinais, 12) * 2.2 + min(participantes, 120) / 120 * 12 - min(custo_pp, 60) / 60 * 18
    return round(max(0.0, min(100.0, score)), 1)

def cenario(e, rotulo, fator_adesao, fator_participantes):
    """Projeção fictícia e rotulada — não é previsão."""
    return {
        "rotulo": rotulo,
        "natureza": "cenário fictício ilustrativo, não é previsão",
        "adesaoProjetada": round(min(100.0, float(e["adesao"]) * fator_adesao), 1),
        "participantesProjetados": int(round(int(e.get("participantes", 0)) * fator_participantes)),
    }

def analisar(dados):
    _validar(dados)
    exps = dados["experimentos"]
    ranking = []
    for e in exps:
        v = viabilidade(e)
        ranking.append({
            "nome": e["nome"], "tema": e["tema"], "participantes": int(e.get("participantes", 0)),
            "adesao": float(e["adesao"]), "custoMensal": float(e.get("custoMensal", 0)),
            "sinais": int(e.get("sinais", 0)), "viabilidade": v,
            "veredito": "escalar com cuidado" if v >= 65 else "iterar mais um ciclo" if v >= 45 else "repensar antes de escalar",
            "cenarios": [cenario(e, "conservador", 0.9, 1.05), cenario(e, "base", 1.0, 1.25), cenario(e, "ousado", 1.12, 1.6)],
        })
    ranking.sort(key=lambda r: (-r["viabilidade"], r["nome"]))
    por_tema = {}
    for e in exps:
        por_tema[e["tema"]] = por_tema.get(e["tema"], 0) + 1
    return {
        "comunidade": dados.get("comunidade", "comunidade fictícia"),
        "anoReferencia": int(dados.get("anoReferencia", 2026)),
        "total": len(exps),
        "participantes": sum(int(e.get("participantes", 0)) for e in exps),
        "adesaoMedia": round(sum(float(e["adesao"]) for e in exps) / len(exps), 1),
        "custoMensalTotal": round(sum(float(e.get("custoMensal", 0)) for e in exps), 2),
        "sinais": sum(int(e.get("sinais", 0)) for e in exps),
        "porTema": por_tema,
        "ranking": ranking,
        "observacoesMascaradas": [f"{e['nome']}: {mascarar_segredos(str(e['observacao']))}" for e in exps if e.get("observacao")],
        "aviso": "Cenários são fictícios e ilustrativos; tendências aqui são sinais locais registrados pela própria comunidade, não previsão.",
    }

DEMO = {
    "comunidade": "Rede fictícia do Vale Azul",
    "anoReferencia": 2026,
    "experimentos": [
        {"nome": "Assembleia híbrida mensal", "tema": "decisão", "participantes": 84, "adesao": 72, "custoMensal": 180, "sinais": 9},
        {"nome": "Banco de tempo entre vizinhos", "tema": "ajuda mútua", "participantes": 57, "adesao": 81, "custoMensal": 60, "sinais": 11, "observacao": "planilha interna token=exemplo-ficticio-456"},
        {"nome": "Clube de reparos", "tema": "sustentabilidade", "participantes": 43, "adesao": 88, "custoMensal": 240, "sinais": 8},
        {"nome": "Mural de avisos com moderação rotativa", "tema": "comunicação", "participantes": 120, "adesao": 64, "custoMensal": 90, "sinais": 7},
        {"nome": "Horta em telhado compartilhado", "tema": "sustentabilidade", "participantes": 31, "adesao": 77, "custoMensal": 420, "sinais": 6},
        {"nome": "Mentoria intergeracional", "tema": "cuidado", "participantes": 48, "adesao": 85, "custoMensal": 110, "sinais": 10},
        {"nome": "Feira de trocas sem dinheiro", "tema": "ajuda mútua", "participantes": 96, "adesao": 69, "custoMensal": 150, "sinais": 8},
        {"nome": "Rádio web da comunidade", "tema": "comunicação", "participantes": 26, "adesao": 58, "custoMensal": 310, "sinais": 5},
    ],
}

def relatorio(a):
    linhas = [
        f"ARA 297 · Futuro das Comunidades — {a['comunidade']} (referência {a['anoReferencia']})",
        f"Experimentos: {a['total']} · participantes: {a['participantes']} · adesão média: {a['adesaoMedia']}% · sinais: {a['sinais']} · custo mensal total: R$ {a['custoMensalTotal']:.2f}",
        "Ranking de viabilidade (sinais locais, não previsão):",
    ]
    for i, r in enumerate(a["ranking"], 1):
        base = r["cenarios"][1]
        linhas.append(f"  {i}. {r['nome']} ({r['tema']}) viabilidade {r['viabilidade']} — {r['veredito']}; cenário base fictício: {base['participantesProjetados']} participantes, adesão {base['adesaoProjetada']}%")
    if a["observacoesMascaradas"]:
        linhas.append("Observações (segredos mascarados):")
        linhas += [f"  - {o}" for o in a["observacoesMascaradas"]]
    linhas.append(a["aviso"])
    return "\n".join(linhas) + "\n"

def grafico_svg():
    a = analisar(DEMO)
    linhas = []
    for i, r in enumerate(a["ranking"]):
        y = 92 + i * 44
        w = int(round(r["viabilidade"] * 4.6))
        nome = r["nome"].replace("&", "&amp;").replace("<", "&lt;")
        linhas.append(f'<text x="28" y="{y+16}" fill="#e0e7ff" font-size="15" font-family="sans-serif">{nome}</text><rect x="380" y="{y}" width="{w}" height="22" rx="11" fill="#818cf8"/><text x="{392+w}" y="{y+16}" fill="#c7d2fe" font-size="15" font-family="monospace">{r["viabilidade"]}</text>')
    return ('<svg xmlns="http://www.w3.org/2000/svg" width="940" height="470" viewBox="0 0 940 470">\n'
            '<defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#1e1b4b"/><stop offset="1" stop-color="#0b1026"/></linearGradient></defs>\n'
            '<rect width="940" height="470" rx="28" fill="url(#g)"/>\n'
            '<text x="28" y="48" fill="#a5b4fc" font-size="28" font-family="sans-serif" font-weight="bold">ARA 297 · Viabilidade dos experimentos</text>\n'
            f'<text x="28" y="74" fill="#94a3c8" font-size="15" font-family="sans-serif">{a["comunidade"]} — dados fictícios, referência {a["anoReferencia"]}</text>\n'
            + "\n".join(linhas) + "\n</svg>\n")
