---
name: lux-auto-engagement-posts
description: 'Cria conteudo de Instagram para engajamento da Lux Auto (ERP para oficinas mecanicas): carrosseis com dicas, posts inspiracionais/bastidores e perguntas para os seguidores, usando o metodo gancho, corpo e CTA de engajamento (comentario, salvamento, compartilhamento). Sempre gera a arte no Canva com o brand kit e a paleta reais da Lux Auto - nunca um design generico ou gerado localmente. Use esta skill sempre que o usuario pedir dicas em carrossel, conteudo educativo, post inspiracional, bastidores da oficina/equipe, pergunta pra engajar seguidores, ou qualquer post pensado pra gerar comentario/salvamento - mesmo sem citar "Instagram" ou "Canva", por exemplo "monta um carrossel de dicas pra oficina", "quero engajar nossos seguidores hoje", "cria algo inspiracional pra postar", ou "faz uma pergunta pro pessoal responder". Para copy de venda/conversao direta, prefira a skill lux-auto-posts; esta aqui e focada em conteudo de valor e relacionamento com a audiencia.'
---

# Lux Auto — Conteúdo de Engajamento para Instagram

A Lux Auto é um ERP/sistema de gestão para oficinas mecânicas e centros
automotivos. Esta skill é irmã da **lux-auto-posts**, mas com um objetivo
diferente: em vez de copy de conversão/venda ("teste agora", "conheça o
sistema"), ela produz conteúdo de valor — dicas, bastidores, perguntas —
pensado para gerar comentário, salvamento e compartilhamento. Se o pedido for
claramente promocional/institucional de venda, prefira a lux-auto-posts; se
for "quero engajar meus seguidores", "dá um conteúdo educativo", "bastidores"
ou "carrossel de dicas", use esta aqui.

A arte é criada como **designer profissional**, com **controle total de texto
e cor** (nunca deixando a IA do Canva escrever ou recolorir sozinha), e levada
tanto para o **Canva** quanto para o **Design** — ver seção 0 e seção 5. Isso
é regra explícita desta skill, não preferência.

## 0. Regras obrigatórias (leia primeiro — nasceram de erros reais, têm prioridade)

Estas regras vêm antes de qualquer outra parte da skill. Se algo abaixo
conflitar com as seções seguintes, **o que vale é esta seção**.

### 0.0 Postura: designer profissional
Aja como um **designer profissional**. Cada peça é decidida com intenção
(hierarquia, contraste, respiro, foco), não montada no automático. Aplique os
livros da regra 0.10.

### 0.1 Paleta travada
Cores da Lux Auto — use SOMENTE estas:
- Fundo: **pode ser branco `#FFFFFF`, preto `#141416` ou cinza escuro**
  (ex.: `#1E1E22`). Não precisa ser sempre branco — escolha por peça, sempre
  com contraste alto.
- Título / texto principal: **preto `#141416` em fundo claro; branco `#FFFFFF`
  em fundo escuro** (o título nunca fica cinza, nem "branco no branco").
- Destaque: amarelo `#FFBA00` — em **um único** elemento por peça.
- Texto secundário: cinza `#6E6E74` em fundo claro; cinza claro (ex.:
  `#A6A6AD`) em fundo escuro, para manter a legibilidade.

**Verde é proibido**, assim como qualquer cor fora dessa lista. Todo texto
precisa ter contraste suficiente para ler — se não dá pra ler, está errado.

### 0.2 Português SEMPRE correto (regra crítica)
O texto da arte tem que estar em **português correto** — ortografia, acentuação
e gramática. **Nunca** deixe a IA do Canva escrever/reescrever o texto: ela
erra (ex.: "cliénte volte voltar", acento fora do lugar). Sempre:
- Escreva você mesmo o texto exato e revise antes de colocar na arte.
- Se o usuário mandar a copy, use **exatamente** o que ele mandou (verbatim).
- Prefira métodos onde o texto é digitado literalmente (0.4 e 0.7), não gerado.

### 0.3 Use as logos REAIS da Lux Auto (obrigatório) — nada de logo/ícone inventado
Use SEMPRE os arquivos oficiais em `assets/` — nunca um wordmark digitado à mão
nem um ícone improvisado:
- `assets/logoLuxAuto.svg` — logo colorida (ícone + wordmark), para fundo claro/neutro
- `assets/logoLuxAutoPreto.svg` — logo preta, para fundo claro
- `assets/logoLuxAutoBranco.svg` — logo branca, para fundo escuro
- `assets/logoIco.png` — só o ícone (disco de freio), quando precisar da marca compacta

Escolha a versão pelo contraste do fundo (branca em fundo escuro, preta em fundo
claro). Para embutir a logo num design próprio em SVG, rasterize-a e insira como
`<image>` em **base64** (referência por caminho de arquivo pode não renderizar).
No Canva, use o upload da logo. Nunca invente ícone/enfeite.

### 0.4 Método de criação: controle total + Canva e Design
Crie a arte com **controle total de texto e cor** — nunca via geração
automática de texto/cor do Canva:
- Use o **Design do Claude (Claude Design)** quando ele estiver disponível.
  Num chat comum, em que não dá para abrir o Claude Design, monte o design
  **diretamente** (ex.: SVG/HTML exato) — o essencial é definir texto e cor à
  mão. Dá para conferir o resultado renderizando e visualizando o PNG.
- **Crie também no Canva**: leve o design para o Canva para o ativo viver lá.
  Para subir um arquivo local, o usuário sobe manualmente **ou** use
  `import-design-from-url` / `upload-asset-from-url` com uma URL **pública** —
  **nunca** publique conteúdo privado em host público sem o usuário pedir.

### 0.5 O brand kit do Canva NÃO é confiável para cor
O único brand kit existente (`kAF2CvJ2XU0`) injeta verde-limão e título cinza
no `generate-design`, mesmo com "sem verde" na instrução. **Não confie nele
para a paleta.** Se for gerar via IA (fallback), gere **sem `brand_kit_id`** e
trave a paleta na `query` (hexes da 0.1 + "proibido verde, título com
contraste").

### 0.6 A identidade real está na pasta "Lux Auto"
- Fonte da verdade da marca = pasta **"Lux Auto"** no Canva, id `FAHPRfJVmwQ`
  (via `list-folder-items`).
- O brand template `EAG_nEoXJZQ` (@luxauto.sistemas) **é um e-mail de marketing
  para contadores** — NÃO use como base de post/story/capa.

### 0.7 Método determinístico no Canva: reaproveitar arte real
Quando quiser a peça dentro do Canva com a paleta 100% travada:
1. Peça ao usuário o link da peça on-brand da pasta "Lux Auto" (você não
   enxerga as miniaturas; ele enxerga).
2. Duplique com `copy-design` (a original fica intacta).
3. Troque **só o texto** (verbatim, português correto):
   `start-editing-transaction` → `perform-editing-operations` →
   `commit-editing-transaction`.

### 0.8 Editar/duplicar exige permissão de EDIÇÃO no Canva
`copy-design` e `start-editing-transaction` só funcionam com o conector em modo
**edição**. Só-leitura devolve **"No approval received"**. Nesse caso: peça para
reconectar o Canva com edição (Configurações → Conectores → Canva) **e abrir
conversa nova** (a permissão nova costuma valer só em sessão nova). Não repita a
chamada em loop; explique e siga.

### 0.9 Formato da capa por tipo de post
- Estático / carrossel: 4:5 (1080×1350) — no Canva, `instagram_post`.
- **Capa de Reels / story: 9:16 (1080×1920)** — no Canva, `your_story`. Não use
  4:5 para Reels.

### 0.10 Diretrizes de design (livros — obrigatórias)
- **Design para Quem Não é Designer** — Contraste, Repetição, Alinhamento,
  Proximidade.
- **A Psicologia das Cores** — amarelo como único ponto de atenção; contraste
  forte fundo↔texto; preto/branco = autoridade e clareza.
- **Arquétipos de Marca por Nicho** — tom de especialista confiante, nada
  infantilizado.
- **Roube como um Artista** — use convenções reconhecíveis de capa educacional,
  mas na voz e paleta da marca.

### 0.11 Confirmação antes de exportar/publicar
Exportar o arquivo final e publicar em rede social exigem **confirmação
explícita** do usuário antes de executar.

### 0.12 Fundo: toque de oficina, sutil e on-brand
O fundo não precisa ser liso. Prefira um tratamento **sutil e profissional**
ligado à marca/oficina — por exemplo, uma **marca-d'água do disco de freio** (o
próprio ícone da marca) em baixíssima opacidade (~4-6%) sobre o fundo escuro,
mais um leve gradiente de profundidade. Nada de exagero e nada de foto genérica
de banco de imagens. Regras:
- O motivo é textura de fundo: **nunca compete com o texto** (opacidade baixa,
  posicionado fora do miolo ou muito discreto).
- Mantém a paleta (0.1): cinza/branco faint no motivo; o amarelo continua só no
  elemento de destaque (selo/número/pílula).
- Se o usuário mandar uma **foto real** da oficina, trate-a: dessature/escureça
  e aplique overlay escuro forte para o texto ficar legível — nunca use a foto
  crua com texto por cima sem contraste.

### 0.13 Entregue sempre o Reels/carrossel completo
O padrão desta skill é gerar o **conjunto inteiro**, não só a capa:
- **Capa** (gancho) + **um slide por dica/etapa** + **slide de CTA**, todos no
  mesmo sistema visual (fundo, motivo, logo e **um único elemento amarelo por
  slide**: selo na capa, número grande nas dicas, pílula no CTA).
- Numere os slides na entrega. Para **Reels**, entregue também o roteiro
  (seção 4), além do conjunto de artes.
- Só entregue apenas a capa se o usuário pedir explicitamente.

## 1. Entenda o pedido antes de criar

Antes de escrever qualquer coisa, tenha clareza sobre:

- **Tema**: qual o assunto? (ex.: organização de ordens de serviço, controle
  de estoque de peças, fidelização de cliente, um número/resultado real da
  oficina, uma data comemorativa do setor automotivo)
- **Tipo de conteúdo** — isso muda a estrutura do corpo (seção 3):
  - **Educacional**: dicas práticas, mini tutorial, "como fazer"
  - **Inspiracional**: bastidores da Lux Auto ou de um cliente, a jornada de
    quem tem oficina, um insight
  - **Pergunta aberta**: post curto pensado só para gerar resposta nos
    comentários
- **Formato**: estático, carrossel ou reels/roteiro — ver seção 4
- **Valor oferecido**: o que o seguidor aprende, sente ou resolve ao ver isso?

Se o usuário já deu essas respostas na própria mensagem, não precisa perguntar
de novo — confirme rapidamente só o que ficar ambíguo. É mais barato começar a
gerar e ajustar depois do que travar em perguntas, já que revisar copy e
regenerar no Canva é rápido.

## 2. Identidade visual (mesma da lux-auto-posts — não mude sem o usuário pedir)

| Elemento | Valor |
|---|---|
| Fundo | Branco `#FFFFFF` |
| Texto principal / título | Preto `#141416`, bold, CAIXA ALTA, centralizado |
| Cor de destaque | Amarelo `#FFBA00` |
| Texto secundário | Cinza `#6E6E74` |
| Logo | Arquivos oficiais em `assets/` (ver regra 0.3) — nunca digitar/desenhar à mão |
| Tipografia | Sans-serif bold para título/CTA; regular para texto de apoio |

> **Verde é proibido** — nenhuma cor fora desta tabela, e o título é PRETO
> `#141416`, nunca cinza. Atenção: o brand kit do Canva puxa verde-limão
> indevidamente, então **não confie nele para a cor** (ver regras 0.1 e 0.2).

Manter essa identidade é o que faz o post parecer da Lux Auto em vez de um
design genérico, e é o que garante que um post de engajamento e um post de
venda convivam bem no mesmo feed. Emojis são bem-vindos aqui — mais do que na
lux-auto-posts, que é mais direta/vendedora — mas com moderação: de
preferência ligados ao universo da oficina (🔧🚗✅📋⏱️), cerca de 1 por tópico,
não em toda frase.

## 3. O método: gancho → corpo → CTA de engajamento

### 3.1 Gancho

Abra com uma pergunta, um desafio ou uma frase que gere curiosidade — sempre
partindo da dor ou do dia a dia real de quem toca uma oficina. Alguns padrões
que funcionam:

- **Pergunta de dor**: "Sua oficina vive apagando incêndio em vez de
  crescer?"
- **Desafio**: "Desafio: anota aí quanto tempo sua equipe perdeu hoje
  procurando uma peça."
- **Curiosidade**: "Isso pode ser o motivo de você perder cliente todo mês —
  e nem perceber."
- **Fato/observação**: só use um número ou estatística se o usuário fornecer
  o dado real. Sem dado confirmado, prefira uma observação relatable em vez
  de inventar uma estatística — um número inventado pode virar uma afirmação
  falsa em nome da marca.

Título curto (2-4 linhas curtas); a explicação fica no corpo/legenda, não no
gancho.

### 3.2 Corpo — depende do tipo de conteúdo

**Educacional**: dicas práticas, numeradas, frases curtas, um benefício claro
por item.
Exemplo: "3 dicas pra sua oficina parar de perder ordem de serviço: 1)
Centralize tudo em um sistema só — nada de caderno + WhatsApp + planilha ao
mesmo tempo. 2) Defina um responsável por atualizar o status de cada OS. 3)
Revise as OS em aberto toda sexta."

**Inspiracional**: uma história curta — bastidores da equipe Lux Auto, a
jornada de um dono de oficina, um aprendizado — conectada com a rotina de
quem lê.
Exemplo: "Ontem um cliente nosso comemorou o primeiro mês sem perder nenhuma
OS. Não foi mágica — foi rotina. E rotina a gente ajuda a construir."

**Pergunta aberta**: uma pergunta direta e específica (não genérica demais),
que qualquer dono de oficina consiga responder em uma frase.
Exemplo: "Qual tarefa consome mais tempo da sua semana: orçamento, estoque ou
cobrança?"

### 3.3 CTA de engajamento

Diferente da lux-auto-posts (CTA de conversão, tipo "teste agora"), aqui o
CTA pede uma reação social — escolha só uma por post, porque pedir tudo ao
mesmo tempo (comenta + salva + compartilha + segue) dilui a ação:

- **Comentário**: "Qual dessas você já faz? Conta aqui embaixo."
- **Salvamento**: "Salva esse post pra revisar quando for organizar a
  rotina."
- **Compartilhamento**: "Marca aquele parceiro de oficina que precisa ver
  isso."

### 3.4 Legenda (caption) — montagem final

1. Gancho (o mesmo da imagem, ou complementar a ele)
2. Corpo (a versão completa do tipo de conteúdo escolhido — pode ser mais
   longa e detalhada do que cabe na arte)
3. CTA de engajamento
4. Hashtags: marca + nicho + engajamento, ex. `#LuxAuto #OficinaMecanica
   #GestaoDeOficina #DonoDeOficina` + 1-2 específicas do tema do post

## 4. Formato

> Por padrão, entregue o **carrossel completo** (capa + um slide por dica +
> CTA), no mesmo padrão visual — ver regra 0.13. Faça peça única só se o
> usuário pedir.

- **Foto estática**: 1 design no Canva — gancho na imagem, legenda completa
  no texto do post.
- **Carrossel**: vários slides — capa (gancho + uma deixa tipo "arrasta ➡"),
  1 slide por dica/etapa, último slide com o CTA. Gere um design por slide
  (seção 5), mantendo a mesma direção visual em todos para o carrossel ficar
  coeso.
- **Reels**: esta skill não gera vídeo. Produza o roteiro (texto com
  marcação de tempo: gancho nos 3 primeiros segundos, corpo, CTA final) e,
  se fizer sentido, uma arte de capa estática no Canva.

## 5. Gerando a arte — Canva (obrigatório, sem exceção)

Esta skill **sempre** gera a arte no Canva — não existe fallback local (isso
é o que difere dela da lux-auto-posts). Se o conector do Canva não estiver
disponível na sessão, pare e avise o usuário em vez de produzir a imagem por
outro caminho — ver `references/canva.md`, última seção.

⚠️ **A ordem de preferência é a da seção 0.** Primeiro tente travar a paleta
reaproveitando uma peça real da pasta "Lux Auto" (regras 0.3–0.5): pegue o link
da base com o usuário → `copy-design` → troque só o texto. Só use geração por
IA como **fallback**, e sempre **sem `brand_kit_id`**, com a paleta travada na
`query` (regra 0.2). O passo a passo completo está em `references/canva.md` —
**leia esse arquivo antes de chamar o Canva**. Resumo do fallback por IA:

1. Descubra as ferramentas do conector do Canva em tempo de execução (busca
   por `canva`/`generate-design`). Não dependa de nomes fixos — confirme que
   ainda existem antes de assumir que o Canva está conectado.
2. Use `generate-design` **sem `brand_kit_id`**, com `design_type` conforme a
   regra 0.6 (`instagram_post` para estático/carrossel; `your_story` para capa
   de Reels), e um `query` detalhado com: headline/gancho, subtexto, tag/CTA,
   **a paleta travada** (hexes da 0.1 + "proibido verde, fundo branco liso,
   título preto") e a identidade da seção 2.
3. `create-design-from-candidate` no candidato escolhido.
4. `get-export-formats` + `export-design` para o PNG final (após confirmação).
5. Carrossel = repita os passos 2-4 uma vez por slide, com o mesmo
   direcionamento visual.

Exportar arquivo e, principalmente, publicar em redes são ações que **exigem
confirmação do usuário** antes de executar.

## 6. Entrega

Entregue sempre: o link do design no Canva (editável) + a legenda completa.
Se o usuário pediu o arquivo, entregue também o PNG exportado. Em carrossel,
identifique cada imagem pelo número do slide.

Se o usuário pedir variações, gere 2-3 versões de gancho/copy diferentes —
é mais barato do que tentar adivinhar uma única versão perfeita — e deixe
ele escolher. No Canva isso vira 2-3 gerações a partir do mesmo brand kit.
