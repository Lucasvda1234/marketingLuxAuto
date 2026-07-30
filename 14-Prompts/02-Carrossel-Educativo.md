---
titulo: Prompt — Carrossel Educativo
tipo: prompt
icp: todos
status: ativo
atualizado: 2026-07-16
---

# Prompt — Carrossel Educativo (engajamento)

```text
Leia antes (nesta ordem):
- [[CLAUDE]] — regras nº 1, formato de entrega padrão, fatos permitidos
- [[CLAUDE-Regras]] — 10 regras, tom, terminologia, o que nunca fazer
- [[CLAUDE-ICP]] + 05-ICP/<arquivo do ICP alvo>
- [[CLAUDE-Dores]] + 06-Dores/<arquivo do ICP>
- [[CLAUDE-Objecoes]] + 07-Objecoes/<arquivo do ICP>
- [[CLAUDE-JTBD]] + 04-JTBD/00-Mapa-JTBD-por-ICP.md
- [[CLAUDE-Copywriting]] — foco em 01-Formulas-de-Copy (estrutura de carrossel) e 04-Provas
- [[CLAUDE-Marca]] — identidade visual
- [[CLAUDE-Livros|13-Contagio]] — STEPPS: por que carrossel viraliza (valor prático + moeda social)

Tarefa: criar 1 carrossel educativo de 8 slides para Instagram + versão Facebook.
Arquétipo: Sábio (ensinar algo aplicável HOJE, mesmo sem o Lux Auto).

## Parâmetros (obrigatórios)
- ICP: <oficinas-mecanicas | auto-centers | mei-reparadores>
- Dor central: <Dx — código exato de 06-Dores/<ICP>>
- Pilar: <educativo | desafiador> (carrossel de venda direta usar 01-Post-Instagram-Venda)
- Objetivo primário: <salvamento | comentário | compartilhamento>
- Data prevista: <AAAA-MM-DD>
- Temas usados nos últimos 90 dias: <colar lista ou "primeiro">

## Antes de escrever, decida
1. Dor confirmada em 06-Dores/<ICP> (código Dx e cena real do dia a dia).
2. JTBD prioritário desta dor no ICP (do mapa).
3. Objeção de 07-Objecoes/<ICP> que este carrossel enfraquece.
4. Prova oficial de 08-Copywriting/04 que sustenta o slide de ponte.
5. Por que ISSO é salvável? (moeda social do reparador = passa por gestor moderno).

## Entregue nesta ordem exata

### 1. ENQUADRAMENTO
- ICP · Dor (Dx) · JTBD · Objeção enfraquecida · Pilar · Objetivo primário · Prova usada
- Big idea (1 frase — o que o dono sai sabendo fazer sozinho depois do carrossel)

### 2. ESTRUTURA DOS 8 SLIDES

Cada slide entrega em 3 campos:
- HEADLINE: caixa alta, ≤ 8 palavras
- TEXTO DE APOIO: 1 frase curta (≤ 15 palavras) ou lista de 2–3 bullets
- ELEMENTO VISUAL: descrever cena/ícone/número

Padrão narrativo (não desviar):
- Slide 1 — CAPA: pergunta-gancho que expõe a dor. Nada de "Confira 3 dicas..."; mirar em promessa concreta ("3 números para olhar antes de fechar o caixa").
- Slide 2 — DOR: cena concreta que o dono reconhece ("Você deu 10% de desconto sem saber se ainda dava lucro?").
- Slide 3 — PORQUÊ DÓI: consequência real com número quando possível (implicação — SPIN).
- Slide 4 — PASSO 1: dica prática aplicável hoje, sem sistema.
- Slide 5 — PASSO 2: outra dica prática, sem sistema.
- Slide 6 — PASSO 3: outra dica prática, sem sistema (as 3 dicas dos slides 4-6 são o "salvável").
- Slide 7 — PONTE COM O LUX AUTO: mostrar como o sistema automatiza as 3 dicas. Prova oficial obrigatória aqui.
- Slide 8 — CTA DE ENGAJAMENTO alinhado ao objetivo primário:
  - salvamento → "Salva pra aplicar no fechamento de sexta"
  - comentário → 1 pergunta específica ("Qual dessas 3 já rola aí? Comenta 1, 2 ou 3")
  - compartilhamento → "Manda pro colega que ainda controla no caderno"
- Rodapé de todos os slides: mini-logo Lux Auto + arrow indicando "arraste →"

### 3. LEGENDA INSTAGRAM
- Gancho ≤ 125 caracteres na 1ª linha (repetir a pergunta da capa é OK)
- 2–3 linhas explicando o valor do carrossel
- Reforço do CTA do slide 8
- 5 hashtags: #LuxAuto #OficinaMecanica #GestaoDeOficina + 2 do tema

### 4. PRIMEIRO COMENTÁRIO DO AUTOR (bomba o post no algoritmo)
- 1 comentário que a Lux Auto faz no próprio post logo após publicar: pergunta aberta ao público OU cita 1 caso real para provocar resposta.

### 5. VERSÃO FACEBOOK
- Reaproveitar os 8 slides como carrossel (o formato existe no FB)
- Legenda com +1 parágrafo de contexto
- Máx. 2 hashtags · CTA com link/telefone explícito

### 6. ESPECIFICAÇÕES DE ARTE
- 8 imagens 1080x1080 (formato quadrado padrão)
- Padrão on-brand: fundo branco, título preto #141416 caixa alta, destaque amarelo #FFBA00, logo real de _assets/logos/logoLuxAuto (1).svg
- Nome dos arquivos: carrossel-<AAAA-MM-DD>-icp<N>-<tema-slug>-slide1.png a slide8.png
- Salvar em 09-Marketing/

### 7. VALIDAÇÃO FINAL (marcar cada item)
- [ ] ICP declarado, linguagem adequada
- [ ] Dor existe em 06-Dores/<ICP> (código Dx correto)
- [ ] Objeção de 07-Objecoes tratada implicitamente
- [ ] Slide 7 tem prova da lista oficial de 08-Copywriting/04
- [ ] Cada slide ≤ 20 palavras (regra da casa)
- [ ] As 3 dicas (slides 4-6) funcionam SEM o Lux Auto
- [ ] Slide 1 é pergunta-gancho, não "dicas de..."
- [ ] Slide 8 tem CTA único alinhado ao objetivo primário
- [ ] Zero termos proibidos: SaaS, ERP (com cliente), workflow, otimizar, omnichannel, funil, lead, ticket-como-chamado
- [ ] Zero números fora do CLAUDE.md
- [ ] Zero promessa de resultado garantido
- [ ] Não repete dor/tema dos últimos 90 dias
- [ ] "Lux Auto" (duas palavras) · "O.S." com pontos · "R$ 189,90" (vírgula)
- [ ] Primeiro comentário do autor pronto (não deixar o post no ar sem ele)

Reprovou em qualquer item → reescreva antes de me entregar.
```

Observação: arte final via skill `lux-auto-engagement-posts` (Canva com brand kit).
