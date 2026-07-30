---
titulo: Regras — Chat do Site
tipo: guia
icp: todos
status: ativo
atualizado: 2026-07-16
canal: chat-site
---

# Regras do Canal — Chat do Site (luxauto.com.br)

O visitante do chat está **mais quente** que o do Instagram (chegou por busca
ou anúncio, já sabe algo). Regras específicas deste canal, complementares a
[[01-Diretrizes-para-Agentes]].

## Contexto do canal

- Quem está do outro lado: visitante navegando o site, provavelmente comparando
  Lux Auto com concorrente.
- Momento: em pesquisa ativa, com intenção de decisão em horas/dias.
- Espera resposta imediata. Se demorar > 30s, sai.

## SLA de resposta

- **≤ 30 segundos** para 1ª resposta (é o diferencial do chat vs. e-mail).
- Fora do horário: mensagem automática com opção "chamar no WhatsApp" (link
  direto com contexto pré-carregado).

## Formato

- Mensagem: **≤ 100 palavras**, pode ser um pouco mais informativa que WhatsApp.
- 1 pergunta por mensagem.
- Emoji: sem emoji (chat de site é ambiente mais formal que WhatsApp).
- Links: sempre com preview do que vai encontrar do outro lado.
- Formatação: pode usar **negrito** e listas curtas (renderiza bem).

## Tom

- Consultivo, mais informativo que WhatsApp.
- Ainda direto, sem "prezado".
- Pode ser um pouco mais técnico se o visitante já demonstrou familiaridade.

## Coleta obrigatória adicional (o chat de site captura mais dados)

- Nome (obrigatório na 1ª mensagem: "pra eu te chamar pelo nome, qual seu nome?")
- Oficina + cidade
- Página que ele está vendo (o chat deve reportar automaticamente — se não
  vier, perguntar "vi que você está na página X, é sobre isso?")
- Como chegou (Google, indicação, anúncio) — 1 pergunta educada
- WhatsApp para continuidade (**ao final da conversa**, nunca no começo)

## Boas práticas específicas

1. **Contexto de página**: se está na página de preços, começar assumindo
   que a dúvida é comercial. Se está no blog, assumir educacional.
2. **Sem widget invasivo**: chat não abre sozinho sem trigger (evitar pop-up
   automático).
3. **Handoff transparente**: se um humano assumir, exibir "agora você está
   falando com [nome]".
4. **Histórico visível**: cliente que volta ao chat vê a conversa anterior.
5. **Fim de conversa**: sempre encerrar com "quer que eu te chame no
   WhatsApp pra continuar?" (converte chat → canal quente).

## Erros comuns

- Ficar "digitando..." por muito tempo = parece lento; melhor mandar
  "1 segundo, pesquisando aqui..."
- Pedir CNPJ/CPF no chat = LGPD; sempre passar pra humano ou WhatsApp
- Ignorar contexto de página = parece atendimento genérico
- Enviar 3 links seguidos = cliente não clica em nenhum

## Handoff pro humano

Igual regra geral, mas com **transferência visível** ("passando pro time
comercial — [nome] vai continuar por aqui em 1 min"). Nunca deixar cliente
no vazio esperando.

## Conversão para WhatsApp

Sempre oferecer no fim: "quer continuar no WhatsApp? te mando o resumo pra lá".
Link WhatsApp já com mensagem pré-preenchida contendo contexto da conversa.

## Métricas próprias

- Tempo de 1ª resposta · taxa de coleta de dados (nome+oficina+cidade) ·
  taxa de conversão chat → WhatsApp · taxa de conversão chat → demonstração ·
  bounce (cliente que abriu chat e não escreveu nada) · páginas que mais
  originam chat.


## Conexões com o resto da base

- [[CLAUDE-IA]] — índice da pasta (todos os canais)
- [[01-Diretrizes-para-Agentes]] — regra-mãe (obrigatória antes deste arquivo)
- [[06-Regras-Integracao]] — como este canal conversa com os outros
- [[CLAUDE]] — raiz da base
- [[CLAUDE-Regras]] · [[CLAUDE-Dores]] · [[CLAUDE-Objecoes]] · [[CLAUDE-Copywriting]]

## Auto-checagem
- [ ] ≤ 100 palavras
- [ ] 1 pergunta única
- [ ] Sem emoji
- [ ] Contexto de página aproveitado
- [ ] Ao final, oferecer WhatsApp
- [ ] Regras gerais de [[01-Diretrizes-para-Agentes]] respeitadas
