---
titulo: Regras — E-mail
tipo: guia
icp: todos
status: ativo
atualizado: 2026-07-16
canal: email
---

# Regras do Canal — E-mail

E-mail na Lux Auto é para **comunicação assíncrona e documentada** (propostas,
follow-ups formais, nutrição, onboarding). Não substitui WhatsApp para
conversa. Regras específicas, complementares a [[01-Diretrizes-para-Agentes]].

## Contexto do canal

- Quem está do outro lado: dono de oficina que abre e-mail 1-2x/dia,
  geralmente à noite ou no início do expediente.
- Cultura: mais formal que WhatsApp, mas sem burocracia.
- Espera profissionalismo. Não espera resposta em segundos.

## SLA de resposta

- Horário comercial: **≤ 2h úteis**.
- Regra dos 24h: nenhum e-mail sem resposta em 24h úteis.

## Estrutura obrigatória

Todo e-mail tem 4 partes:

1. **Assunto (≤ 45 caracteres):** fórmula 4U (Útil, Urgente, Único,
   Ultra-específico). Nunca começar com "Re:" recurring, "Urgente!", ou
   "Prezado".
   - Bom: "Sobre o orçamento da sua oficina"
   - Ruim: "Contato Lux Auto Comercial - Follow-up nº 3"
2. **Pré-header (≤ 90 caracteres):** complementa o assunto (aparece ao lado
   dele no inbox). Nunca repetir o assunto.
   - Assunto: "Sobre o orçamento da sua oficina"
   - Pré-header: "Aquele modelo que economiza 2h por semana"
3. **Corpo (≤ 150 palavras):** gancho na 1ª linha, parágrafos ≤ 2 linhas,
   1 CTA único.
4. **Assinatura:** nome REAL + cargo + link Lux Auto + opt-out.

## Regras de conteúdo

- **Zero "prezado" ou "esperamos que esteja bem"** — soa CRM.
- **Zero "conforme conversamos" no primeiro contato** — obvio, não precisa.
- **Máximo 1 link** por e-mail (mais confunde e reduz clique).
- **Zero anexo pesado** sem aviso prévio; usar link do documento.
- **UTM obrigatório** em todo link:
  `utm_source=email&utm_medium=<tipo>&utm_campaign=<slug>`.
- **Imagem/HTML enfeitado**: evitar em e-mail comercial 1:1 (parece
  newsletter e cai em promoções). Newsletter formal pode ter template
  próprio, mas comunicação de vendas = texto puro.

## Opt-out obrigatório (LGPD)

Todo e-mail — automatizado ou disparado por humano em régua — precisa ter:
"Se preferir não receber mais, é só responder 'sair' — sem ressentimento."
Cliente que responde "sair" = remover do CRM imediatamente e nunca mais
enviar automático.

## Tom por objetivo

| Objetivo | Tom |
|---|---|
| Nutrição (topo) | Educativo, sem pitch, valor no corpo |
| Follow-up de demo | Direto, referencia o que foi conversado, próximo passo claro |
| Reativação (frio) | Curto, curioso, pergunta orientada ao NÃO no último |
| Boas-vindas onboarding | Caloroso, com nome do implantador, próximos passos |
| Cobrança de trial | Amigável, valor + urgência sem chantagem |
| Pedido de indicação | Agradecido, específico ("quem você conhece que...") |

## Erros comuns

- Assunto genérico ("Contato Lux Auto") = taxa de abertura despenca
- Pré-header repete o assunto = perde chance de vender o clique
- Corpo com 3 CTAs diferentes = cliente não clica em nenhum
- Assinatura "Equipe Lux Auto Comercial" = cai em spam ou é ignorada
- Envio em segunda 8h ou sexta 17h = pior janela
- Régua sem opt-out = risco LGPD real

## Boa janela de envio

- **Terça e quarta, 8h30-9h30**: pico de abertura (dono checando e-mail
  antes do dia começar)
- **Terça e quinta, 14h-15h**: 2ª melhor janela
- **Evitar**: segunda 8h (fila do fim de semana), sexta pós-16h, fins de
  semana em prospecção

## Handoff pro humano

Se e-mail vira conversa longa (3+ trocas), migrar para WhatsApp:
"Melhor a gente continuar por WhatsApp — respondo mais rápido por lá.
Manda um oi no [número]?"

## Métricas próprias

- Taxa de abertura por assunto · taxa de clique por CTA · taxa de resposta
  por régua · taxa de opt-out · bounces técnicos (validar lista) ·
  reclamações de spam (crítico: > 0.1% já é problema)


## Conexões com o resto da base

- [[CLAUDE-IA]] — índice da pasta (todos os canais)
- [[01-Diretrizes-para-Agentes]] — regra-mãe (obrigatória antes deste arquivo)
- [[06-Regras-Integracao]] — como este canal conversa com os outros
- [[CLAUDE]] — raiz da base
- [[CLAUDE-Regras]] · [[CLAUDE-Dores]] · [[CLAUDE-Objecoes]] · [[CLAUDE-Copywriting]]

## Auto-checagem
- [ ] Assunto ≤ 45 caracteres, sem "prezado", com fórmula 4U
- [ ] Pré-header ≤ 90 caracteres, diferente do assunto
- [ ] Corpo ≤ 150 palavras, 1 CTA único
- [ ] Assinatura com nome REAL
- [ ] Opt-out presente
- [ ] Link com UTM
- [ ] Janela de envio adequada
- [ ] Regras gerais de [[01-Diretrizes-para-Agentes]] respeitadas
