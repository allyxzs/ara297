<p align="center"><img src="assets/demo.gif" alt="ARA 297 em ação" width="860"></p>
<p align="center"><img src="assets/logo.svg" alt="Logo ARA 297" width="120"></p>

# ARA 297 · Futuro das Comunidades

**Experimentos de convivência, sinais locais e cenários honestos.**

Agente local e privado da família ARA 2xx (Comunicação & Comunidades) para tendências e experimentos de convivência: registra experimentos da comunidade (tema, participantes, adesão, custo, sinais observados), calcula uma viabilidade determinística, sugere escalar/iterar/repensar e projeta três cenários — conservador, base e ousado — sempre rotulados como fictícios. Tudo roda só na sua máquina, sem rede externa. Dados da demonstração são fictícios (Rede fictícia do Vale Azul).

<p align="center"><img src="assets/print.png" alt="Print da interface índigo gradiente do ARA 297" width="860"></p>

## O que faz

- Ranking de experimentos por viabilidade (adesão, sinais, escala e custo por participante).
- Cenários fictícios rotulados por experimento — ilustração para conversa, nunca previsão.
- Observações com segredos e e-mails mascarados na saída.
- Interface web em índigo gradiente com vidro fosco e números grandes, só em `127.0.0.1:2970`.

## Demonstração (saída real)

```text
$ ./bin/ara297 demo
ARA 297 · Futuro das Comunidades — Rede fictícia do Vale Azul (referência 2026)
Experimentos: 8 · participantes: 505 · adesão média: 74.2% · sinais: 64 · custo mensal total: R$ 1560.00
Ranking de viabilidade (sinais locais, não previsão):
  1. Banco de tempo entre vizinhos (ajuda mútua) viabilidade 79.8 — escalar com cuidado; cenário base fictício: 71 participantes, adesão 81.0%
  2. Mentoria intergeracional (cuidado) viabilidade 78.8 — escalar com cuidado; cenário base fictício: 60 participantes, adesão 85.0%
  3. Clube de reparos (sustentabilidade) viabilidade 74.8 — escalar com cuidado; cenário base fictício: 54 participantes, adesão 88.0%
  4. Assembleia híbrida mensal (decisão) viabilidade 72.2 — escalar com cuidado; cenário base fictício: 105 participantes, adesão 72.0%
  5. Feira de trocas sem dinheiro (ajuda mútua) viabilidade 69.5 — escalar com cuidado; cenário base fictício: 120 participantes, adesão 69.0%
  6. Mural de avisos com moderação rotativa (comunicação) viabilidade 66.9 — escalar com cuidado; cenário base fictício: 150 participantes, adesão 64.0%
  7. Horta em telhado compartilhado (sustentabilidade) viabilidade 60.0 — iterar mais um ciclo; cenário base fictício: 39 participantes, adesão 77.0%
  8. Rádio web da comunidade (comunicação) viabilidade 46.0 — iterar mais um ciclo; cenário base fictício: 32 participantes, adesão 58.0%
Observações (segredos mascarados):
  - Banco de tempo entre vizinhos: planilha interna token=•••
Cenários são fictícios e ilustrativos; tendências aqui são sinais locais registrados pela própria comunidade, não previsão.
```

<p align="center"><img src="assets/grafico.svg" alt="Gráfico de viabilidade dos experimentos" width="860"></p>

## Como rodar

Requer Python 3.10+, só biblioteca padrão, zero dependências.

```sh
./bin/ara297 demo
./bin/ara297 analisar exemplo/experimentos.json
./bin/ara297 grafico assets/grafico.svg
./bin/ara297 serve   # http://127.0.0.1:2970
make check
```

## API JSON

- `GET /api/health` → `{"ok":true,"agente":"ara297","porta":2970}`
- `GET /api/demo` → análise da rede fictícia
- `POST /api/analisar` → corpo no formato de `exemplo/experimentos.json`

## Testes

`python3 -m unittest discover -s tests -v` cobre núcleo, cenários rotulados, mascaramento, gráfico determinístico e servidor.

## Privacidade e ressalva

Nada sai da máquina. Tendências aqui são apenas os sinais que a própria comunidade registrou; os cenários são fictícios e não devem ser lidos como previsão ou recomendação de investimento.

## Licença

MIT © 2026 allyxzs — veja [LICENSE](LICENSE).
