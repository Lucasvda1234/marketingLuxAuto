# Canva — fluxo obrigatório para gerar a arte

Esta skill **nunca** cai para geração local de imagem. Se as ferramentas do
Canva não forem encontradas na sessão, pare (ver seção "Se o Canva não
estiver conectado" no final deste arquivo) em vez de improvisar outro
caminho.

## 0. Descubra as ferramentas em tempo de execução

Não dependa de nomes fixos de ferramentas — o conector pode mudar de versão.
Procure por ferramentas relacionadas a `canva`, `generate-design`,
`brand-kit`, `export-design` antes de assumir que alguma existe ou não.

## 1. Confirme o brand kit

`canva_config.json` já traz o `brand_kit_id` da Lux Auto confirmado em
2026-07-14: `kAF2CvJ2XU0`. Não precisa perguntar ao usuário nem rechecar toda
vez — só rode `list-brand-kits` de novo se essa chamada falhar, se o usuário
mencionar um brand kit diferente, ou se fizer muito tempo desde a última
verificação.

## 2. Gere o design

Use `generate-design`:

- `design_type`: `"instagram_post"` (serve tanto para post estático quanto
  para 1 slide de carrossel)
- `brand_kit_id`: `"kAF2CvJ2XU0"`
- `query`: um brief detalhado em uma única string — a ferramenta não guarda
  contexto de chamadas anteriores, então repita tudo que for necessário a
  cada chamada. Inclua o headline/gancho, o subtexto, a tag/CTA e a direção
  visual (para reforçar o brand kit com texto explícito):

  > "Post Instagram para Lux Auto (sistema de gestão para oficinas
  > mecânicas). Fundo branco, título preto bold caixa alta centralizado:
  > '[GANCHO EM 2-4 LINHAS CURTAS]'. Subtexto cinza abaixo: '[1-2 linhas de
  > contexto]'. Destaque em amarelo #FFBA00 com o texto: '[CTA/TAG]'. Logo:
  > disco de freio + wordmark LUX AUTO. Visual limpo, tipografia sans-serif
  > bold, consistente com os posts anteriores da marca."

- `user_intent`: descrição curta do que está sendo feito

Isso devolve um `job_id` e uma lista de candidatos (`candidate_id` +
thumbnail). Se o usuário pediu para "só fazer", escolha o candidato mais
alinhado à identidade visual; se ele quer escolher, mostre as opções.

## 3. Crie o design a partir do candidato

`create-design-from-candidate(job_id, candidate_id)` → devolve um `design_id`
(começa com "D").

## 4. Exporte

1. `get-export-formats(design_id)` — confirme que `png` está entre os
   formatos suportados antes de tentar exportar (nunca assuma).
2. `export-design(design_id, format={type: "png", ...})` → devolve uma URL de
   download. Sempre mostre essa URL ao usuário, além do link editável do
   design no Canva.

## 5. Carrossel = repita por slide

Para carrossel, repita os passos 2-4 uma vez por slide — cada chamada de
`generate-design` com o headline/subtexto/tag daquele slide específico (capa
= gancho, slides do meio = cada dica/etapa, último = CTA), mas mantendo a
mesma direção visual (mesma paleta, mesmo estilo) em todas as chamadas para o
carrossel ficar coeso. Numere os slides na entrega.

## 6. Confirmação antes de exportar/publicar

Gerar e pré-visualizar designs dentro do Canva não precisa de confirmação.
Já baixar o arquivo final e, principalmente, publicar em uma rede social
conectada são ações voltadas ao usuário — confirme antes de executar,
mesmo que o pedido original pareça implicar isso.

## 7. Alternativa — reaproveitar o template exato

Existe um brand template real da Lux Auto no Canva (`@luxauto.sistemas`, id
`EAG_nEoXJZQ`), mas ele **não** tem campos de autofill configurados
(`get-brand-template-dataset` retorna `{}`). Se o usuário pedir
especificamente para reaproveitar esse layout exato em vez de gerar um
design novo via IA:

1. `create-design-from-brand-template(brand_template_id="EAG_nEoXJZQ")`
2. Inspecione o design resultante (`get-design-content` / `get-design-pages`)
   para achar os elementos de texto editáveis.
3. `start-editing-transaction` → `perform-editing-operations` (substituir os
   textos) → `commit-editing-transaction`.

Esse caminho é mais manual e frágil do que `generate-design` (não tem
autofill de um campo só) — prefira `generate-design` a menos que o usuário
insista nesse template específico.

## Se o Canva não estiver conectado

Se a busca de ferramentas não retornar nada de Canva (`generate-design`,
`list-brand-kits` etc. não existem na sessão), **pare**. Diga ao usuário que
esta skill exige o Canva conectado (Configurações > Conectores) e pergunte
se ele quer conectar agora. Não gere uma imagem por conta própria como
substituto — ao contrário da lux-auto-posts, esta skill não tem fallback
local, por pedido explícito de quem a criou.

---

## Regras obrigatórias (aprendizados de uma sessão real — 2026-07-14)

Estas notas têm prioridade sobre o passo a passo acima. Ver também a seção 0 do SKILL.md.

1. **Paleta travada:** só branco `#FFFFFF` (fundo), preto `#141416` (título — nunca cinza), amarelo `#FFBA00` (um único destaque), cinza `#6E6E74` (texto pequeno). **Verde é proibido.**
2. **Brand kit não é confiável para cor:** `kAF2CvJ2XU0` injeta verde-limão e título cinza mesmo com "sem verde" na query. Para gerar via IA, use `generate-design` **sem `brand_kit_id`** e trave a paleta na query (hexes + "proibido verde, fundo branco, título preto").
3. **Fonte da verdade = pasta "Lux Auto"** (`FAHPRfJVmwQ`, via `list-folder-items`). O brand template `EAG_nEoXJZQ` é um **e-mail de marketing para contadores** — não usar como base de post/story/capa.
4. **Método determinístico preferido (trava a paleta de verdade):** peça ao usuário o link da peça on-brand da pasta → `copy-design` (duplica sem mexer na original) → `start-editing-transaction` → `perform-editing-operations` (troca só o texto) → `commit-editing-transaction`. IA é fallback.
5. **Permissão de edição:** `copy-design` e `start-editing-transaction` exigem conector com acesso de **edição**. Só-leitura devolve **"No approval received"**. Nesse caso: reconectar o Canva com edição **e abrir conversa nova** (a permissão nova costuma valer só em sessão nova). Não repita a chamada em loop.
6. **Formato:** capa de Reels/story = `your_story` (9:16, 1080×1920); estático/carrossel = `instagram_post` (4:5).
7. **Ambiente:** não é possível acionar Claude Design/Claude Code de dentro do chat.

### Atualização (2026-07-14, v2) — regras gerais adicionais

Ver a **seção 0 do SKILL.md** (autoritativa). Resumo do que mudou além do Canva:
- **Português sempre correto**, nunca gerado/reescrito pela IA do Canva (que erra). Escreva e revise; use a copy do usuário verbatim.
- **Fundo** pode ser branco, preto ou cinza escuro (não só branco), sempre com contraste; título preto em fundo claro, branco em fundo escuro; nunca "branco no branco".
- **Sem ícones sem sentido** — só texto + wordmark quando em dúvida.
- **Método de criação:** controle total de texto/cor via Design do Claude (ou, em chat comum, SVG/HTML montado direto) **e** também no Canva (levar o ativo pro Canva por upload/import com URL pública; nunca publicar conteúdo privado em host público).
- Postura de **designer profissional** e os 4 livros como diretriz fixa.
