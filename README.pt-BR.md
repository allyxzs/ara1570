<p align="center"><img src="assets/demo.gif" alt="ARA 1570 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 1570 logo" width="120"></p>

# ARA 1570 — Caderno de Direitos dos Animais

**Caderno escudo-pata para registrar, pontuar e acompanhar denúncias de proteção animal — só na sua máquina.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1570/actions/workflows/ci.yml/badge.svg)

## O que faz

O ARA 1570 registra denúncias de proteção animal (negligência, abandono, maus-tratos, fauna silvestre, animais domésticos), pontua urgência por gravidade e status, sinaliza denúncias sem evidências e monta uma lista de acompanhamento para denunciar ao órgão competente.

- Dashboard escuro premium com painel-herói próprio (Painel escudo-pata), registros clicáveis e barras de prioridade
- Interface trilíngue EN (padrão) / PT / ES com preferência salva
- CLI + API JSON local, demo determinística offline, gráfico gerado pelo próprio código

## Interface

![ARA 1570](assets/print.png)

## Gráfico gerado pelo próprio código

![chart](assets/grafico.svg)

## Como rodar

Sem dependências externas. Só biblioteca padrão. (Python)

```bash
./bin/ara1570 demo
./bin/ara1570 notebook exemplo/reports.json
./bin/ara1570 grafico assets/grafico.svg
./bin/ara1570 serve   # http://127.0.0.1:15700
make check
```

## Demo determinística

```text
ARA 1570 — Animal Rights Notebook (demo, 2026-12-18)
- Dog without water, Rua das Flores · neglect · level 5/5 · to_report · evidence 3
- Abandoned cat colony, market · abandonment · level 4/5 · reported · evidence 5
- Caged wild bird for sale · wildlife · level 4/5 · to_report · evidence 2
- Horse cart overload · cruelty · level 3/5 · reported · evidence 1
- Kennel hygiene complaint · neglect · level 3/5 · reported · evidence 0
- Stray dog sterilization drive · domestic · level 2/5 · resolved · evidence 4
6 records · readiness 42% · urgent open 3 · avg level 3.5
```

## Exemplo de entrada

Veja [`exemplo/`](exemplo/) — dados fictícios fixos (data de referência 2026-12-18), totalmente offline. Cada item: `name`, `kind`, `level` (1–5), `status`, `evidence` (nº de evidências/documentos arquivados).

## API local

| Method | Route | Description |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1570","porta":15700}` |
| GET | `/api/demo` | deterministic demo |
| POST | `/api/notebook` | analyze `{"items":[...]}` |

## Testes

```bash
make test
make check   # tests + chart byte-for-byte diff + demo + example
```

## Privacidade

Roda só em `127.0.0.1`, offline, sem telemetria, sem CDN e sem nuvem. Seus dados nunca saem da sua máquina. A interface é trilíngue (EN padrão, PT, ES) com preferência salva em `localStorage`.

## Limites honestos

Limites jurídicos honestos: este é um organizador local e guia em linguagem simples, baseado apenas nos dados que você fornece. NÃO é aconselhamento jurídico e não substitui advogado, Defensoria Pública nem órgãos oficiais. Leis, prazos e procedimentos variam por lugar e mudam com o tempo — confirme sempre em fontes oficiais e com profissionais qualificados antes de agir.

## Licença

MIT © 2026 allyxzs. See [LICENSE](LICENSE).
