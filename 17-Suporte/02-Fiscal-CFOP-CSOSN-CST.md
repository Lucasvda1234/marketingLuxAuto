---
titulo: Fiscal — CFOP × CSOSN/CST
aliases: [CFOP CSOSN CST]
tipo: guia
icp: todos
status: ativo
atualizado: 2026-10-19
---

# Mapa fiscal — CFOP × CSOSN / CST (peças e lubrificantes)

Uso: etapas 3 e 4 do [[01-Fluxo-Suporte-Proativo]]. **Orientação de enquadramento
mais comum**, não parecer contábil — o contador do cliente valida. Fonte dos
casos: lista passada pelo Lucas (2026-10-19); descrições de CFOP conferidas em
guias públicos (Contmatic, Bling, Trivium, SEF-SC) e **não** em legislação
estadual — por isso a ressalva ao fim.

## Como ler as duas colunas

| Regime do cliente | Campo no cadastro | Exemplo |
|---|---|---|
| Simples Nacional / MEI | **CSOSN** (3 dígitos) | `102`, `500` |
| Lucro Presumido / Lucro Real | **CST** = origem + 2 dígitos | `000`, `060` |

> "Origem" é o 1º dígito do CST. `0` = nacional. Por isso `000` = origem 0 + CST
> 00, e `060` = origem 0 + CST 60. Mercadoria importada muda o 1º dígito
> (`[CONFIRMAR]` caso a caso).

## Tabela principal

| CFOP | Quando é | Simples/MEI (CSOSN) | Presumido/Real (CST) | Explicação de 1 linha p/ o cliente |
|---|---|---|---|---|
| **5102** | Venda **dentro da UF** de peça comprada de terceiros, **sem** ST | **102** | **000** (00 – tributada integralmente) | "Peça comum: o imposto sai na sua nota." |
| **5405** | Venda **dentro da UF** de peça **com ST** (você é o "substituído": o imposto já foi pago antes) | **500** | **060** (60 – ICMS cobrado anteriormente por ST) | "O imposto dessa peça já foi pago lá atrás pelo fornecedor, então você não paga de novo." |
| **6404** | Venda **para outra UF** de peça com ST **já retido anteriormente** | **500** | **060** | "Mesma lógica do 5405, só que a venda vai pra outro estado." |
| **5656** | Venda **dentro da UF** de **lubrificante/combustível** comprado de terceiros, para consumidor final | **500** | **060** | "Óleo já vem com o imposto pago pela distribuidora. **Mas a nota exige o código ANP do produto.**" |
| **6656** | Venda **para outra UF** de lubrificante/combustível comprado de terceiros | **500** | **060** | "Igual ao óleo de dentro do estado, só que pra fora." |

### Casos 5656/6656 — sempre com ANP

1. Enviar [[03-Fiscal-Tabela-ANP-Lubrificantes]] **junto** da explicação (não esperar pedir).
2. O produto no cadastro precisa ter: código ANP (9 dígitos), descrição ANP, NCM
   do lubrificante e a UF de consumo no momento da emissão.
3. Sem ANP a SEFAZ rejeita — por isso a entrega é antes de o cliente tentar
   emitir.

## Como reconhecer o caso (atalho pela nota de compra)

| O que aparece na nota de compra do fornecedor | Conclusão provável |
|---|---|
| Valor de **ICMS ST** destacado (CST 10 / CSOSN 201 ou 202) | Peça com ST → saída **5405** (dentro da UF) ou **6404** (fora) |
| Entrada registrada com CFOP **1403** (mesma UF) ou **2403** (outra UF) | Idem — mercadoria com ST |
| Sem ICMS ST e fornecedor "normal" | Peça comum → saída **5102** |
| Produto é óleo lubrificante/graxa | **5656/6656** + ANP |

## Pontos que o suporte NÃO resolve sozinho (→ escalar)

- **Quais peças têm ST muda por UF e NCM/CEST.** Autopeças costumam estar no
  segmento 01 de CEST (Conv. ICMS 92/2015), mas a lista varia por estado
  `[CONFIRMAR]`. Não afirmar "essa peça tem ST" sem conferir a nota de compra.
- **CSOSN 500 em lubrificante (5656/6656):** é o enquadramento usual quando a
  distribuidora reteve o ICMS-ST. Em fóruns contábeis aparece também dúvida
  entre 500 e 102; **confirmar na nota de compra** (se não veio ST retido, o
  caminho muda) `[CONFIRMAR]`.
- **Venda interestadual (6102/6404/6656) para consumidor final não contribuinte:**
  pode ter **DIFAL** `[CONFIRMAR com contador]`.
- **PIS/COFINS:** lubrificantes têm tratamento monofásico para revendedor no
  regime normal. O CST de PIS/COFINS **não** está mapeado aqui `[CONFIRMAR]`.
- **Devolução, remessa para conserto, garantia, bonificação:** CFOPs diferentes —
  fora desta tabela.
- **Mudança de regime** (Simples → Presumido): escalar ao fiscal.

## Peça × serviço na mesma O.S.

- **Peça** → nota de produto (NF-e/NFC-e), ICMS — usa esta tabela.
- **Mão de obra** → NFS-e, ISS (prefeitura). No item 14.01 da lista de serviços
  (LC 116), as peças empregadas ficam fora do ISS e sujeitas ao ICMS.
- Como cada prefeitura/UF trata a O.S. mista varia `[CONFIRMAR com contador do
  cliente]`.

## Erros comuns que geram ticket

1. Peça com ST cadastrada como 5102/102 → destaca imposto que já foi pago (paga
   duas vezes) ou rejeita.
2. Peça comum cadastrada como 5405/500 → deixa de recolher o ICMS.
3. Lubrificante sem código ANP → rejeição na SEFAZ.
4. Cliente do Presumido usando CSOSN (ou do Simples usando CST) → regime
   trocado no cadastro.
5. Venda para outra UF com CFOP começando em 5 (o 1º dígito é 5 dentro da UF e 6
   fora da UF).
6. Origem errada no CST (`060` vs `160`/`260`…).
