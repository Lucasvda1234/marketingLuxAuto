---
titulo: Fiscal — Tabela ANP de Lubrificantes
aliases: [Tabela ANP]
tipo: guia
icp: todos
status: ativo
atualizado: 2026-10-19
---

# Tabela ANP — lubrificantes e graxas (para enviar ao cliente)

Uso no [[01-Fluxo-Suporte-Proativo]]: **enviar automaticamente** quando o caso for CFOP **5656** ou **6656**
(lubrificante/combustível). Sem código ANP, a NF-e/NFC-e é rejeitada.

> **Status do conteúdo:** transcrito de um portal de consulta de terceiros
> (buscadorncm.com.br, "Códigos de combustível da NF-e / cProdANP"), que
> reproduz a Tabela de Códigos de Produtos da ANP. A tabela oficial fica no
> **Portal Nacional da NF-e** (aba Documentos → Diversos) e nas tabelas de apoio
> do I-SIMP da ANP (arquivo T012). **Antes de distribuir ao cliente, conferir
> contra a versão vigente** — a tabela foi atualizada (ex.: Informe Técnico
> 2023.001 v1.10, em 11/2024) `[CONFIRMAR versão vigente]`.

## Como usar no cadastro do produto

Informar três coisas no produto lubrificante:

1. **Código ANP** (9 dígitos) — da tabela abaixo.
2. **Descrição ANP** — o texto da coluna "Descrição".
3. **UF de consumo** — preenchida na emissão.

Além do ANP, o produto precisa do **NCM** correto do lubrificante. A tabela ANP
**não** traz NCM, e não há correspondência oficial entre as duas tabelas — o NCM
vem da nota de compra do fornecedor.

## Óleos lubrificantes automotivos (os mais comuns na oficina) — unidade: L

| Código ANP | Descrição | Exemplo de uso na oficina |
|---|---|---|
| **620501001** | CICLO OTTO | Óleo de motor a gasolina/flex (4 tempos) |
| **620501002** | CICLO DIESEL | Óleo de motor diesel (4 tempos) |
| **620501003** | MOTOCICLETAS 4T | Óleo de moto 4 tempos |
| **620502001** | MOTORES 2 TEMPOS | Óleo de moto/roçadeira 2 tempos |
| **620503001** | MULTIFUNCIONAIS (tratores, máquinas agrícolas, construção etc.) | Óleo multifuncional |
| **620504001** | TRANSMISSÃO AUTOMOTIVA (automáticas, manuais e caixas) | Óleo de câmbio / diferencial |
| **620505001** | OUTROS ÓLEOS LUBRIFICANTES AUTOMOTIVOS | Lubrificante automotivo que não se encaixa acima |

## Graxas — unidade: KG

| Código ANP | Descrição |
|---|---|
| **650101003** | GRAXAS DE LÍTIO |
| **650101004** | GRAXAS DE CÁLCIO |
| **650101001** | GRAXAS COM OUTROS ESPESSANTES |
| **650101002** | OUTRAS GRAXAS |

## Outros códigos (usar só se o produto realmente for deste tipo) — unidade: L

| Código ANP | Descrição |
|---|---|
| 620101001 | HIDRÁULICO (óleos lubrificantes industriais) |
| 620101002 | ENGRENAGENS E SISTEMAS CIRCULATÓRIOS (industrial) |
| 620101008 | OUTROS ÓLEOS LUBRIFICANTES INDUSTRIAIS |
| 620601004 | OUTROS ÓLEOS LUBRIFICANTES ACABADOS |

## O que NÃO está nesta tabela

- **Fluido de freio, aditivo de radiador, fluido de arrefecimento:** não
  apareceu código ANP específico na consulta. Em geral não são produtos ANP,
  mas **não afirmar ao cliente** `[CONFIRMAR com fiscal]`.
- **Gasolina, etanol, diesel e demais combustíveis:** têm códigos próprios na
  tabela completa. Oficina raramente revende — escalar ao fiscal.
- **Óleo usado/contaminado** (630101001) e **óleos básicos** (611xxx): não são
  de revenda para consumidor final.

## Regra de ouro para o cliente

> "Sempre que cadastrar um óleo novo, escolhe o código ANP que descreve o uso
> dele (motor a gasolina, diesel, câmbio…). Se ficar em dúvida, me manda a foto
> da embalagem que eu te digo qual é."
