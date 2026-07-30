# Canva — fluxo para gerar a arte (post de venda)

Caminho **preferido** desta skill. Diferente da lux-auto-engagement-posts,
aqui existe um fallback local (`scripts/generate_post.py`) para quando o Canva
não está conectado — ver a última seção. Mesmo assim, quando o Canva estiver
disponível, prefira sempre o Canva: mantém a arte editável pelo usuário.

## 0. Descubra as ferramentas em tempo de execução

Não dependa de nomes fixos de ferramentas — o conector pode mudar de versão.
Procure por ferramentas relacionadas a `canva`, `generate-design`,
`copy-design`, `brand-kit`, `export-design` antes de assumir que alguma existe.
Se a busca não retornar nada de Canva, vá para a seção "Se o Canva não estiver
conectado".

## 1. Confirme o brand kit

`canva_config.json` já traz o `brand_kit_id` da Lux Auto confirmado em
2026-07-14: `kAF2CvJ2XU0`. Não precisa perguntar nem rechecar toda vez — só rode
`list-brand-kits` de novo se a chamada falhar, se o usuário mencionar outro
brand kit, ou se fizer muito tempo desde a última verificação.

> ⚠️ O brand kit **não é confiável para cor**: `kAF2CvJ2XU0` injeta verde-limão
> e título cinza mesmo com "sem verde" na instrução. Para gerar via IA, use
> `generate-design` **sem `brand_kit_id`** e trave a paleta na `query`.

## 2. Método determinístico preferido — reaproveitar arte real (trava a paleta)

Este é o método mais confiável para a cor ficar 100% on-brand:

1. Peça ao usuário o link de uma peça on-brand da pasta "Lux Auto"
   (`FAHPRfJVmwQ`, via `list-folder-items`) — você não enxerga as miniaturas,
   ele enxerga.
2. `copy-design` (duplica sem mexer na original).
3. Troque **só o texto** (verbatim, português correto):
   `start-editing-transaction` → `perform-editing-operations` →
   `commit-editing-transaction`.

> **Permissão de edição:** `copy-design` e `start-editing-transaction` exigem o
> conector em modo **edição**. Só-leitura devolve **"No approval received"**.
> Nesse caso: peça para reconectar o Canva com edição (Configurações →
> Conectores → Canva) **e abrir conversa nova** (a permissão nova costuma valer
> só em sessão nova). Não repita a chamada em loop; explique e siga.

## 3. Fallback por IA — `generate-design`

Se não houver peça-base para reaproveitar, gere via IA, sempre **sem
`brand_kit_id`**, com a paleta travada na `query`:

- `design_type`: `"instagram_post"` (estático/carrossel, 4:5) ou `"your_story"`
  (capa de Reels, 9:16) — ver `canva_config.json`.
- `query` (brief detalhado numa única string — a ferramenta não guarda contexto
  entre chamadas):

  > "Post Instagram de venda para Lux Auto (sistema de gestão para oficinas
  > mecânicas). Fundo branco #FFFFFF (ou preto #141416), título PRETO bold caixa
  > alta centralizado: '[GANCHO DE VENDA EM 2-4 LINHAS CURTAS]'. Subtexto cinza
  > #6E6E74 abaixo: '[1-2 linhas de benefício]'. Destaque/barra em amarelo
  > #FFBA00 com o CTA: '[TESTE AGORA / FALE COM A GENTE]'. Logo oficial da Lux
  > Auto (disco de freio + wordmark LUX AUTO). PROIBIDO verde. Tipografia
  > sans-serif bold, visual limpo, consistente com os posts da marca."

- `user_intent`: descrição curta do que está sendo feito.
- `create-design-from-candidate(job_id, candidate_id)` → `design_id`.

## 4. Exporte

1. `get-export-formats(design_id)` — confirme que `png` está entre os formatos.
2. `export-design(design_id, format={type:"png", ...})` → devolve URL de
   download. Mostre a URL **e** o link editável do design.

## 5. Carrossel = repita por slide

Repita os passos 2-4 uma vez por slide (capa = gancho, meio = argumento/prova,
último = oferta/CTA), mantendo a mesma direção visual. Numere os slides.

## 6. Confirmação antes de exportar/publicar

Gerar e pré-visualizar dentro do Canva não precisa de confirmação. Baixar o
arquivo final e, principalmente, publicar em rede social **exigem confirmação
explícita** do usuário antes de executar.

## Se o Canva não estiver conectado

Diferente da engagement-posts, esta skill **tem** fallback local. Se a busca de
ferramentas não retornar nada de Canva, avise o usuário que saiu pelo gerador
local (porque o Canva não estava conectado) e ofereça refazer no Canva quando
ele reconectar. Use `scripts/generate_post.py` — ver seção 5 do SKILL.md.
