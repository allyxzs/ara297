import json
from .core import analisar, DEMO

def pagina():
    a = analisar(DEMO)
    cards = "".join(
        f'<article class="card"><span class="pill">{r["tema"]}</span><h3>{r["nome"]}</h3><div class="big">{r["viabilidade"]}</div>'
        f'<p>{r["participantes"]} participantes · adesão {r["adesao"]}% · {r["sinais"]} sinais</p><p class="v">{r["veredito"]}</p>'
        f'<p class="cen">Cenários fictícios: ' + " · ".join(f'{c["rotulo"]} {c["participantesProjetados"]} part.' for c in r["cenarios"]) + "</p></article>"
        for r in a["ranking"])
    return f"""<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>ARA 297 · Futuro das Comunidades</title><style>
*{{box-sizing:border-box}}body{{margin:0;font-family:system-ui,sans-serif;background:linear-gradient(140deg,#1e1b4b,#0b1026 55%,#312e81);color:#e0e7ff}}
main{{max-width:1120px;margin:auto;padding:36px 22px}}h1{{font-size:clamp(34px,6vw,62px);margin:8px 0;background:linear-gradient(90deg,#a5b4fc,#e879f9);-webkit-background-clip:text;background-clip:text;color:transparent}}
.sub{{color:#aab6e8}}.nums,.grid{{display:grid;gap:14px}}.nums{{grid-template-columns:repeat(auto-fit,minmax(170px,1fr));margin:24px 0}}
.grid{{grid-template-columns:repeat(auto-fit,minmax(250px,1fr))}}
.num,.card{{background:rgba(67,56,202,.22);border:1px solid rgba(165,180,252,.35);border-radius:24px;padding:18px;backdrop-filter:blur(10px)}}
.num b{{display:block;font-size:46px;color:#a5b4fc}}.big{{font-size:44px;color:#c7d2fe;font-weight:800}}
.pill{{display:inline-block;padding:4px 12px;border-radius:999px;background:rgba(129,140,248,.25);color:#c7d2fe;font-size:12px}}
.v{{color:#e879f9;font-weight:700}}.cen{{color:#aab6e8;font-size:13px}}
textarea{{width:100%;min-height:130px;border-radius:16px;background:#141038;color:#e0e7ff;border:1px solid #4338ca;padding:12px}}
button{{background:linear-gradient(90deg,#6366f1,#a855f7);color:#fff;border:0;border-radius:999px;padding:12px 22px;font-weight:700;cursor:pointer}}
pre{{white-space:pre-wrap;color:#c7d2fe}}</style></head><body><main>
<span class="pill">ARA 297 · local e privado · 127.0.0.1:2970</span>
<h1>Futuro das Comunidades</h1><p class="sub">Tendências e experimentos de convivência da {a['comunidade']} (dados fictícios). Cenários são fictícios e rotulados — não são previsão.</p>
<section class="nums"><div class="num"><b>{a['total']}</b>experimentos</div><div class="num"><b>{a['participantes']}</b>participantes</div><div class="num"><b>{a['adesaoMedia']}%</b>adesão média</div><div class="num"><b>{a['sinais']}</b>sinais registrados</div></section>
<section class="grid">{cards}</section>
<h2>Analisar seus experimentos</h2><p class="sub">Cole um JSON no formato do exemplo. Nada sai desta máquina; segredos são mascarados.</p>
<textarea id="entrada">{json.dumps(DEMO, ensure_ascii=False, indent=2)}</textarea><p><button id="btn">Analisar</button></p><pre id="saida"></pre>
<script>document.getElementById('btn').onclick=async()=>{{const r=await fetch('/api/analisar',{{method:'POST',headers:{{'content-type':'application/json'}},body:document.getElementById('entrada').value}});document.getElementById('saida').textContent=JSON.stringify(await r.json(),null,2)}};</script>
</main></body></html>"""
