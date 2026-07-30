---
titulo: Fontes — Índice
aliases: [CLAUDE-Fontes, Fontes]
tipo: guia
icp: todos
status: ativo
atualizado: 2026-07-16
---

# _fontes — Documentos Originais

Documentos oficiais que fundamentam a base. **Em conflito de informação, esta pasta prevalece.** Não editar; substituir apenas por versões novas oficiais.

## Arquivos-fonte (clicáveis)

- [[Workshop - Máquina de Vendas - ICP LUX AUTO posicionamento]] — Posicionamento oficial, os 3 ICPs, funil Máquina de Vendas, JTBDs (formato "Quando… quero… para que…")
- [[Workshop - Máquina de Vendas - 2026 04-07-2026]] — Matriz de segmentação com scores (ICP 1 = 18/24, ICP 2 = 17/24) + roadmap priorizado
- [[Proposta_de_Valor_Lux_Auto_1 (1)]] — Proposta de valor Oficina Mecânica, tickets por segmento (~R$ 380 / ~R$ 1.200 / R$ 129,90), pilha de provas
- [[Manual G2M & CS - LuxAuto (1)]] — Versão PDF do material de posicionamento e Go-to-Market
- [[Base de Conhecimento - LuxAuto - Hablla (1)]] — Base do agente de atendimento (módulos, mensagens-chave)

## Mapa de dependências — cada fonte alimenta quais pastas

| Fonte | Alimenta |
|---|---|
| Workshop ICP LUX AUTO posicionamento (.docx) | [[CLAUDE-ICP]] · [[CLAUDE-Dores]] · [[CLAUDE-Marketing]] · [[CLAUDE-Objecoes]] · [[CLAUDE-Copywriting]] |
| Workshop 2026 04-07-2026 (.xlsx) | [[CLAUDE-ICP]] (scores) · [[CLAUDE-Frameworks]] (matriz de priorização) · [[CLAUDE-Playbooks]] (roadmap) |
| Proposta de Valor (.xlsx) | [[CLAUDE-Dores]] · [[CLAUDE-Copywriting]] (provas oficiais) · [[CLAUDE]] (fatos permitidos) |
| Manual G2M & CS (.pdf) | [[CLAUDE-Marca]] (posicionamento) · [[CLAUDE-Playbooks]] (05-CS-Farmer) |
| Base de Conhecimento Hablla (.docx) | [[CLAUDE-IA]] · [[CLAUDE]] (fatos permitidos) |

## Regra de precedência

Em conflito: `_fontes/` > `05-ICP/` > demais pastas. Sinalizar o conflito antes de aplicar.

## Conexões com o resto da base

- [[CLAUDE]] — raiz da base carrega os "fatos que nunca mudam" desta pasta
- [[CLAUDE-ICP]] — os 3 ICPs oficiais vieram literalmente do Workshop
- [[CLAUDE-Dores]] — cada dor documentada tem origem em call, workshop ou proposta
- [[CLAUDE-Copywriting]] — o arquivo 04-Provas-e-Razoes-para-Acreditar é o extrato desta pasta
- [[CLAUDE-Marketing]] — o funil Máquina de Vendas é literal do Workshop
- [[CLAUDE-Frameworks]] — o ICP Scoring, TAM-SAM-SOM e a matriz de priorização de roadmap vêm daqui
- [[CLAUDE-IA]] — o agente Hablla é treinado com o docx desta pasta
