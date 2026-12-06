# Agents

Esta pasta guarda as system prompts dos agentes automáticos do projeto `nap-dashboard`. Cada agente é um ficheiro `.md` (nome em minúsculas) com as instruções que definem o seu âmbito, método e formato de saída. Os relatórios gerados pelos agentes vivem em `Agents-outputs/`, não aqui.

## Conteúdo atual

- `insights.md` — analista editorial semanal do **Postos PT**. As contagens determinísticas por OPC, a evidência exaustiva e a rotatividade de OPCs são calculadas por `scripts/opc_anomalies.py` (dentro de `refresh.yml`), e o briefing multi-fonte é montado por `scripts/insights_brief.py` em `data/insights-brief.json`. Este agente lê o briefing e produz 3 a 6 destaques bilingues (PT/EN) em `Agents-outputs/insights-results.json` + `Agents-outputs/insights-results.md`, validados por `scripts/validate_insights.py` (grounding estrito contra `known_opcs` / `known_sites`).

## Convenções

- Um ficheiro `.md` por agente; o nome do ficheiro é o nome do agente.
- Frontmatter obrigatório no topo de cada agente (é o que o torna despoletável como subagente — sem isto o ficheiro é só texto):
  ```md
  ---
  description: <o que o agente faz, uma linha>
  mode: subagent
  ---
  ```
`description` tem de ser não-vazia (é o que o modelo vê ao escolher o agente); `mode` tem de ser `primary`, `subagent` ou `all` (neste projeto: `subagent`).
- A prompt deve declarar: âmbito estrito (que ficheiros pode tocar), ambiente (`venv/bin/python`, correr da raiz, não ler os XMLs de ~190 MB com `cat`/`Read`), regras de verificação por execução e o formato exato do output.
- Prosa dos relatórios em PT-PT técnico: **tensão**, nunca "voltagem" (`voltage` só para identificadores de código/colunas).

## Como executar

Com cwd na raiz do repo (`nap-dashboard/`), colar numa nova sessão:

```text
Segue estritamente a system prompt em Agents/insights.md sobre
data/insights-brief.json. Escreve Agents-outputs/insights-results.json e
corre python3 scripts/validate_insights.py para gerar
Agents-outputs/insights-results.md.
```

Pré-requisito: `data/insights-brief.json` (gerado por `scripts/opc_anomalies.py` seguido de `scripts/insights_brief.py`).

## Automático (CI)

`.github/workflows/agents.yml` corre o agente semanalmente sem intervenção: dispara quando o relatório semanal do `refresh.yml` (a corrida "Weekly report", segunda às 06:00 UTC) completa com sucesso e o seu job `publish` passou. Descarrega o artifact `nap-static` (incluindo `data/insights-brief.json`), corre `scripts/check_agents.py` e `opencode2 run` sobre `Agents/insights.md`, valida com `scripts/validate_insights.py` (grounding + renderização de `Agents-outputs/insights-results.md`) e faz auto-commit dos dois ficheiros em `Agents-outputs/` num job `publish` separado.

## Eval

`scripts/check_agents.py` valida que nenhum agente volta a ficar não-despoletável: frontmatter presente, `description` não-vazia, `mode` válido e saída `Agents-outputs/<nome>-results.md` declarada no corpo. Correr da raiz após adicionar ou editar um agente:

```bash
venv/bin/python scripts/check_agents.py
```
