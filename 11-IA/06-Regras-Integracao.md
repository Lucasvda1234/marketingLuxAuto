---
titulo: Regras — Integração de Canais (CRM e Handoff)
tipo: guia
icp: todos
status: ativo
atualizado: 2026-07-16
canal: integracao
---

# Regras de Integração dos Canais

Os 4 canais (WhatsApp, Chat do Site, Instagram, E-mail) precisam conversar
entre si. Sem integração, o cliente conta a mesma história 3 vezes e a Lux
Auto parece amadora. Regras específicas, complementares a
[[01-Diretrizes-para-Agentes]].

## Princípio-mãe

**Um lead = um registro.** Não importa por qual canal ele veio: no CRM
existe **um único perfil** consolidando todo histórico multicanal.

## Canal preferido do cliente (declarado ou inferido)

- Perguntar ao cliente: "qual o melhor jeito de te chamar depois — WhatsApp
  ou e-mail?"
- Se não perguntar, **usar o canal por onde ele iniciou**.
- Nunca mudar de canal sem avisar ("vou te mandar isso por e-mail, ok?").

## Regra dos canais paralelos

**Nunca abrir 2 canais ao mesmo tempo com o mesmo lead.** Não mandar
WhatsApp E e-mail no mesmo dia sobre o mesmo assunto — parece stalker.

Se precisar mudar de canal:
1. Fechar o canal atual ("te mando o material completo por e-mail").
2. Abrir o novo com contexto explícito ("como combinamos no WhatsApp,
   segue o resumo").

## Fluxo natural de canais (topo → fundo)

Instagram (comentário público) → Instagram DM → WhatsApp → Chat do Site
(se precisar de detalhe formal) → E-mail (proposta, documento) → WhatsApp
(assinatura e comemoração).

Cada passagem = mais quente. Nunca voltar a canal frio sem motivo claro
(ex.: comercial ativo em WhatsApp não volta pra Instagram).

## Handoff entre canais (passagem de contexto)

Sempre passar **o pacote de handoff** ao trocar de canal:

- Lead (nome, oficina, cidade)
- ICP identificado
- Dor declarada (Dx + frase original)
- Objeção ouvida (Ox + frase)
- Etapa do funil
- Sentimento
- Última pergunta pendente
- Contexto extra útil

Este pacote está definido em [[01-Diretrizes-para-Agentes]] seção 11.

## Handoff IA → humano (todos os canais)

- Passar o pacote de handoff completo no CRM.
- Avisar o cliente com transparência: "vou chamar [nome] pra continuar por
  aqui — 2 min."
- Nunca deixar cliente no vazio.
- Humano tem **5 min** para assumir; se demorar, IA volta com "estou aqui,
  te ajudo até o [nome] chegar".

## Handoff humano → humano (turno/setor)

Igual: pacote completo + aviso ao cliente. Nunca fazer o cliente
recontar a história.

## Prioridade de canal para tarefas críticas

| Tarefa | Canal preferido | Fallback |
|---|---|---|
| Prospecção fria (outbound) | WhatsApp | E-mail |
| Follow-up de demo | WhatsApp | E-mail |
| Proposta comercial formal | E-mail | WhatsApp com PDF |
| Suporte urgente | WhatsApp | Chat do site |
| Nutrição de conteúdo | E-mail | Instagram |
| Cliente irritado | WhatsApp (voz humana em call se possível) | — |
| Cancelamento | WhatsApp com humano sênior | Ligação |
| Comemoração de fechamento | WhatsApp | — |

## Registro unificado no CRM (obrigatório)

Cada interação em qualquer canal gera 1 evento no CRM com:
- Data/hora, canal, direção (entrada/saída), agente (IA ou nome do humano),
  resumo em 1 linha, tags (dor Dx, objeção Ox, etapa do funil, sentimento).

## Anti-padrões (proibidos)

1. **Duplicar cadência multicanal:** mandar WhatsApp de manhã e e-mail
   à tarde sobre a mesma coisa.
2. **Fazer cliente recontar:** todo canal precisa carregar contexto do
   anterior.
3. **Perder o histórico ao escalar:** humano que recebe conversa "crua"
   perde 5 min e o lead esfria.
4. **Cross-canal sem permissão:** cliente falou por Instagram; a IA não
   pode aparecer no WhatsApp dele sem convite ("posso te chamar lá?").
5. **Opt-out em 1 canal e insistir em outro:** opt-out é do LEAD, não do
   canal. Cliente pediu "para" no WhatsApp = sai também da lista de e-mail
   e Instagram.

## Fim de vida do lead

Se o lead vira cliente: reclassificar no CRM (lead → cliente ativo);
canal preferido pode mudar (agora suporte).
Se vira "não fechou": manter em nutrição de 90 dias apenas via 1 canal
(o preferido dele).
Se opt-out: registrar motivo, remover de TODOS os canais automáticos.

## Ferramentas de integração (contexto operacional)

- Hablla (agente de atendimento atual — base em `_fontes/Base de
  Conhecimento - LuxAuto - Hablla (1).docx`)
- WhatsApp Business API (canal principal)
- CRM (registro unificado — [CONFIRMAR ferramenta em uso com Lucas])
- Meta Business (Instagram + Facebook integrados)
- Ferramenta de e-mail marketing ([CONFIRMAR])

## Métricas próprias

- **% de leads com registro unificado** (idealmente 100%)
- **Taxa de handoff bem-sucedido** (humano assume em < 5 min com pacote
  completo)
- **Nº de conversas cross-canal** por lead até fechamento
- **Canal que mais converte por ICP** (para calibrar investimento)
- **Nº de reclamações "já contei isso"** (indicador de handoff ruim)


## Conexões com o resto da base

- [[CLAUDE-IA]] — índice da pasta (todos os canais)
- [[01-Diretrizes-para-Agentes]] — regra-mãe (obrigatória antes deste arquivo)
- [[06-Regras-Integracao]] — como este canal conversa com os outros
- [[CLAUDE]] — raiz da base
- [[CLAUDE-Regras]] · [[CLAUDE-Dores]] · [[CLAUDE-Objecoes]] · [[CLAUDE-Copywriting]]

## Auto-checagem
- [ ] Lead tem registro unificado no CRM
- [ ] Canal preferido do cliente respeitado
- [ ] Nada de 2 canais paralelos sobre mesmo assunto
- [ ] Handoff com pacote completo ao trocar de canal
- [ ] Opt-out multicanal
- [ ] Fluxo topo→fundo respeitado (não recuar sem motivo)
- [ ] Regras gerais de [[01-Diretrizes-para-Agentes]] respeitadas
