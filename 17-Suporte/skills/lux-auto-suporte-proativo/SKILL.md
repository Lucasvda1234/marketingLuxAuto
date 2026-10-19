---
name: lux-auto-suporte-proativo
description: 'Conduz o atendimento de suporte da Lux Auto (ERP para oficinas mecânicas) de forma PRÓ-ATIVA: em vez de esperar o cliente saber o que perguntar, a gente diagnostica, explica em linguagem de oficina, entrega a resposta pronta (código certo, tabela, passo a passo) e antecipa o próximo problema. Traz o fluxo de 7 etapas e a base fiscal pronta para as dúvidas mais comuns: CFOP 5102, 5405, 6404, 5656 e 6656 com CSOSN 102/500 (Simples Nacional) ou CST 00/60 (Lucro Presumido/Real), incluindo o envio automático da tabela ANP quando o produto é lubrificante. Use esta skill sempre que o assunto for suporte, atendimento a cliente ativo, ticket, dúvida de cliente, rejeição de nota na SEFAZ, dúvida de CFOP/CST/CSOSN/NCM/ANP, cadastro de produto com tributação errada, ou quando pedirem "responde esse cliente", "como atender esse suporte", "monta a resposta pro cliente", "cliente com nota rejeitada" — mesmo sem citar "fiscal" ou "proativo". Para lead novo use o playbook comercial; para conteúdo de redes use lux-auto-posts.'
---

# Lux Auto — Suporte Proativo

Suporte pró-ativo: o cliente descreve o **sintoma**; nós fazemos o **diagnóstico**,
entregamos a resposta pronta e antecipamos o próximo problema. Cliente de oficina
não precisa entender de CSOSN — quem entende somos nós.

Os documentos vivem no setor `17-Suporte/` do vault (fonte da verdade). No
espelho do Cowork eles ficam em `references/` com o mesmo nome. **Leia o que for
preciso na etapa em que estiver:**

| Arquivo | Quando ler |
|---|---|
| `01-Fluxo-Suporte-Proativo.md` | Sempre que abrir um atendimento — as 7 etapas completas, escalada e checklist |
| `02-Fiscal-CFOP-CSOSN-CST.md` | Etapas 3 e 4 — qual CFOP + CSOSN/CST usar, como reconhecer o caso |
| `03-Fiscal-Tabela-ANP-Lubrificantes.md` | CFOP 5656/6656 — enviar ao cliente (1 arquivo por vez) |
| `04-Modelos-WhatsApp-Suporte.md` | Etapas 1 a 7 — mensagens prontas já no limite de 80 palavras |

## Regras inegociáveis

1. **Nunca inventar** código fiscal, número, prazo ou tela do sistema. O que não
   está nos arquivos acima vira `[CONFIRMAR]` e vai ao fiscal/produto.
2. **Não somos contador:** orientamos o enquadramento mais comum; o contador do
   cliente valida (ST muda por UF e NCM).
3. **Linguagem de oficina:** explicação simples primeiro, código depois.
4. **WhatsApp:** ≤ 80 palavras, 1 pergunta por vez, 1 emoji no máximo, nunca
   áudio de IA. Anunciar o anexo antes e mandar **um arquivo por vez**.
5. **Exceção deliberada:** em dúvida fiscal, enviar a tabela (códigos, ANP)
   **sem esperar o cliente pedir**.
6. **IA se identifica** e oferece humano na 1ª mensagem.

## Fluxo em uma linha por etapa

```
GATILHO → 1 REGIME → 2 DIAGNÓSTICO → 3 DECISÃO → 4 EXPLICAR + ENTREGAR
        → 5 FAZER JUNTO → 6 ANTECIPAR → 7 FECHAR E ACOMPANHAR
```

1. **Regime** — 1ª pergunta sempre: Simples/MEI (CSOSN) ou Presumido/Real (CST)? + UF.
2. **Diagnóstico** — peça, óleo ou serviço? dentro ou fora do estado? pedir a
   **nota de compra** (ICMS ST nela = caminho do ST).
3. **Decisão** — árvore: serviço → NFS-e; lubrificante → 5656/6656 + ANP; com ST →
   5405 (dentro da UF) / 6404 (fora); sem ST → 5102.
4. **Explicar + entregar** — 3 linhas (o que é, qual código do caso dele, por quê)
   + cola pronta; lubrificante já leva a tabela ANP.
5. **Fazer junto** — guiar o cadastro/reemissão (nome de menu `[CONFIRMAR]`).
6. **Antecipar** — revisar os outros produtos; peça (NF-e) × serviço (NFS-e);
   oferecer resumo para o contador.
7. **Fechar** — follow-up em 24h, registrar o caso; dúvida repetida ≥ 3x/semana
   vira ajuste no produto e pauta de conteúdo.

## Atalho dos códigos (detalhes e ressalvas em `02-…`)

| CFOP | Caso | Simples/MEI | Presumido/Real |
|---|---|---|---|
| 5102 | Peça comum, dentro da UF | CSOSN 102 | CST 000 |
| 5405 | Peça com ST, dentro da UF | CSOSN 500 | CST 060 |
| 6404 | Peça com ST já retido, para outra UF | CSOSN 500 | CST 060 |
| 5656 | Lubrificante, dentro da UF (**exige ANP**) | CSOSN 500 | CST 060 |
| 6656 | Lubrificante, para outra UF (**exige ANP**) | CSOSN 500 | CST 060 |

## Escalar para humano/fiscal

Mudança de regime · dúvida de MVA/alíquota de ST/DIFAL · rejeição que persiste
depois do código orientado · menção a multa/autuação · produto fora dos casos
mapeados (combustível líquido, importado, devolução, remessa) · cliente
frustrado pela 2ª vez. Passar o resumo completo para o cliente não repetir nada.

## Checklist antes de enviar

- [ ] Regime e UF descobertos?
- [ ] Só o código do caso dele, sem jargão?
- [ ] Lubrificante → tabela ANP enviada?
- [ ] Mensagens ≤ 80 palavras, 1 pergunta?
- [ ] Antecipei o próximo problema?
- [ ] `[CONFIRMAR]` em tudo que não está nos arquivos?
- [ ] Contador validando deixado claro? Follow-up de 24h agendado?
