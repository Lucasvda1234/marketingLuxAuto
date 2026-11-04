---
titulo: Concorrente — qrcar.online
tipo: guia
icp: todos
status: ativo
atualizado: 2026-11-04
---

# qrcar.online

> **Uso interno.** Esta ficha serve para posicionamento e estratégia. Pela regra de
> `../02-Regras/`, nunca citar ou criticar a qrcar pelo nome em conteúdo público.

**Resumo:** etiqueta QR no para-brisa com o histórico de manutenção do carro e uma
IA de pós-venda que avisa a oficina (ou o cliente, pelo WhatsApp) quando é hora de
voltar. O produto é **gratuito para a oficina**, sem mensalidade e sem fidelidade, e
não tem receita visível. Eles se posicionam como "não vendemos sistemas": não brigam
com o ERP, ficam por cima dele.

Pesquisa feita em 2026-11-04. Fontes ao final. **Tudo o que é fato** está nas
seções 1 a 4. **Tudo o que é inferência** está na seção 5 e está marcado como hipótese.

## 1. Produto

| Peça | Como funciona |
|---|---|
| Etiqueta QR no para-brisa | Substitui a etiqueta de troca de óleo. O dono escaneia sem app e vê o que foi feito, as próximas checagens e o argumento de "carro com histórico vale até 15% mais". |
| IA "Rudi" | A oficina **só sobe a O.S.** (anexo). A IA lê, monta o histórico e sugere as checagens futuras. Funciona com qualquer ERP. |
| Busca Ativa / CRM | Lista de clientes com manutenção vencida ou checagem pendente, com prazo. O Rudi pode mandar a mensagem sozinho no WhatsApp, sempre com o nome da oficina. |
| Expansão | Desde set/2026 também etiquetam máquina agrícola e industrial (trator, colheitadeira, gerador). |

Mensagem central: *"O nosso negócio é fazer o seu cliente voltar."* O argumento
de confiança usa pesquisas internacionais (AAA, Bain, HBR), e a história de origem
é o avô mecânico de uma das fundadoras (Rudi Koslowski, Porto Alegre).

## 2. Modelo de entrada (go-to-market)

- **Credenciamento seletivo em "ondas"**, com escassez e exclusividade. O formulário pede
  nome, CNPJ, **@ do Instagram da oficina**, cidade/UF e o WhatsApp pessoal do dono, e eles
  podem recusar. A 1ª onda foi até mai/2026, a 2ª fechou com 138 oficinas e a 3ª está aberta em nov/2026.
- **Oficina-vitrine com audiência:** a @mecanicagabrielak tem cerca de 22 mil seguidores. É a
  "mecânica modelo" onde testam as atualizações e coassina os anúncios. O reel de
  lançamento (17/07/2026) passou de 1.000 curtidas. Ela provavelmente é sócia `[CONFIRMAR]`.
- **Meta Ads** ativos desde 22/09/2026, pelas páginas "Meuqrcar" e "Mecânica Gabriela K.
  com Meuqrcar". Mote: *"Troque a etiqueta de óleo por histórico automotivo"*. O site tem
  Pixel da Meta e GA4.
- **Laço de viralização:** credenciadas postam sobre a parceria (Thiago Auto Center,
  Biacchi 74, Tailor Motorsports), e cada carro etiquetado mostra a marca na rua.

## 3. Tamanho (nov/2026)

| Indicador | Valor | Fonte |
|---|---|---|
| Oficinas na 2ª onda | 138 | Mapa do site (dados no HTML) |
| Estados | 16 (RS 48, SP 31, PR 17, SC 11, MG 9, RJ 6...) | Mapa do site |
| Veículos etiquetados | 2.893+ | Contador do site |
| Instagram @meuqrcar | cerca de 1,3 mil seguidores, 33 posts | Instagram |
| YouTube @qrcar.online | vídeo "Como funciona" com 38 views | YouTube |

## 4. Empresa

- MEI **62.006.785 Fabio Oliveira Silva**, CNPJ 62.006.785/0001-67, Porto Alegre/RS.
- Aberta em 31/07/2025, com capital de R$ 8 mil. A atividade principal registrada é reparação de computadores.
- Não há nenhum sinal de investimento externo, e o teto do MEI indica receita mínima ou zero.
- A Política de Privacidade diz *"Não vendemos dados pessoais"*. Não fala de dados agregados ou anonimizados.

## 5. Como podem monetizar (hipóteses, não confirmadas)

WhatsApp e IA custam por mensagem e por O.S. processada, então o grátis tem prazo.

1. **Patrocínio da etiqueta:** a etiqueta de óleo tradicional é bancada por marcas de
   lubrificante. Quem substitui a etiqueta herda esse espaço e ainda tem o canal de WhatsApp.
2. **Freemium:** o básico continua grátis, e a automação do Rudi no WhatsApp ou o CRM avançado passam a ser pagos.
3. **Histórico veicular para revenda:** laudo ou certificado pago para comprador, loja ou seguradora.
4. **Rede ou selo:** destaque pago ou leads de "oficina credenciada" para donos de carro.

## 6. O que significa para a Lux Auto

- **Dor disputada:** a qrcar ataca exatamente a D7 das Oficinas ("Cliente não volta, sem
  pós-venda") e a D4 dos Auto Centers ("Pós-venda fraco"). Ver `../06-Dores/`.
- **Ameaça:** "grátis e não é sistema" desarma a objeção D8 ("medo de sistema caro e
  complicado"). Se o pós-venda migra para uma camada grátis por cima do ERP, o ERP
  perde um argumento de valor.
- **Vantagem nossa:** a Lux Auto já tem a O.S. estruturada, sem depender de IA para ler
  anexo, e já tem consulta de placa e WhatsApp. Etiqueta QR + histórico + lembrete gerados direto
  da O.S. seriam uma resposta natural. Avaliar com o produto `[CONFIRMAR]`.
- **Sinal para acompanhar:** quando aparecer preço, plano pago ou parceria com marca de
  lubrificante, atualizar esta ficha.

## Como rechecar

- Biblioteca de Anúncios da Meta, busca "qrcar" (país BR).
- Contadores do site: os valores ficam no HTML (`data-count` e `"N"` do mapa); a tela mostra 0 até o JS rodar.

## Fontes

- https://qrcar.online/ (landing, seção "Como funciona")
- https://qrcar.online/termos-de-uso/ e https://qrcar.online/politica-de-privacidade/ (atualizados em 31/08/2026)
- https://brasilapi.com.br/api/cnpj/v1/62006785000167
- https://www.instagram.com/meuqrcar/ e https://www.instagram.com/mecanicagabrielak/
- https://www.facebook.com/ads/library/?active_status=all&ad_type=all&country=BR&q=qrcar&search_type=keyword_unordered&media_type=all
- https://www.youtube.com/watch?v=zgmf_B2sLdI
