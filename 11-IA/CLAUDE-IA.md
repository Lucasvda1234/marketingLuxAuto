---
titulo: IA — Índice
aliases: [CLAUDE-IA, IA]
tipo: guia
icp: todos
status: ativo
atualizado: 2026-07-16
---

# 11-IA

## Arquivos desta pasta

| Arquivo                        | Assunto                                                                                                     | Aplica-se a                       |
| ------------------------------ | ----------------------------------------------------------------------------------------------------------- | --------------------------------- |
| [[01-Diretrizes-para-Agentes]] | Regras-mãe para toda IA (identificação, coleta, fluxo de decisão, LGPD, escalonamento, loop de aprendizado) | TODOS os agentes, todos os canais |
| [[02-Regras-WhatsApp]]         | Canal principal — SLA 1min, ≤ 80 palavras, sem áudio de IA, reengajamento                                   | Agente WhatsApp                   |
| [[03-Regras-Chat-Site]]        | SLA 30s, coleta de contexto de página, conversão para WhatsApp                                              | Chatbot do site                   |
| [[04-Regras-Instagram]]        | Direct + Comentário público — regras distintas por sub-canal                                                | Agente Instagram                  |
| [[05-Regras-Email]]            | Assunto + pré-header + opt-out obrigatório, janelas de envio                                                | Régua de e-mail                   |
| [[06-Regras-Integracao]]       | Como os canais conversam entre si (CRM unificado, handoff, opt-out multicanal)                              | Integração geral                  |

## Ordem de leitura para um agente novo

1. [[01-Diretrizes-para-Agentes]] (obrigatório antes de tudo)
2. Arquivo do canal em que vai operar (02 a 05)
3. [[06-Regras-Integracao]] se atuar em mais de um canal
4. [[CLAUDE-Regras]] para tom de voz geral
5. [[CLAUDE-Fontes]] · [[Base de Conhecimento - LuxAuto - Hablla (1)]] — base de treinamento do agente atual



## Conexões com o resto da base

Todo agente de IA da Lux Auto opera dentro de um sistema — as regras deste
canal só fazem sentido junto com estas outras pastas:

- [[CLAUDE]] — regras nº 1, fatos permitidos, formato de entrega padrão
- [[CLAUDE-Regras]] — tom de voz, terminologia, o que nunca fazer
- [[CLAUDE-ICP]] — os 3 perfis (agente identifica ICP em toda conversa)
- [[CLAUDE-Dores]] — dores por ICP (agente mapeia Dx internamente)
- [[CLAUDE-Objecoes]] — respostas prontas por ICP (agente cataloga objeção nova)
- [[CLAUDE-JTBD]] — o job por trás da dor
- [[CLAUDE-Copywriting]] — provas oficiais que sustentam qualquer afirmação
- [[CLAUDE-Playbooks]] — 03-Playbook-Demonstracao e 05-Playbook-CS-Farmer
  usam handoff da IA
- [[CLAUDE-Prompts]] — 06-Resposta-a-Objecao é o método que o agente segue
- [[CLAUDE-Fontes]] — [[Base de Conhecimento - LuxAuto - Hablla (1)]] é a
  base de treinamento do agente atual

<!-- FONTE-INJECT-START -->

> **Fonte oficial:** [[Base de Conhecimento - LuxAuto - Hablla (1)]] — treinamento do agente atual — ver [[CLAUDE-Fontes]]

<!-- FONTE-INJECT-END -->

Como agentes de IA (Claude Code, Sonnet, agentes de atendimento como Hablla) devem usar esta base.

| Arquivo | Conteúdo |
|---|---|
| `01-Diretrizes-para-Agentes.md` | Regras de comportamento, fluxo de decisão e limites |

## Arquivos a criar

- `02-Agente-Atendimento.md` — instruções específicas do agente de atendimento/comercial (WhatsApp), com fluxos por ICP
- `03-Agente-Conteudo.md` — instruções do agente produtor de conteúdo (pode consolidar os prompts de `../14-Prompts/`)

Relacionados: `../CLAUDE.md` (regras-mãe), `../_fontes/Base de Conhecimento - LuxAuto - Hablla (1).docx` (base do agente de atendimento atual).
