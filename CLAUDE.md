# Base de Conhecimento — Lux Auto

Instruções para agentes de IA (Claude Code, Sonnet e afins) trabalhando nesta base.

## O que é a Lux Auto

A Lux Sistemas desenvolve o **Lux Auto**: plataforma completa de gestão (ERP) para o setor de reparação automotiva. Organiza O.S., orçamentos, checklist, estoque, financeiro, fiscal, agenda e relacionamento com clientes — tudo integrado, com WhatsApp e IA.

- Posicionamento: gestão inteligente para oficinas que querem crescer.
- Arquétipos de marca: O Sábio (principal) + O Criador (secundário).
- Promessa: tirar o dono da oficina do improviso e colocá-lo no controle.

## Regra nº 1 — Os 3 ICPs oficiais

**Todo conteúdo é direcionado a um destes 3 perfis. Nunca produzir conteúdo genérico.**

| ICP | Quem é | Ticket médio do segmento | Foco da mensagem |
|---|---|---|---|
| 1. Oficinas Mecânicas e Auto Elétricas | Pequeno/médio porte, equipe multifuncional, processos pouco estruturados. Maior volume de mercado (+200 mil oficinas no Brasil) | ~R$ 380/mês | Organização, controle do dia a dia, sair do papel |
| 2. Auto Centers | Estrutura definida, setores organizados, usam checklist, foco em pós-venda e recorrência | ~R$ 1.200/mês | Indicadores, performance da equipe, fidelização |
| 3. MEI e Reparadores Iniciantes | Autônomos e recém-formalizados, operam pelo celular, necessidades básicas (orçamento + O.S.) | ~R$ 129,90/mês (app OficinaMEI) | Simplicidade, mobilidade, começar certo |

Detalhes completos: `05-ICP/`. Antes de criar qualquer conteúdo, responda: para qual ICP? qual dor? qual benefício? qual objeção eliminar?

## Mapa da base

Cada pasta tem seu próprio `CLAUDE.md` como índice — o Claude Code o carrega automaticamente ao trabalhar nela. Leia-o antes dos demais arquivos da pasta.

| Pasta | Conteúdo | Status |
|---|---|---|
| [[CLAUDE-Identidade|00-Identidade-Institucional/]] | Propósito, missão, visão, valores, cultura | Completo |
| [[CLAUDE-Marca|01-Marca/]] | Marca, posicionamento, identidade visual | Completo |
| [[CLAUDE-Regras|02-Regras/]] | Regras gerais, tom de voz, terminologia, o que nunca fazer | Completo |
| [[CLAUDE-Playbooks|03-Playbooks/]] | Processos passo a passo (vendas, CS, conteúdo) | Completo |
| [[CLAUDE-JTBD|04-JTBD/]] | 40 Jobs To Be Done + mapa de prioridade por ICP | Completo |
| [[CLAUDE-ICP|05-ICP/]] | Os 3 perfis de cliente ideal | Completo |
| [[CLAUDE-Dores|06-Dores/]] | Dores detalhadas por ICP | Completo |
| [[CLAUDE-Objecoes|07-Objecoes/]] | Objeções e respostas por ICP | Completo |
| [[CLAUDE-Copywriting|08-Copywriting/]] | Fórmulas, headlines, CTAs, provas | Completo |
| [[CLAUDE-Marketing|09-Marketing/]] | Métodos de marketing, funil, calendário, métricas | Completo |
| [[CLAUDE-SEO|10-SEO/]] | Palavras-chave, pautas, diretrizes | Completo |
| [[CLAUDE-IA|11-IA/]] | Diretrizes para agentes de IA da Lux Auto | Completo |
| [[CLAUDE-Livros|12-Livros/]] | Resumos aplicados dos 14 livros de vendas e marketing | Completo |
| [[CLAUDE-Frameworks|13-Frameworks/]] | Frameworks de gestão e marketing usados | Preencher |
| [[CLAUDE-Prompts|14-Prompts/]] | Prompts prontos por tipo de tarefa | Completo |
| [[CLAUDE-Cases|15-Cases/]] | Casos de sucesso de clientes | Preencher |
| [[CLAUDE-Templates|16-Templates/]] | Modelos para criar novos documentos | Completo |
| [[CLAUDE-Suporte|17-Suporte/]] | Atendimento pró-ativo a cliente ativo: fluxo, base fiscal (CFOP/CSOSN/CST/ANP), modelos de WhatsApp e a skill `lux-auto-suporte-proativo` | Em desenvolvimento |
| [[CLAUDE-Concorrentes|18-Concorrentes/]] | Fichas de inteligência competitiva (uso interno): produto, modelo de negócio, go-to-market e impacto para a Lux Auto | Em desenvolvimento |
| [[CLAUDE-Assets|_assets/]] | Logos e imagens da marca | — |
| [[CLAUDE-Fontes|_fontes/]] | Documentos originais (Workshop, Proposta de Valor etc.) | — |

## Pedido de posts — formato padrão de entrega

Sempre que o Lucas pedir post(s), entregar OBRIGATORIAMENTE nesta estrutura, sem ele precisar pedir:

1. **Enquadramento (declarar antes da copy):** ICP · dor atacada (Dx de `06-Dores/`) · pilar (educativo | desafiador | prova | oferta) · etapa do funil.
2. **Copy da arte em 3 campos:** HEADLINE (caixa alta, 2–4 linhas curtas, máx. 8 palavras por linha, do banco `08-Copywriting/02` ou derivada) · TEXTO DE APOIO (1–2 frases) · BARRA CTA (curta, caixa alta).
3. **Legenda Instagram:** gancho na 1ª linha (≤ 125 caracteres), fórmula PAS, prova oficial, 1 CTA, 5 hashtags (#LuxAuto #OficinaMecanica #GestaoDeOficina + 2 do tema).
4. **Versão Facebook:** mesma ideia com 1 parágrafo a mais de contexto, máx. 2 hashtags, CTA com link explícito.
5. **Arte:** gerar on-brand conforme `01-Marca/03-Identidade-Visual.md` (fundo branco, título preto #141416 caixa alta, destaque amarelo #FFBA00, logo real de `_assets/logos/`) — via Canva com brand kit ou gerador local. Salvar em `09-Marketing/` como `post-AAAA-MM-DD-icpN-tema.png`. Nunca arte genérica.
6. **Pacote semanal/quinzenal:** 2 posts/semana — segunda educativo ou desafiador, sexta oferta vendendo a MESMA dor da segunda — + 1 teste A/B pago por semana (variantes mudando UMA variável, hipótese, métrica de decisão, 7 dias). Estrutura completa: `14-Prompts/07-Prompt-ChatGPT-Pacote-Quinzenal.md`.
7. **Antes de entregar:** validar no checklist de `02-Regras/01-Regras-Gerais.md` e não repetir dor/tema usado nos últimos 90 dias (perguntar ou consultar registro em `14-Prompts/07`).

Rotação padrão de ICP quando não especificado: S1 Oficinas → S2 Auto Centers → S3 Oficinas → S4 MEI.


## Índices por área (Obsidian)

Navegação rápida pelos CLAUDE-*.md — clique para abrir o índice da pasta.

**Fundamentos:** [[CLAUDE-Identidade|Identidade]] · [[CLAUDE-Marca|Marca]] · [[CLAUDE-Regras|Regras]]

**Cliente e valor:** [[CLAUDE-ICP|ICP]] · [[CLAUDE-Dores|Dores]] · [[CLAUDE-Objecoes|Objeções]] · [[CLAUDE-JTBD|JTBD]]

**Execução:** [[CLAUDE-Playbooks|Playbooks]] · [[CLAUDE-Suporte|Suporte]] · [[CLAUDE-Marketing|Marketing]] · [[CLAUDE-SEO|SEO]] · [[CLAUDE-Copywriting|Copywriting]] · [[CLAUDE-Prompts|Prompts]]

**Apoio:** [[CLAUDE-Livros|Livros]] · [[CLAUDE-Frameworks|Frameworks]] · [[CLAUDE-Cases|Cases]] · [[CLAUDE-Templates|Templates]] · [[CLAUDE-IA|IA]] · [[CLAUDE-Concorrentes|Concorrentes]]

**Recursos:** [[CLAUDE-Assets|Assets]] · [[CLAUDE-Fontes|Fontes]]


## Agentes de IA — regras por canal

Toda IA que opera pela Lux Auto (Hablla, chatbots, réguas automáticas) segue a
regra-mãe **+** as regras do canal em que atua. Resumo dos SLAs e limites:

| Canal | SLA de 1ª resposta | Limite de mensagem | Regra-chave |
|---|---|---|---|
| WhatsApp | ≤ 1 min | ≤ 80 palavras | Canal principal; nunca áudio de IA |
| Chat do site | ≤ 30 s | ≤ 100 palavras | Sempre puxar para WhatsApp no fim |
| Instagram (DM) | ≤ 5 min | ≤ 60 palavras | Sub-regras próprias para comentário público |
| E-mail | ≤ 2h úteis | ≤ 150 palavras | Assunto ≤ 45 + pré-header + opt-out LGPD |
| Integração multicanal | — | — | Um lead = um registro; opt-out multicanal |

Detalhes completos, checklists e handoff: [[CLAUDE-IA]].

## Fatos que nunca mudam sem ordem do Lucas

- Preço do plano base: **R$ 189,90/mês**, usuários adicionais gratuitos. MEI: app **OficinaMEI** a R$ 129,90/mês.
- Prova social: **+295 oficinas ativas**, LTV ~R$ 6.000, reconhecimentos Startup-SC, Capital Empreendedor, Inova Startups.
- Funcionalidades-âncora: consulta de placa por API, checklist digital (NBR) com fotos e assinatura, orçamento aprovado pelo WhatsApp, NF-e/NFC-e/NFS-e, DRE, diagnóstico com IA, Lux Educacional.
- Funil oficial (Máquina de Vendas): Marca/Marketing → Aquisição → Closer → Onboarding → CS/Farmer.

## Como trabalhar nesta base

1. **Ler antes de escrever.** Ordem de leitura para qualquer tarefa de conteúdo: `02-Regras/` → `05-ICP/<icp-alvo>` → `06-Dores/` e `07-Objecoes/` do ICP → `08-Copywriting/`.
2. **Um arquivo = um assunto.** Arquivos curtos e focados. Nomes em ASCII, sem acentos, padrão `NN-Nome-Do-Assunto.md`.
3. **Frontmatter obrigatório** em todo arquivo novo:
   ```yaml
   ---
   titulo: <título>
   tipo: <icp | dor | objecao | playbook | prompt | template | guia>
   icp: <oficinas-mecanicas | auto-centers | mei-reparadores | todos>
   status: <ativo | rascunho>
   atualizado: AAAA-MM-DD
   ---
   ```
4. **Criar documento novo?** Use o modelo correspondente em `16-Templates/`.
5. **Conflito entre documentos?** Prevalece: `_fontes/` (docs oficiais) > `05-ICP/` > demais pastas. Sinalize o conflito ao usuário.
6. **Nunca inventar** números, clientes, depoimentos ou funcionalidades. Se o dado não está na base, pergunte ou marque como `[CONFIRMAR]`.
7. Ao concluir mudanças estruturais, atualize este CLAUDE.md (tabela de status).

## O que nunca fazer

- Conteúdo genérico sem ICP definido.
- Prometer o que o produto não faz.
- Linguagem técnica de TI (falamos a língua da oficina).
- Criticar concorrentes nominalmente.
- Alterar preços, provas sociais ou posicionamento sem confirmação.
