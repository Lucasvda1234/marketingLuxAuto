---
titulo: Fluxo de Suporte Proativo
aliases: [Suporte Proativo, Fluxo de Atendimento Suporte]
tipo: playbook
icp: todos
status: ativo
atualizado: 2026-10-19
---

# Fluxo de Suporte Proativo

Suporte aqui não é "responder o que perguntaram". É **resolver o problema que o
cliente tem**, mesmo quando ele não sabe nomear o problema. O dono de oficina
sabe consertar carro, não sabe o que é CSOSN — e não precisa saber. Quem sabe
somos nós.

**Princípio:** o cliente descreve o sintoma ("a nota rejeitou", "o sistema não
deixa emitir"); nós fazemos o diagnóstico, entregamos a resposta pronta e já
deixamos preparado o que ele vai precisar a seguir.

- **Dono:** Suporte / Customer Success
- **Cadência:** a cada ticket + monitoramento contínuo (gatilhos pró-ativos)
- **Canal-mãe:** WhatsApp — ver [[02-Regras-WhatsApp|Regras do WhatsApp]]
- **Contexto da dor:** [[17-Documentos-Fiscais|JTBD 17 — Documentos Fiscais]]

## Regras que valem sempre

1. **Nunca inventar** código fiscal, número, prazo ou funcionalidade. O que não
   está nesta pasta ou na base vira `[CONFIRMAR]` e vai para o fiscal/produto
   antes de responder (regra nº 1 do [[CLAUDE]]).
2. **Não somos contador.** Orientamos o enquadramento mais comum e deixamos
   claro que o contador da oficina valida (a regra de ST muda por UF e NCM).
   Nunca prometer "isso nunca vai rejeitar".
3. **Linguagem de oficina, sem jargão.** Código fiscal só aparece depois da
   explicação simples, nunca antes. Usar o Dx de `06-Dores/` internamente,
   nunca mostrar ao cliente.
4. **Canal WhatsApp** segue [[02-Regras-WhatsApp]]: ≤ 80 palavras por mensagem,
   1 pergunta por vez, no máximo 1 emoji, nunca áudio de IA, nome do cliente na
   1ª resposta.
5. **Exceção deliberada (decisão do Lucas):** em dúvida fiscal, a gente **envia
   o material sem esperar o cliente pedir** (tabela de códigos, tabela ANP). A
   regra do WhatsApp continua valendo no resto: anunciar o anexo antes ("já te
   mando a tabela"), **um arquivo por vez**, nunca três de uma vez.
6. **IA se identifica** na 1ª mensagem e oferece humano
   ([[01-Diretrizes-para-Agentes]]).

## O fluxo (7 etapas)

```
GATILHO → 1 REGIME → 2 DIAGNÓSTICO → 3 DECISÃO → 4 EXPLICAR + ENTREGAR
        → 5 FAZER JUNTO → 6 ANTECIPAR → 7 FECHAR E ACOMPANHAR
```

### Gatilhos (o que abre o fluxo)

| Gatilho | Exemplo de como o cliente fala |
|---|---|
| Rejeição SEFAZ | "deu erro na nota", "rejeição 5xx/3xx" |
| Dúvida de enquadramento | "qual CFOP uso pra isso?" |
| Cadastro de produto | "o sistema pede um tal de CSOSN" |
| Medo de errar | "não sei se posso emitir assim" |
| **Pró-ativo (nosso)** | cliente novo no onboarding, produto de lubrificante cadastrado sem ANP, lote de rejeições na mesma UF |

Se o gatilho é nosso (monitoramos rejeições/cadastros), **a gente chama
primeiro** — não espera o ticket.

### Etapa 1 — Descobrir o regime (sempre a 1ª pergunta)

Todo código fiscal tem **duas colunas**. Sem saber a coluna, qualquer resposta
pode estar errada.

> "Pra eu te passar o código certo: sua oficina é **Simples Nacional/MEI** ou
> **Lucro Presumido/Real**? Se não souber, me manda o CNPJ que eu confiro."

- Simples/MEI → usa **CSOSN** (3 dígitos: 102, 500…)
- Lucro Presumido/Real → usa **CST** (origem + 2 dígitos: `000`, `060`…)
- Pegar também a **UF** (a ST depende do estado).

### Etapa 2 — Diagnóstico sem exigir conhecimento fiscal

Não perguntar "qual NCM?". Perguntar em linguagem de balcão, **uma por vez**:

1. "O que você tá vendendo nessa nota? (peça, óleo, serviço…)"
2. "Vende pra dentro do seu estado ou pra fora?"
3. "Me manda a **nota de compra** (ou o XML) dessa peça?"

**Atalho que resolve a maioria dos casos:** a nota de compra do fornecedor
entrega a resposta. Se nela aparece **valor de ICMS ST** (ou a mercadoria
entrou com CFOP 1403/2403), a peça é de **substituição tributária** — e a saída
segue o caminho do ST. Se o cliente mandar print do erro ou do cadastro, não
pedir de novo o que já está no print.

### Etapa 3 — Decisão (árvore)

```
É serviço (mão de obra)? ─────────────► NFS-e (ISS) — fora desta árvore
│
É peça/produto?
├─ Lubrificante ou combustível? ─► 5656/6656  (+ ANP obrigatório)
├─ Veio com ICMS-ST na compra?
│     ├─ Venda dentro da UF ──────► 5405
│     └─ Venda para outra UF ─────► 6404
└─ Não é ST (tributada normal)
      ├─ Dentro da UF ────────────► 5102
      └─ Para outra UF ───────────► 6102  [CONFIRMAR DIFAL com contador]
```

Mapa completo por regime: [[02-Fiscal-CFOP-CSOSN-CST]].

### Etapa 4 — Explicar em 3 linhas e entregar a "cola"

Estrutura fixa da explicação (cliente leigo):

1. **O que é** (1 frase, analogia de oficina).
2. **Qual código usar no caso dele** (só o dele, não a tabela inteira).
3. **Por quê** (1 frase) — para ele aprender e parar de abrir ticket.

Depois, **entregar a cola pronta**: o card com o CFOP + CSOSN/CST do caso dele
para copiar no cadastro. Mensagens prontas: [[04-Modelos-WhatsApp-Suporte]].

Se o produto é **lubrificante/combustível** (CFOP 5656/6656): enviar
**automaticamente** a tabela ANP junto da explicação —
[[03-Fiscal-Tabela-ANP-Lubrificantes]]. Sem o código ANP a nota rejeita, então
entregar antes de o cliente tentar emitir.

### Etapa 5 — Fazer junto (não só dizer)

Cliente leigo trava no "onde eu clico". Conduzir o ajuste no cadastro do produto
passo a passo e, se ele permitir, **acompanhar a reemissão** (acesso remoto ou
chamada). Caminho exato de menu no Lux Auto: `[CONFIRMAR com Produto]` — não
inventar nome de tela.

### Etapa 6 — Antecipar o próximo problema

Antes de encerrar, perguntar uma coisa que ele não perguntou:

- "Quer que eu revise os **outros produtos** do seu cadastro com essa mesma
  situação? Costuma ter mais de um com o mesmo erro."
- Se vende peça **e** serviço na mesma O.S.: lembrar que peça sai em nota de
  produto (ICMS) e mão de obra em NFS-e (ISS) — `[CONFIRMAR com contador do
  cliente]` como a prefeitura dele trata.
- Se é a 1ª vez com lubrificante: "Já te deixei a tabela ANP — sempre que
  cadastrar óleo novo, usa ela."
- Sugerir alinhar com o contador: "Se quiser, te mando um resumo pra mostrar pro
  seu contador conferir."

### Etapa 7 — Fechar e acompanhar

- Confirmar resolução com o cliente ("emitiu certinho?") — não encerrar no
  silêncio.
- **Follow-up em 24h** (1 mensagem): "Conseguiu emitir sem rejeição?"
- Registrar: regime, UF, CFOP/CSOSN/CST usado, produto, se ANP foi enviada.
- **Loop de melhoria:** dúvida que se repetir ≥ 3 vezes na semana vira (a)
  ajuste/alerta no produto e (b) pauta de conteúdo (carrossel "erros fiscais
  mais comuns" — JTBD 17).

## Quando escalar para humano/fiscal (não resolver sozinho)

- Mudança de regime tributário do cliente (Simples → Presumido).
- Dúvida de **MVA / alíquota de ST / DIFAL** — depende de UF e NCM.
- Rejeição que se repete depois de aplicar o código orientado.
- Cliente fala em multa, autuação ou notificação do fisco.
- Produto fora dos casos mapeados (combustível líquido, GNV, importado,
  devolução, remessa para conserto).
- Cliente frustrado pela 2ª vez no mesmo assunto.

Ao escalar: dizer ao cliente quem assume e em quanto tempo, e passar o resumo
completo (regime, UF, nota, print) para ele **não repetir nada**.

## Checklist de qualidade

- [ ] Descobri o regime (Simples vs Presumido/Real) e a UF?
- [ ] O código que passei é só o do caso dele, explicado sem jargão?
- [ ] Se é lubrificante/combustível, enviei a tabela ANP (1 arquivo por vez)?
- [ ] Cada mensagem ≤ 80 palavras e com 1 pergunta?
- [ ] Antecipei o próximo problema (revisar outros produtos / peça vs serviço)?
- [ ] Marquei `[CONFIRMAR]` em tudo que não está na base?
- [ ] Deixei claro que o contador valida?
- [ ] Agendei o follow-up de 24h e registrei o caso?

## Indicadores

- Tempo até a 1ª resposta e até a resolução, por ticket fiscal.
- % de tickets resolvidos na 1ª conversa.
- Reincidência: mesmo cliente, mesma dúvida em 30 dias.
- Rejeições SEFAZ por cliente antes/depois do atendimento.
- % de casos com follow-up de 24h feito.

Consolidar em [[05-Metricas-e-KPIs]].

## Erros comuns

- Começar pelo código fiscal em vez de pela explicação simples.
- Passar a tabela inteira para o cliente leigo (passar só o caso dele).
- Esperar o cliente pedir a tabela ANP.
- Resolver e sumir: sem follow-up, o erro reaparece no próximo produto.
- Prometer "não rejeita mais" — a regra muda por UF.

## Relacionados

[[02-Fiscal-CFOP-CSOSN-CST]] · [[03-Fiscal-Tabela-ANP-Lubrificantes]] ·
[[04-Modelos-WhatsApp-Suporte]] · [[05-Playbook-CS-Farmer]] ·
[[04-Playbook-Onboarding]] · [[17-Documentos-Fiscais]]
