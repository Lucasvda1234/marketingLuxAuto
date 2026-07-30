---
titulo: Diretrizes On-Page (SEO 2026)
tipo: guia
icp: todos
status: ativo
atualizado: 2026-07-16
---

# Diretrizes On-Page — SEO 2026

Regras técnicas de otimização de página. Toda pauta de `03-Pautas.md` passa
por este documento antes de publicar. Executor: `[[CLAUDE-Prompts]]` (Artigo Blog SEO).

## EEAT — o filtro mais importante de 2026

O Google prioriza páginas com **E**xperience, **E**xpertise, **A**uthoritativeness,
**T**rust. Sem isso, artigo bom não ranqueia.

Aplicar em toda página:

1. **Experience** — cite experiência real ("acompanhamos +295 oficinas")
2. **Expertise** — autor identificado com trajetória visível (bio + LinkedIn)
3. **Authoritativeness** — reconhecimentos citados (Startup-SC, Capital Empreendedor, Inova Startups)
4. **Trust** — fontes citadas, dados verificáveis, sem promessa garantida

## Estrutura obrigatória de todo artigo

### Title tag
- Máx. 60 caracteres
- KW principal no início (se natural)
- Termina com o benefício ("... — Guia completo Lux Auto")

### Meta description
- Máx. 155 caracteres
- Contém a KW principal + CTA implícito de clique
- Nunca copiar o title tag

### URL / slug
- Kebab-case, ASCII, ≤ 5 palavras significativas
- Sem stop-words ("de", "para", "a") quando possível
- Ex.: `/blog/sistema-para-oficina-mecanica/`

### H1
- 1 único H1 por página
- Contém KW principal, promessa clara
- Diferente do title tag (menos SEO, mais humano)

### Estrutura de headings
- H2 para cada seção principal (5-8 no artigo)
- H3 para sub-tópicos dentro de H2
- Nunca pular do H1 direto pra H3

### Bloco de resposta rápida (featured snippet)
- Logo depois da introdução
- 40-55 palavras respondendo a pergunta principal
- Marcar visualmente: **"Resposta rápida:"**
- Google costuma extrair esse bloco pro "box zero" da SERP

### FAQ (obrigatório)
- 4-6 perguntas em H3 no final do artigo
- Baseadas em People Also Ask (PAA) reais
- Resposta ≤ 60 palavras, direta
- Cada resposta linkável em snippet do Google

### Conclusão
- Recapitular a big idea
- Ponte natural pro Lux Auto (sem venda forçada)
- CTA fechamento (de `[[CLAUDE-Copywriting]]`)

## Densidade e naturalidade

- **KW principal:** aparece em title, H1, primeiro parágrafo, 1 H2, URL, alt de imagem
- **Densidade:** 0,5% a 1,5% (nunca forçar)
- **LSI (semantic keywords):** 5-8 termos relacionados naturalmente no corpo

## Imagens

- **Hero image:** obrigatória, on-brand
- **Nome do arquivo:** `kebab-case-com-kw.jpg` (ex.: `sistema-oficina-mecanica-dashboard.jpg`)
- **Alt text:** ≤ 125 caracteres, descritivo, com KW natural (não stuffing)
- **Peso:** WebP quando possível; ≤ 200KB (Core Web Vitals)
- 1-2 imagens/capturas adicionais para quebrar o texto

## Links

### Internos (crítico para SEO)
- 3-5 links por artigo apontando para outros conteúdos relacionados
- Sempre com **âncora contextual** (nunca "clique aqui")
- 1 link para pilar (página do produto ou landing principal)
- 2 links para artigos irmãos que aprofundam algum subtópico
- Se o artigo irmão ainda não existe, deixar marcado `[artigo a criar]`

### Externos (autoridade)
- 1-3 links para fontes de autoridade (associações, institutos, dados públicos)
- Nunca linkar concorrente
- Sempre `rel="noopener"` em novo aba

## Formatação de scan (Google adora)

- Parágrafos ≤ 4 linhas
- 1 tabela OU 1 lista numerada por artigo
- Bullets curtos, não sub-bullets aninhados
- Palavras/frases-chave em **negrito** (com moderação — máx. 3-5 no artigo)

## Schema markup (JSON-LD)

Aplicar via Wix ou plugin de schema:
- **Article** — todo artigo
- **FAQPage** — se tiver bloco FAQ (aparece com destaque na SERP)
- **BreadcrumbList** — navegação (Início > Blog > Artigo)
- **Organization** — presente no site inteiro (Lux Sistemas, endereço Videira/SC)

## Core Web Vitals (velocidade)

- **LCP** (Largest Contentful Paint) < 2,5s → imagens leves, hero otimizado
- **INP** (Interaction to Next Paint) < 200ms → JS mínimo
- **CLS** (Cumulative Layout Shift) < 0,1 → dimensões de imagem definidas

Wix cuida da maior parte, mas verificar no PageSpeed Insights antes de publicar.

## Reaproveitamento planejado (regra 1:N)

Todo artigo entrega, no mínimo:
- 1 post Instagram (usar `[[CLAUDE-Prompts]]`)
- 1 carrossel educativo (usar `[[CLAUDE-Prompts]]`)
- 3 tweets/threads curtos
- 1 mensagem de nutrição para régua de e-mail
- Cortes de vídeo (Reels) se o artigo tiver dados visuais fortes

## Termos técnicos

Todo termo técnico entre parênteses ou nota explicativa. Nunca supor
conhecimento do leitor sobre TI/marketing.

## Checklist final antes de publicar

- [ ] Title tag ≤ 60 caracteres com KW no início
- [ ] Meta description ≤ 155 caracteres com CTA implícito
- [ ] URL kebab-case ≤ 5 palavras
- [ ] H1 único com KW
- [ ] Bloco de resposta rápida 40-55 palavras
- [ ] FAQ com 4-6 perguntas de PAA
- [ ] Densidade da KW principal 0,5-1,5% (natural)
- [ ] Hero image + alt text + nome kebab-case
- [ ] 3-5 links internos com âncora contextual
- [ ] EEAT visível (autor, experiência, autoridade, fontes)
- [ ] Schema Article + FAQPage aplicado
- [ ] PageSpeed testado (LCP, INP, CLS ok)
- [ ] Zero promessa garantida
- [ ] Zero termo proibido (SaaS, ERP com cliente, etc.)
- [ ] Reaproveitamentos planejados (post, carrossel, e-mail)
