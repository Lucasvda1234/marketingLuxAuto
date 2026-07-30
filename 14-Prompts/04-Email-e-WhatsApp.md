---
titulo: Prompt — E-mail e WhatsApp
tipo: prompt
icp: todos
status: ativo
atualizado: 2026-07-16
---

# Prompt — E-mail e WhatsApp

Leia antes (nesta ordem):
- [[CLAUDE]] — regras nº 1, fatos permitidos, formato padrão
- [[CLAUDE-Regras]] — 10 regras, tom, terminologia
- [[CLAUDE-ICP]] + 05-ICP/<arquivo do ICP alvo>
- [[CLAUDE-Dores]] + 06-Dores/<arquivo do ICP>
- [[CLAUDE-Objecoes]] + 07-Objecoes/<arquivo do ICP>
- [[CLAUDE-JTBD]] + 04-JTBD/00-Mapa-JTBD-por-ICP.md
- [[CLAUDE-Copywriting]] — 03-CTAs e 04-Provas
- [[CLAUDE-Livros|07-Negocie-Como-Se-Sua-Vida-Dependesse-Disso]] — perguntas orientadas ao NÃO em follow-up

Tarefa: escrever uma SEQUÊNCIA (não 1 mensagem) de e-mail e/ou WhatsApp para
a Lux Auto. Sequência = 3 a 5 toques com cadência definida.

## Parâmetros (obrigatórios)
- ICP: <oficinas-mecanicas | auto-centers | mei-reparadores>
- Canal(is): <e-mail | whatsapp | ambos-orquestrados>
- Objetivo: <nutricao-topo | nutricao-meio | follow-up-demo | reativacao-frio | boas-vindas-onboarding | cobranca-trial | pedido-indicacao>
- Contexto do lead (obrigatório):
  - Fonte: <inbound-conteudo | indicacao | outbound | trial-app>
  - Quanto tempo desde o último contato: <dias>
  - Última interação registrada: <ex.: "agendou demo dia X e não apareceu">
  - Dor confirmada em algum contato anterior (Dx se souber): <ou "não confirmada">
  - Nome do lead: <ou "não temos">
- Quem assina: <nome real da pessoa do time — ex.: "Lucas, time Lux Auto"> (NUNCA assinar "Lux Auto Comercial")

## Antes de escrever, decida
1. **Dor** provável do ICP (06-Dores) — mesmo sem confirmação, escolher a mais frequente do perfil.
2. **JTBD** relacionado — usar para escrever o benefício, não a feature.
3. **Objeção** mais provável do 07-Objecoes/<ICP> para o momento (follow-up: "vou pensar"; frio: "sou pequeno demais"; trial: "não tive tempo de usar").
4. **Prova oficial** de 08-Copywriting/04 que sustenta 1 afirmação da sequência.
5. **Definir cadência** da sequência (padrão sugerido abaixo — ajustar por objetivo):
   - Follow-up demo: D+1 · D+3 · D+7 (último com pergunta orientada ao NÃO) · D+14 (breakup)
   - Nutrição: 1x/semana com conteúdo, sem pitch nos 3 primeiros
   - Reativação frio: D+0 · D+4 · D+9 (breakup)
   - Boas-vindas onboarding: D+0 · D+2 · D+5 · D+14
   - Cobrança trial: 2 dias antes de expirar · dia da expiração · D+3 pós-expiração

## Entregue nesta ordem exata

### 1. ENQUADRAMENTO
- ICP · Dor (Dx) · JTBD · Objeção antecipada · Prova · Objetivo · Cadência definida

### 2. SEQUÊNCIA — Toque a toque

Para CADA toque da sequência, entregar:

**Toque N — [canal] — [D+X dias]**

Se E-MAIL:
- Assunto (≤ 45 caracteres, fórmula 4U ou pergunta)
- Pré-header (≤ 90 caracteres — o texto que aparece ao lado do assunto no inbox; NÃO repete o assunto, complementa)
- Corpo (≤ 150 palavras): tom de gente escrevendo pra gente, primeira linha carrega peso, parágrafos ≤ 2 linhas, sem "prezado", sem HTML enfeitado
- Assinatura: nome real + cargo curto + link Lux Auto
- CTA único (link com UTM sugerido: utm_source=email&utm_campaign=<slug>&utm_content=toque<N>)
- Rodapé com opt-out obrigatório: "Se preferir não receber mais, é só responder 'sair' — sem ressentimento."

Se WHATSAPP:
- Mensagem (≤ 80 palavras, ≤ 4 linhas visuais no celular)
- Horário sugerido de envio (janela civil 9h–19h, evitar hora do almoço; nunca fim de semana em prospecção)
- 1 pergunta específica no final (nunca "tudo bem?"; sempre pergunta que abre conversa: "conseguiu ver o orçamento que te mandei?")
- Se toque final: pergunta orientada ao NÃO (Voss) — "faz sentido desistir de organizar a gestão da oficina esse ano?"

### 3. LÓGICA DE SAÍDA (o que faz o lead sair da sequência)
- Resposta positiva → parar a régua, encaminhar a humano
- Resposta negativa/opt-out → parar e registrar motivo
- Sem resposta ao último toque → parar e mover para nutrição de 90 dias

### 4. VARIAÇÃO A/B DO PRIMEIRO TOQUE
- Testar UMA variável (assunto OU primeira linha, nunca as duas)
- Hipótese clara ("assunto de curiosidade vs. assunto direto")
- Métrica de decisão (taxa de abertura para e-mail; taxa de resposta para WhatsApp)

### 5. VALIDAÇÃO FINAL (marcar cada item)
- [ ] Cadência realista (nunca 2 toques no mesmo canal em <48h)
- [ ] Prova oficial de 08-Copywriting/04 citada em pelo menos 1 toque
- [ ] Objeção antecipada abordada em pelo menos 1 toque, sem soar defensivo
- [ ] Assinatura com nome REAL (nunca "Equipe" ou "Lux Auto Comercial")
- [ ] E-mail tem opt-out claro em todo toque
- [ ] WhatsApp respeita janela civil (9h–19h, dias úteis para prospecção)
- [ ] Cada mensagem tem UM CTA único
- [ ] Toque final da sequência é pergunta orientada ao NÃO (se aplicável)
- [ ] Zero "prezado", "esperamos que esteja bem", "gostaria de reforçar" — soa CRM
- [ ] Zero termos proibidos (SaaS, ERP com cliente, workflow, otimizar, lead, funil, ticket-como-chamado)
- [ ] Zero números fora do CLAUDE.md · zero promessa garantida
- [ ] "Lux Auto" (duas palavras) · "O.S." com pontos · "R$ 189,90" (vírgula)
- [ ] Se o lead é MEI: nunca oferecer módulo avançado — só OficinaMEI
- [ ] Lógica de saída definida (o que para a régua)
- [ ] Assunto ≠ pré-header (não repetir) · pré-header adiciona contexto

Reprovou em qualquer item → reescreva antes de me entregar.