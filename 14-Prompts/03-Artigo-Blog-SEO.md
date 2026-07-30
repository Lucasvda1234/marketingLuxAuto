---
titulo: Prompt — Artigo de Blog (SEO)
tipo: prompt
icp: todos
status: ativo
atualizado: 2026-07-16
---

# Prompt — Artigo de Blog (SEO)

Leia antes (nesta ordem):
- [[CLAUDE]] — regras nº 1, fatos permitidos, formato padrão
- [[CLAUDE-Regras]] — 10 regras, tom, terminologia, o que nunca fazer
- [[CLAUDE-ICP]] + 05-ICP/<arquivo do ICP alvo>
- [[CLAUDE-Dores]] + 06-Dores/<arquivo do ICP>
- [[CLAUDE-Objecoes]] + 07-Objecoes/<arquivo do ICP>
- [[CLAUDE-JTBD]] + 04-JTBD/00-Mapa-JTBD-por-ICP.md
- [[CLAUDE-Copywriting]] — 03-CTAs e 04-Provas
- [[CLAUDE-SEO]] — diretrizes e palavras-chave (se preenchido; senão, seguir princípios do próprio prompt)

Tarefa: escrever 1 artigo de blog para o site da Lux Auto (Wix) otimizado para
busca orgânica e para geração de demonstrações.

## Parâmetros (obrigatórios)
- ICP: <oficinas-mecanicas | auto-centers | mei-reparadores>
- Palavra-chave principal (KW): <ex.: "sistema para oficina mecânica">
- Volume/dificuldade da KW: <se conhecido, colar do Ubersuggest/Semrush; senão, "não medido">
- Intenção de busca: <informacional | comercial-investigativa | transacional>
- Extensão: <1200–1800 palavras> (informacional pode ir a 2500 se o tema pedir)
- Data prevista de publicação: <AAAA-MM-DD>
- Artigos irmãos já publicados: <colar títulos + URLs para linkagem interna>

## Antes de escrever, faça o SEO homework
1. **Dor confirmada** em 06-Dores/<ICP>: Dx exato + gancho.
2. **JTBD prioritário** desta dor (do mapa por ICP).
3. **Objeção** de 07-Objecoes/<ICP> que o artigo enfraquece.
4. **Prova oficial** de 08-Copywriting/04 que sustenta o CTA.
5. **Palavras-chave secundárias/LSI** (5–8): variações naturais da KW principal.
6. **People Also Ask (PAA):** listar 4–6 perguntas reais que o público faz no Google sobre o tema (checar o próprio Google buscando a KW).
7. **Target de featured snippet:** identificar 1 pergunta específica para responder em 40–55 palavras logo abaixo do H1 (formato de "answer box").
8. **Intenção validada:** se KW é "como fazer X" (informacional), NÃO empurrar demonstração no meio; educar e ganhar confiança primeiro. Se é "melhor sistema para X" (comercial), pode ir direto ao ponto.

## Entregue nesta ordem exata

### 1. ENQUADRAMENTO
- ICP · Dor (Dx) · JTBD · Objeção enfraquecida · Prova usada · Intenção · KW principal + LSI
- Big idea (1 frase — o que o leitor sai sabendo ao terminar de ler)

### 2. METADADOS SEO
- **Title tag:** ≤ 60 caracteres, KW principal no início se natural
- **Meta description:** ≤ 155 caracteres, KW + benefício + convite a clicar
- **URL/slug sugerido:** kebab-case, ≤ 5 palavras, sem stop words
- **Open Graph:** título social (pode ser mais chamativo que o title tag) + descrição (≤ 200 caracteres)

### 3. ESTRUTURA (antes do artigo completo)
- H1: contém KW principal, promessa clara
- Índice (TOC) de H2s — 5 a 8 seções
- Featured-snippet target: bloco de 40–55 palavras respondendo a pergunta principal, logo depois da introdução

### 4. ARTIGO COMPLETO
Escrever seguindo o esqueleto:

**Introdução (100–150 palavras):**
- 1 cena real da rotina da oficina (não teoria)
- Promessa do artigo em 1 frase
- Reforço da autoridade (EEAT): "aqui na Lux Auto acompanhamos +295 oficinas...", cita 1 aprendizado do campo

**Bloco de resposta rápida (para featured snippet):**
- 40–55 palavras respondendo a pergunta principal do público
- Marcar visualmente ("**Resposta rápida:**")

**Corpo (4–6 H2s):**
- Cada H2 responde a 1 pergunta do público ou etapa do processo
- Parágrafos ≤ 4 linhas
- 1 tabela OU 1 lista numerada por artigo (Google adora)
- Termo técnico só com explicação entre parênteses
- Ensinar de verdade: o leitor resolve parte do problema mesmo SEM o Lux Auto

**Bloco FAQ (obrigatório, 4–6 perguntas):**
- Cada pergunta em H3
- Resposta ≤ 60 palavras, direta
- Cobre as PAA identificadas no homework
- Cada resposta linkável em snippet do Google

**Conclusão (100 palavras):**
- Recapitular a big idea
- Ponte natural para o Lux Auto (sem venda forçada)
- CTA fechamento

### 5. CTAs
- **CTA inline (meio do artigo):** contextual, 1 frase, ligada à seção que acabou. Não interromper o fluxo.
- **CTA fechamento:** de 08-Copywriting/03, alinhado à intenção (informacional → newsletter/salvar; comercial → demonstração).
- Sugerir também formato visual: banner inline após 3º H2 OU CTA de texto simples.

### 6. IMAGENS
- **Hero image:** descrever cena (foto ou ilustração on-brand)
- **Alt text:** ≤ 125 caracteres, com KW natural (não keyword stuffing)
- **Nome do arquivo:** kebab-case com KW (ex.: sistema-para-oficina-mecanica-dashboard.jpg)
- Sugerir 1–2 imagens/capturas de tela adicionais para quebrar o texto

### 7. LINKS INTERNOS (3 sugestões)
- Sempre com âncora contextual (nunca "clique aqui")
- 1 link para pilar (página do produto ou landing principal)
- 2 links para artigos irmãos que aprofundam algum subtópico
- Se o artigo irmão ainda não existe, deixar marcado `[artigo irmão a criar: <título sugerido>]`

### 8. SCHEMA MARKUP (JSON-LD sugerido)
- Escolher: Article + FAQPage (se tiver bloco FAQ) + BreadcrumbList
- Não gerar o JSON inteiro; sinalizar quais tipos aplicar no Wix

### 9. DERIVATIVOS (reaproveitamento)
Sugerir a partir do artigo pronto:
- 1 pauta de post Instagram (usar 14-Prompts/01)
- 1 pauta de carrossel (usar 14-Prompts/02)
- 3 tweets/threads curtos com os pontos principais
- 1 mensagem de WhatsApp/e-mail de nutrição (usar 14-Prompts/04)

### 10. VALIDAÇÃO FINAL (marcar cada item)
- [ ] KW principal aparece em: title, H1, primeiro parágrafo, 1 H2, URL, alt de imagem
- [ ] Densidade da KW principal: 0,5–1,5% (não forçar)
- [ ] Todas as PAA identificadas foram cobertas (no corpo ou no FAQ)
- [ ] Bloco de resposta rápida existe e tem 40–55 palavras
- [ ] Nenhum parágrafo > 4 linhas
- [ ] Pelo menos 1 tabela OU 1 lista numerada
- [ ] Prova oficial de 08-Copywriting/04 citada (obrigatória)
- [ ] Zero termos proibidos: SaaS, ERP (com cliente), workflow, otimizar, omnichannel, funil, lead, ticket-como-chamado
- [ ] Zero números fora do CLAUDE.md
- [ ] Zero promessa de resultado garantido
- [ ] Termos técnicos sempre explicados
- [ ] Dica funciona mesmo SEM o Lux Auto (arquétipo Sábio)
- [ ] "Lux Auto" (duas palavras) · "O.S." com pontos · "R$ 189,90" (vírgula)
- [ ] Meta description tem CTA implícito (convida ao clique)
- [ ] 3 links internos com âncora contextual
- [ ] EEAT sinalizado (referência a experiência real da Lux Auto)
- [ ] Nome do arquivo hero-image com KW

Reprovou em qualquer item → reescreva antes de me entregar.
