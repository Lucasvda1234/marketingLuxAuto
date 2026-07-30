---
name: lux-auto-posts
description: Cria posts de Instagram (imagem + legenda) para a Lux Auto, sistema de gestao para oficinas mecanicas e centros automotivos, com foco em VENDA/CONVERSAO. Cria a arte on-brand no Canva (metodo deterministico: reaproveitar peca real da pasta "Lux Auto" e trocar so o texto; IA como fallback), com fallback para geracao local de imagem quando o Canva nao esta conectado. Use esta skill sempre que o usuario pedir um post, arte, ou legenda para Instagram, redes sociais, ou divulgacao/marketing da Lux Auto — mesmo que ele nao diga explicitamente "Instagram", "arte" ou "Canva", por exemplo "preciso comunicar tal coisa pros nossos seguidores", "faz uma peca pra divulgar isso", "quero postar sobre X", ou "cria uma campanha pra oficina tal". Garante que a arte e a legenda sigam a identidade visual e o tom de voz reais da marca (cores, logo, tipografia, formulas de copy) em vez de um design generico. Para conteudo de VALOR/ENGAJAMENTO (dicas, carrossel educativo, bastidores, pergunta pra engajar), prefira a skill lux-auto-engagement-posts.
---

# Lux Auto — Criador de Posts para Instagram (venda/conversão)

A Lux Auto é um ERP/sistema de gestão para oficinas mecânicas e centros
automotivos (ordens de serviço, financeiro, estoque, agendamento). Esta skill
gera posts de Instagram consistentes com a identidade visual real da marca
(perfil @luxauto.sistemas), com foco em **conversão**: apresentar o sistema,
atacar uma dor, levar à ação ("teste agora", "fale com a gente"). É irmã da
**lux-auto-engagement-posts** — aquela é de valor/relacionamento
(comentário/salvamento); esta é de venda. Se o pedido for "engajar", "dicas",
"bastidores" ou "carrossel educativo", prefira a engagement.

Por que a identidade importa: um post "genérico" (cores aleatórias, fonte
qualquer, logo desenhada à mão) não parece da Lux Auto e obriga o usuário a
refazer. Seguir as regras abaixo evita retrabalho e mantém o feed consistente.

Caminho preferido de produção: **Canva** (arte editável pelo usuário), pelo
método determinístico da seção 4. Quando o Canva não está conectado, esta skill
(diferente da engagement) **tem fallback local** — seção 5.

## 0. Regras obrigatórias (leia primeiro — nasceram de erros reais, têm prioridade)

Se algo nas seções seguintes conflitar com esta, **vale esta seção**.

### 0.1 Paleta travada
- Fundo: branco `#FFFFFF`, preto `#141416` ou cinza escuro `#1E1E22` — escolha
  por peça, sempre com **contraste alto**. Não precisa ser sempre branco.
- Título / texto principal: preto `#141416` em fundo claro; branco `#FFFFFF` em
  fundo escuro. O título **nunca** fica cinza, nem "branco no branco".
- Destaque: amarelo `#FFBA00` — em **um único** elemento por peça (linha,
  barra ou pílula do CTA).
- Texto secundário: cinza `#6E6E74` (fundo claro) / `#A6A6AD` (fundo escuro).

**Verde é proibido**, assim como qualquer cor fora desta lista.

### 0.2 Português SEMPRE correto
O texto da arte tem que estar em português correto (ortografia, acentuação,
gramática). **Nunca** deixe a IA do Canva escrever/reescrever o texto — ela erra
(ex.: "cliénte volte voltar"). Escreva você mesmo e revise; se o usuário mandou
a copy, use **verbatim**.

### 0.3 Use as logos REAIS — nunca logo/ícone inventado
Use SEMPRE os arquivos oficiais em `assets/` — nunca desenhe um "disco de freio"
à mão nem digite o wordmark como enfeite:
- `assets/logoLuxAuto.svg` — colorida (ícone + wordmark), fundo claro/neutro
- `assets/logoLuxAutoPreto.svg` — preta, fundo claro
- `assets/logoLuxAutoBranco.svg` — branca, fundo escuro
- `assets/logoIco.png` — só o ícone (disco de freio), para marca compacta

Escolha pelo contraste do fundo. Em SVG próprio, embuta a logo como `<image>`
base64 (caminho de arquivo pode não renderizar). No Canva, faça upload.

### 0.4 Método de criação: controle total de texto e cor
Nunca via geração automática de texto/cor. Prefira o **método determinístico**
do Canva (0.5). Se gerar via IA (fallback), gere **sem `brand_kit_id`** e trave
a paleta na `query` — o brand kit `kAF2CvJ2XU0` injeta verde-limão e título
cinza mesmo com "sem verde" na instrução.

### 0.5 Fonte da verdade e método determinístico no Canva
- Identidade real = pasta **"Lux Auto"** no Canva (`FAHPRfJVmwQ`, via
  `list-folder-items`). O brand template `EAG_nEoXJZQ` (@luxauto.sistemas) é um
  **e-mail de marketing para contadores** — **NÃO** usar como base de post, e
  **não** tem autofill (`get-brand-template-dataset` → `{}`).
- Método preferido: peça ao usuário o link de uma peça on-brand da pasta →
  `copy-design` (duplica sem mexer na original) → `start-editing-transaction` →
  `perform-editing-operations` (troca só o texto) → `commit-editing-transaction`.

### 0.6 Editar/duplicar exige permissão de EDIÇÃO no Canva
`copy-design` e `start-editing-transaction` só funcionam com o conector em
**edição**. Só-leitura devolve **"No approval received"**. Nesse caso: peça para
reconectar o Canva com edição **e abrir conversa nova** (a permissão nova costuma
valer só em sessão nova). Não repita a chamada em loop; explique e siga.

### 0.7 Formato por tipo de post
- Estático / carrossel: 4:5 (1080×1350) — no Canva, `instagram_post`.
- Capa de Reels / story: 9:16 (1080×1920) — no Canva, `your_story`.
- O gerador local (fallback) produz 1080×1080 quadrado — aceitável só quando o
  Canva não está disponível.

### 0.8 Confirmação antes de exportar/publicar
Exportar o arquivo final e publicar em rede social exigem **confirmação
explícita** do usuário antes de executar.

## 1. Entenda o pedido antes de gerar

- **Tema/mensagem central**: qual o gancho? (dor da oficina, um recurso do
  sistema, um resultado/número real, uma data comemorativa do setor)
- **CTA desejado**: "Teste agora", "Conheça", "Fale com a gente", um link
  específico, ou nenhum (institucional/data comemorativa)
- **Formato**: post único (estático) é o padrão. Carrossel → gere um design por
  slide (capa = gancho, meio = argumento/prova, último = oferta/CTA). Reels →
  gere o roteiro + capa; a skill não produz vídeo.

Se o usuário já deu essas informações, não pergunte de novo — comece a gerar e
ajuste depois (design é barato de refazer).

## 2. Identidade visual (não mude sem o usuário pedir)

| Elemento | Valor |
|---|---|
| Fundo | Branco `#FFFFFF`, preto `#141416` ou cinza `#1E1E22` (sempre com contraste) |
| Texto principal / título | Preto `#141416` (fundo claro) ou branco `#FFFFFF` (fundo escuro), bold, CAIXA ALTA, centralizado |
| Cor de destaque | Amarelo `#FFBA00` (um único elemento por peça) |
| Texto secundário | Cinza `#6E6E74` (claro) / `#A6A6AD` (escuro) |
| Logo | Arquivos oficiais em `assets/` (regra 0.3) — nunca desenhar à mão |
| Tipografia | Sans-serif bold para título/CTA; regular para texto de apoio |

> **Verde é proibido.** O brand kit do Canva puxa verde-limão indevidamente —
> não confie nele para a cor (regras 0.1 e 0.4). Emojis: com parcimônia; esta
> skill é mais direta/vendedora que a engagement.

## 3. Fórmulas de copy que convertem para a marca

Use uma destas estruturas para o título (baseado no histórico real de posts):

- **Dor + consequência**: "A oficina lotada. E o caixa vazio?"
- **Pergunta retórica de dor**: "Sua oficina se perde nas ordens de serviço?"
- **Benefício direto**: "Dobre o ticket médio da sua oficina sem precisar de
  mais clientes."
- **Solução/controle**: "Sua oficina no controle. Tudo em um só lugar."

Regras de tom:
- Fale direto com o dono/gestor, em segunda pessoa ("sua oficina", "você").
- Resultado (lucro, tempo, controle) > feature abstrata; sem jargão de software.
- Título curto (2-4 linhas curtas); a explicação vai no subtexto ou na legenda.
- Números só se o usuário fornecer o dado real — nunca invente estatística.

A copy sempre se organiza em três campos: **headline** (título) · **subtext**
(apoio, opcional) · **tag** (barra inferior / CTA).

### Legenda (caption)
1. Gancho (mesma ideia do título, ou complementar)
2. 1-2 frases de contexto/benefício
3. CTA claro ("Teste agora", "Link na bio", "Fale com a gente")
4. Hashtags: marca + nicho, ex. `#LuxAuto #OficinaMecanica #GestaoDeOficina
   #OficinaDigital` + 1-2 do tema

## 4. Gerando a arte — Canva (caminho preferido)

Leia `references/canva.md` **antes de chamar o Canva**. Resumo:
1. Descubra as ferramentas do conector em tempo de execução (busca por
   `canva`/`copy-design`/`generate-design`/`export`). Não dependa de nomes fixos.
2. **Preferido:** reaproveitar peça real da pasta "Lux Auto" → `copy-design` →
   trocar só o texto (regra 0.5).
3. **Fallback IA:** `generate-design` **sem `brand_kit_id`**, com a paleta
   travada na `query` e o `design_type` da regra 0.7 →
   `create-design-from-candidate`.
4. `get-export-formats` + `export-design` (PNG) — **após confirmação** (0.8).
5. Carrossel: repita por slide, mesma direção visual. Numere na entrega.

## 5. Gerando a imagem — local (fallback quando o Canva não está conectado)

Se a busca de ferramentas não retornar nada de Canva, avise que saiu pelo
gerador local (porque o Canva não estava conectado) e ofereça refazer no Canva
quando reconectar. Use `scripts/generate_post.py` (usa a logo real
`assets/logoIco.png` — nunca desenha logo):

```bash
python3 scripts/generate_post.py --config config.json --out post.png
```

`config.json`:

```json
{
  "headline": ["LINHA 1", "LINHA 2", "LINHA 3"],
  "subtext": ["Primeira linha de apoio.", "Segunda linha (opcional)."],
  "tag": "TESTE O LUX AUTO GRATIS",
  "background": "white"
}
```

- `headline`: CAIXA ALTA, 2-4 linhas curtas (a fonte auto-ajusta, mas frases
  curtas ficam melhores).
- `subtext`: opcional, 1-2 linhas.
- `tag`: barra amarela inferior — normalmente o CTA.
- `background`: `white` (padrão), `black` ou `dark`.

Depois de gerar, **sempre abra a imagem** (Read/visualizar) para conferir se o
texto não estourou o card antes de entregar.

## 6. Entrega

- **Via Canva**: link do design (editável) + legenda; se pediu arquivo, o PNG
  exportado também.
- **Via local**: salve imagem + legenda na pasta de trabalho do usuário e
  apresente.

Se o usuário pedir variações, gere 2-3 versões de título e deixe ele escolher —
mais barato do que adivinhar a versão "perfeita". No Canva, isso vira 2-3
gerações/edições do mesmo padrão.
