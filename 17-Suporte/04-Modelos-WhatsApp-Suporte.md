---
titulo: Modelos de Mensagem — Suporte (WhatsApp)
aliases: [Modelos Suporte]
tipo: guia
icp: todos
status: ativo
atualizado: 2026-10-19
---

# Modelos de mensagem — Suporte proativo (WhatsApp)

Cada mensagem: ≤ 80 palavras, 1 pergunta, no máximo 1 emoji, sem "prezado".
Adaptar o tom ao cliente (espelhar o jeito dele falar). Trocar `[colchetes]`.
Nunca mostrar o código Dx interno ao cliente.

## Abertura (cliente chamou)

```
Oi, [Nome]! Sou a assistente virtual da Lux Auto 🔧 Tem humano do time aqui
atrás se preferir. Vou te ajudar com a nota agora. Primeiro: sua oficina é
Simples Nacional/MEI ou Lucro Presumido/Real?
```

## Abertura pró-ativa (nós chamamos primeiro)

```
Oi, [Nome], aqui é da Lux Auto. Vi que [a nota de X foi rejeitada / você
cadastrou um óleo novo] e já separei o que resolve. Posso te explicar rapidinho
como ajustar?
```

## Etapa 2 — diagnóstico (uma pergunta por mensagem)

```
Beleza. O que você tá vendendo nessa nota: peça, óleo ou serviço?
```
```
Entendi. Vende pra dentro do seu estado ou pra outro estado?
```
```
Me manda a nota de compra dessa peça (foto ou XML)? Nela eu já vejo o caminho
certo, sem você precisar entender de código.
```

## Etapa 4 — explicação + cola, por caso

**Peça comum (5102) — Simples/MEI**
```
Peça comum, sem imposto pago antes. Usa CFOP 5102 e CSOSN 102.
Na prática: o imposto sai normal na sua nota. Quer que eu te guie no cadastro
do produto agora?
```

**Peça comum (5102) — Presumido/Real**
```
Peça comum. Usa CFOP 5102 e CST 000 (o 0 é "nacional", o 00 é "tributada").
Quer que eu te guie no cadastro do produto agora?
```

**Peça com ST dentro do estado (5405)**
```
Essa peça já veio com o imposto pago lá atrás pelo fornecedor. Então na sua
venda você não cobra de novo. Usa CFOP 5405 e [CSOSN 500 / CST 060]. Quer que
eu te guie no cadastro?
```

**Peça com ST para outro estado (6404)**
```
Mesma lógica da peça com imposto já pago, só que a venda vai pra outro estado.
Usa CFOP 6404 e [CSOSN 500 / CST 060]. Quer que eu te guie no cadastro?
```

**Lubrificante dentro do estado (5656) — com ANP**
```
Óleo já vem com o imposto pago pela distribuidora. Usa CFOP 5656 e
[CSOSN 500 / CST 060]. Só tem um detalhe: a nota exige o código ANP do óleo.
Já te mando a tabela, tá?
```
→ em seguida, **uma mensagem separada** com o anexo [[03-Fiscal-Tabela-ANP-Lubrificantes]] e:
```
Aqui a tabela ANP. Óleo de motor a gasolina é o 620501001, diesel o 620501002.
Qual óleo você quer cadastrar primeiro?
```

**Lubrificante para outro estado (6656)**
```
Igual ao óleo de dentro do estado, só que pra fora: CFOP 6656 e
[CSOSN 500 / CST 060], com o código ANP. Já te mando a tabela.
```
→ anexo [[03-Fiscal-Tabela-ANP-Lubrificantes]] (1 arquivo) em mensagem separada.

## Etapa 5 — fazer junto

```
Vamos ajustar juntos. Abre o cadastro do produto [nome] e me diz o que tá
aparecendo no campo de tributação.
```
`[CONFIRMAR com Produto: nome exato da tela/menu no Lux Auto antes de citar caminho]`

## Etapa 6 — antecipar

```
Pronto, esse tá certinho 👍 Costuma ter mais produtos com a mesma situação.
Quer que eu revise os outros do seu cadastro?
```
```
Dica: peça sai em nota de produto e mão de obra em NFS-e. Se quiser, te mando
um resumo pra seu contador conferir. Mando?
```

## Etapa 7 — fechamento e follow-up 24h

```
Conseguiu emitir sem rejeição, [Nome]?
```

## Escalada (quando for pro humano/fiscal)

```
Essa parte depende da regra do seu estado, e eu não quero te passar nada
errado. Vou passar pro [Nome do fiscal] com tudo que você me mandou, você não
precisa repetir. Ele te responde até [prazo — CONFIRMAR].
```

## Cliente frustrado (rotular antes de resolver)

```
Entendi, [Nome]. Ficar com nota travada com cliente esperando é ruim mesmo.
Vou resolver isso agora. Me manda o print do erro?
```
