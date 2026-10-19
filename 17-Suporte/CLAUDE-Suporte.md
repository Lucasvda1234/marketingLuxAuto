---
titulo: Suporte — Índice
aliases: [CLAUDE-Suporte, Suporte]
tipo: guia
icp: todos
status: ativo
atualizado: 2026-10-19
---

# 17-Suporte

Setor de **atendimento a cliente ativo**. Aqui vive o jeito pró-ativo de fazer
suporte: diagnosticar pelo cliente, explicar em linguagem de oficina, entregar a
resposta pronta e antecipar o próximo problema. Hoje cobre o suporte **fiscal**
(a dúvida mais frequente: CFOP, CSOSN/CST, ANP); novos temas de suporte entram
aqui com o mesmo padrão.

| Arquivo | O que é | Quando usar |
|---|---|---|
| [[01-Fluxo-Suporte-Proativo]] | Playbook das 7 etapas, regras, escalada e checklist | Todo atendimento |
| [[02-Fiscal-CFOP-CSOSN-CST]] | Mapa CFOP × CSOSN (Simples) / CST (Presumido-Real) para 5102, 5405, 6404, 5656, 6656 | Decidir o código do caso |
| [[03-Fiscal-Tabela-ANP-Lubrificantes]] | Códigos ANP de lubrificantes e graxas | CFOP 5656/6656 — enviar ao cliente |
| [[04-Modelos-WhatsApp-Suporte]] | Mensagens prontas (≤ 80 palavras) por etapa | Responder no WhatsApp |
| `skills/lux-auto-suporte-proativo/` | Skill que conduz o fluxo (lê os 4 arquivos acima) | Claude/Cowork atendendo suporte |

## Como a skill se liga aos documentos

Os `.md` desta pasta são a **fonte da verdade**. A skill
`skills/lux-auto-suporte-proativo/SKILL.md` só orquestra; o
`scripts/sync-skills.ps1` espelha a skill no Cowork e copia os arquivos `01` a
`04` para o `references/` dela. **Nunca edite o espelho** — edite aqui, commit e
push.

## Regras do setor

1. Nunca inventar código fiscal, prazo ou tela do sistema — `[CONFIRMAR]`.
2. Não somos contador; o contador do cliente valida.
3. Canal WhatsApp: [[02-Regras-WhatsApp]]. Identificação da IA e escalada:
   [[01-Diretrizes-para-Agentes]].
4. Alterou o processo na prática? Atualiza o documento na mesma semana.
5. Dúvida que se repete ≥ 3x/semana vira ajuste no produto e pauta de conteúdo
   ([[17-Documentos-Fiscais]]).

## Pendências abertas

- `[CONFIRMAR]` versão vigente da tabela ANP (arquivo `03`) contra o Portal
  Nacional da NF-e.
- `[CONFIRMAR]` caminho exato de menu no Lux Auto para ajustar tributação do
  produto (etapa 5 do fluxo).
- `[CONFIRMAR]` com contador/fiscal: DIFAL em vendas interestaduais, CST de
  PIS/COFINS para lubrificantes, enquadramento de fluido de freio/aditivos.
- `[CONFIRMAR]` prazo de resposta do fiscal ao escalar.
