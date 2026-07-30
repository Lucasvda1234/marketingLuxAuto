---
titulo: Auditoria de Coerência da Base
tipo: guia
icp: todos
status: ativo
atualizado: 2026-07-16
versao: 2.0
---

# Auditoria de Coerência — Base Lux Auto

Análise cruzada de toda a base contra os 3 ICPs oficiais, os documentos-fonte
(Workshop 2026, Proposta de Valor), e a arquitetura de links do Obsidian.
Auditoria com dados reais coletados do vault.

## 0. Números da base (medição direta)

| Métrica | Valor |
|---|---|
| Total de arquivos .md | 129 |
| Pastas ativas | 19 (17 numeradas + `_assets` + `_fontes`) |
| Wikilinks internos rastreados | 328 |
| Wikilinks quebrados entre .md | 0 |
| Wikilinks para arquivos-fonte (.docx/.xlsx/.pdf) | 11 (Obsidian resolve normalmente) |
| Marcadores `[CONFIRMAR]` (pendências) | 18 |
| Arquivos com `icp: oficinas-mecanicas` | 3 |
| Arquivos com `icp: auto-centers` | 3 |
| Arquivos com `icp: mei-reparadores` | 3 |
| JTBDs documentados | 40 + mapa por ICP |
| Livros aplicados | 14 (7 vendas + 7 marketing) |
| Playbooks executáveis | 6 |
| Métodos de marketing | 5 |
| Prompts prontos | 7 |
| Regras de canal de IA | 5 (WhatsApp, Chat, Instagram, E-mail, Integração) + regra-mãe |
| Templates | 6 |

## 1. Score de saúde por pasta

| Pasta | Status | Observação |
|---|---|---|
| 00-Identidade-Institucional | ✅ Completo | Frontmatter legado, mas conteúdo íntegro |
| 01-Marca | ✅ Completo | 3 arquivos + índice |
| 02-Regras | ✅ Completo | 4 arquivos + índice |
| 03-Playbooks | ✅ Completo | 6 playbooks executáveis (era gap #1 na v1.0) |
| 04-JTBD | ✅ Completo | 40 jobs + mapa por ICP |
| 05-ICP | ✅ Completo | 3 ICPs conforme Workshop 2026 |
| 06-Dores | ✅ Completo | 1:1 com ICPs |
| 07-Objecoes | ✅ Completo | 1:1 com ICPs |
| 08-Copywriting | ✅ Completo | 4 arquivos aprofundados (fórmulas, headlines, CTAs, provas) |
| 09-Marketing | ✅ Completo | 5 métodos + índice + 1 arte on-brand |
| 10-SEO | ✅ Completo | 4 arquivos: KW por ICP, on-page 2026, backlog de 48 pautas |
| 11-IA | ✅ Completo | Regra-mãe + 5 canais |
| 12-Livros | ✅ Completo | 14 livros com "Como aplicamos" |
| 13-Frameworks | ⚠️ Só backlog | 5 frameworks já usados a documentar |
| 14-Prompts | ✅ Completo | 7 prompts calibrados no mesmo padrão |
| 15-Cases | ⚠️ Vazio | Precisa 1 case real por ICP (com autorização) |
| 16-Templates | ✅ Completo | 6 modelos padronizados |
| _assets | ✅ Ativo | Logos oficiais + guia de uso |
| _fontes | ✅ Ativo | 5 documentos-fonte + índice com rastreabilidade |

**Score agregado: 17/19 pastas completas (89%).** Gap concentrado em Cases e Frameworks — nenhum bloqueia operação, mas Cases é o mais estratégico
(fator de escolha declarado dos Auto Centers).

## 2. Coerência estrutural (checagem cruzada)

| Verificação | Resultado |
|---|---|
| 3 ICPs vs. Workshop oficial | ✅ Exatos: Oficinas (18/24) · Auto Centers (17/24) · MEI (porta de entrada) |
| Números oficiais em toda a base | ✅ R$ 189,90 · R$ 129,90 · ~R$ 380 · ~R$ 1.200 · +295 · +200mil · LTV ~6k — idênticos em CLAUDE, ICPs, Dores, Objeções, Copywriting, Livros e Marketing |
| Dores ICPs ↔ 06-Dores | ✅ Cobertura 1:1 com detalhamento, funcionalidade e gancho |
| Objeções ICPs ↔ 07-Objecoes | ✅ Todas com resposta no padrão validar → reenquadrar → provar → avançar |
| Tom de voz por ICP | ✅ Professor parceiro (Oficinas) · Executivo (Auto Centers) · Mentor encorajador (MEI) |
| Funil Máquina de Vendas | ✅ 5 etapas idênticas em CLAUDE raiz, 09-Marketing, playbooks e prompts |
| Regra MEI (só orçamento + O.S.) | ✅ Respeitada em dores, objeções, JTBD, marketing, prompts e agentes de IA |
| Livros ↔ prática | ✅ 14 resumos referenciam pastas reais; playbooks e métodos citam os livros que os fundamentam |
| Arquitetura de links (cross-pasta via CLAUDE-*) | ✅ Zero wikilink cross-pasta apontando pra arquivo interno |
| Aliases nos índices CLAUDE-*.md | ✅ 19 índices com aliases duplos (`CLAUDE-Nome` + `Nome`) |
| Rastreabilidade das fontes | ✅ 7 índices declaram fonte oficial via bloco FONTE-INJECT |

## 3. Inconsistências corrigidas até esta versão 🔧

| Correção | Onde |
|---|---|
| ICP 01 omitia "Auto Elétricas" | Título e segmentos corrigidos |
| ICP 03 nome divergente ("em Crescimento" vs oficial "Iniciantes") | Título corrigido |
| Legado "Próximo Documento" nos ICPs | Substituído por relacionados diretos |
| Wikilinks cross-pasta apontando pra arquivo interno (11 casos) | 100% redirecionados para o CLAUDE-* da pasta alvo |
| Índices CLAUDE-*.md com typo/espaço no nome | 4 renomeados (Plasybooks → Playbooks, etc.) |
| Referências a `17-Automacoes` (pasta removida) | Limpas de CLAUDE, AGENTS e auditoria |
| Redundância de wikilinks no CLAUDE raiz (5x CLAUDE-IA) | Consolidado em 1 tabela com link único |

## 4. Pendências que dependem de você ⚠️

| # | Pendência | Onde está marcado | Impacto |
|---|---|---|---|
| 1 | **Faixa de funcionários do ICP 1** — 2-20 vs. até 3 (Workshop) | 05-ICP/01-Oficinas-Mecanicas.md | Média — precisão da qualificação |
| 2 | **Cores da marca em hex** — fonte da verdade hoje é o brand kit Canva | 01-Marca/03-Identidade-Visual.md | Baixa — não bloqueia (uso via Canva) |
| 3 | **Condições comerciais OficinaMEI** — fidelidade? taxa? trial? | 07-Objecoes/03 · 08-Copywriting/04 | **Alta** — impacta CTA e conversão |
| 4 | **CAC máximo por ICP** — fração do LTV | 09-Marketing/05-Metricas-e-KPIs.md | Média — impacta decisão de mídia |
| 5 | **Dados dos sócios/fundadores da Lux Sistemas** — nomes, cargos, trajetória, ano de fundação | 08-Copywriting/04-Provas | **Alta** — fortalece autoridade nas Auto Centers |
| 6 | **CRM e ferramenta de e-mail marketing em uso** | 11-IA/06-Regras-Integracao | Média — completa a integração de canais |
| 7 | **Frontmatter legado nos 40 arquivos de JTBD** e docs de Identidade/Marca | Padrão antigo "Em Desenvolvimento" | Baixa — funciona, mas vale padronizar |

## 5. Riscos identificados 🚨

| Risco | Descrição | Mitigação sugerida |
|---|---|---|
| Cases inexistentes | Auto Center compra prova social por semelhança; hoje só temos +295 agregado | Priorizar entrevistar 3 clientes verde do CS (1 por ICP) — playbook 06 pronto |
| CAC no escuro | Sem CAC máximo definido, mídia paga pode virar prejuízo silencioso | Definir CAC-teto por ICP antes de escalar teste A/B do prompt 07 |
| Prova social pontual | Depender de "+295 oficinas" por muito tempo desgasta | Rotina de coleta de case (playbook 06) rodando a cada trimestre |
| Ausência dos fundadores na copy | Cliente Auto Center pesquisa quem está por trás — se não achar, gera dúvida | Publicar página institucional com sócios + gerar 1-2 posts de autoridade |

## 6. Backlog de cobertura (prioridade sugerida)

| # | Pasta | O que fazer | Por quê |
|---|---|---|---|
| 1 | 15-Cases | Capturar 1 case por ICP (playbook 06) | Prova mais forte da hierarquia — quebra objeção "já uso outro" e "sou pequeno demais" |
| 3 | 13-Frameworks | Documentar 5 frameworks já em uso (ICP Scoring, JTBD, Funil MdV, TAM-SAM-SOM, Priorização de Roadmap) | Método por trás das decisões — útil para onboarding e para agente de IA |
| 4 | 08-Copywriting | Preencher dados dos sócios em 04-Provas | Fortalece autoridade humana |
| 5 | 09-Marketing | 06-Canais e 07-Anuncios (após 1º ciclo de A/B rodar) | Aprofundamento após aprender no campo |
| 6 | 04-JTBD | Padronizar frontmatter dos 40 arquivos | Consistência para dataview e agentes |

## 7. Cobertura por dimensão (o que a base já cobre)

**Por ICP** ✅ — os 3 ICPs oficiais têm arquivo próprio em ICP, Dores, Objeções.
Prompts, playbooks e métodos alternam entre eles conforme rotação (S1 Oficinas
→ S2 Auto Centers → S3 Oficinas → S4 MEI).

**Por etapa do funil** ✅ — as 5 etapas (Marca → Aquisição → Closer → Onboarding
→ CS) têm playbook próprio + método correspondente em 09-Marketing.

**Por canal de contato** ✅ — WhatsApp, Chat do Site, Instagram (Direct +
Comentário), E-mail e Integração multicanal têm regras próprias em 11-IA.

**Por formato de conteúdo** ✅ — post estático, carrossel, Reels, Stories,
anúncio Meta Ads, artigo blog, e-mail e mensagem WhatsApp têm fórmula e
estrutura documentadas em 08-Copywriting e 14-Prompts.

**Por objetivo (topo/meio/fundo)** ✅ — matriz CTA × Objetivo × Tipo em
08-Copywriting/03-CTAs.

**Sazonalidade** ✅ — janelas de publicação e datas do setor (Dia do Mecânico,
IPVA, Black Friday) documentadas no prompt quinzenal.

## 8. Veredito

A base está **estruturalmente coerente e operacionalmente executável**.
Os 3 ICPs, números, dores, objeções, tom, funil, canais e formatos batem entre
si e com os documentos-fonte. A arquitetura de links (só via CLAUDE-* das
pastas) está limpa: 0 wikilinks quebrados entre .md, 328 conexões saudáveis.

**Comparado à v1.0 desta auditoria (16/07/2026):**
- Playbooks: 0 → 6 (era gap #1, resolvido)
- Livros: 0 → 14 (era gap, resolvido)
- Marketing métodos: 0 → 5 (resolvido)
- Regras de canal de IA: 0 → 6 (nova cobertura)
- Cases: continua em 0 (mesmo gap crítico)

**O gap real agora é execução, não estrutura.** O que impede a base de
gerar receita hoje não é falta de documento, é falta de:
- Cases publicados (bloqueia conversão de Auto Centers)
- Dados dos sócios (bloqueia autoridade em decisor sênior)
- Condições comerciais claras (bloqueia CTA de conversão do MEI)

Se resolvidos, a base entrega o funil inteiro sem depender de mais estrutura.

## 9. Próximos 30/60/90 dias

**30 dias:** capturar 1 case por ICP (playbook 06) · definir CAC-teto · publicar
dados dos sócios em copy institucional · rodar 1º ciclo do prompt quinzenal.

**60 dias:** mapa de palavras-chave SEO · 5 frameworks documentados ·
2º ciclo A/B com hipótese vencedora do 1º.

**90 dias:** revisar auditoria (v2.1) · consolidar aprendizados dos A/B em
09-Marketing/07-Anuncios · avaliar próximos ICPs secundários (se fizer sentido).
