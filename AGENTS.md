# Base de Conhecimento — Lux Auto

Instruções para agentes de IA (Codex, Sonnet e afins) trabalhando nesta base.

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

Cada pasta tem seu próprio `AGENTS.md` como índice — o Codex o carrega automaticamente ao trabalhar nela. Leia-o antes dos demais arquivos da pasta.

| Pasta | Conteúdo | Status |
|---|---|---|
| `00-Identidade-Institucional/` | Propósito, missão, visão, valores, cultura | Completo |
| `01-Marca/` | Marca, posicionamento, identidade visual | Completo |
| `02-Regras/` | Regras gerais, tom de voz, terminologia, o que nunca fazer | Completo |
| `03-Playbooks/` | Processos passo a passo (vendas, CS, conteúdo) | Preencher |
| `04-JTBD/` | 40 Jobs To Be Done + mapa de prioridade por ICP | Completo |
| `05-ICP/` | Os 3 perfis de cliente ideal | Completo |
| `06-Dores/` | Dores detalhadas por ICP | Completo |
| `07-Objecoes/` | Objeções e respostas por ICP | Completo |
| `08-Copywriting/` | Fórmulas, headlines, CTAs, provas | Completo |
| `09-Marketing/` | Canais, campanhas, funil Máquina de Vendas | Preencher |
| `10-SEO/` | Palavras-chave, pautas, diretrizes | Preencher |
| `11-IA/` | Diretrizes para agentes de IA da Lux Auto | Completo |
| `12-Livros/` | Resumos de livros que guiam a estratégia | Preencher |
| `13-Frameworks/` | Frameworks de gestão e marketing usados | Preencher |
| `14-Prompts/` | Prompts prontos por tipo de tarefa | Completo |
| `15-Cases/` | Casos de sucesso de clientes | Preencher |
| `16-Templates/` | Modelos para criar novos documentos | Completo |
| `18-Concorrentes/` | Fichas de inteligência competitiva (uso interno) | Em desenvolvimento |
| `_assets/` | Logos e imagens da marca | — |
| `_fontes/` | Documentos originais (Workshop, Proposta de Valor etc.) | — |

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
7. Ao concluir mudanças estruturais, atualize este AGENTS.md (tabela de status).

## O que nunca fazer

- Conteúdo genérico sem ICP definido.
- Prometer o que o produto não faz.
- Linguagem técnica de TI (falamos a língua da oficina).
- Criticar concorrentes nominalmente.
- Alterar preços, provas sociais ou posicionamento sem confirmação.
