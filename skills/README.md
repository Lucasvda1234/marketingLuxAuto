# Skills da Lux Auto (Cowork)

Skills de conteúdo da Lux Auto, versionadas aqui como **fonte da verdade**. O
diretório de skills do app Cowork é apenas um **espelho** deste repositório.

## As skills

| Skill | Para quê |
|---|---|
| `lux-auto-posts` | Post de Instagram com foco em **venda/conversão** (imagem + legenda). Canva (método determinístico) com fallback local (`scripts/generate_post.py`). |
| `lux-auto-engagement-posts` | Conteúdo de **valor/engajamento** (dicas, carrossel, bastidores, perguntas). Sempre Canva, sem fallback local. |
| `lux-auto-radar-semanal` | Orquestra o pacote de conteúdo da **semana** (post, carrossel, reel, stories) on-brand. |
| `lux-auto-suporte-proativo` | **Suporte** a cliente ativo (fluxo pró-ativo + base fiscal). **Mora em `17-Suporte/skills/`**, junto dos documentos que ela usa; o `sync-skills.ps1` espelha e copia os `.md` do setor para o `references/`. Não é skill de conteúdo — não usa Canva nem identidade visual. |

As 3 skills de conteúdo (as que ficam nesta pasta) seguem a identidade real: fundo branco/preto/cinza (com contraste), título
`#141416`/`#FFFFFF`, destaque amarelo `#FFBA00`, **verde proibido**, logos reais
em `assets/`, português sempre correto.

## Fluxo padrão: sempre pegar do repositório

1. **Fonte da verdade:** este repositório (`marketingLuxAuto`), pasta `skills/`.
2. **Antes de usar as skills**, rode o sync — ele faz `git pull` (confirma se
   houve alteração) e espelha as skills no diretório ativo do Cowork:

   ```powershell
   powershell -ExecutionPolicy Bypass -File scripts\sync-skills.ps1
   ```

3. Ao **melhorar uma skill**, edite aqui (ou edite no Cowork e copie de volta
   para `skills/`), faça commit e push. Nunca deixe a correção só no diretório
   local do Cowork — ele é descartável.

## Automação (pull antes de executar)

Um hook do Claude Code pode rodar o sync automaticamente antes de qualquer skill
`lux-auto-*` — ver `.claude/settings.json` (chave `hooks`) e o script acima.
