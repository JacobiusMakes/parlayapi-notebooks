---
layout: guia-pt
lang: pt-BR
title: "Brasileirão em Python · Como calcular o 1X2 com o empate"
description: "Recalcule os 380 jogos de 2025, escolha seu time no Colab e descubra por que uma taxa de 100% pode esconder cinco empates."
permalink: /pt-br/brasileirao-1x2/
---

# Seu modelo deu 100% de vitórias ao Flamengo em casa?

Um filtro no Python e pronto, o Flamengo “venceu 100% dos jogos em casa” no Brasileirão de 2025. Se você lembra dos cinco empates, já sabe onde está o erro.

O Flamengo fez 19 jogos como mandante e ganhou 14, como mostra o [balanço da CBF](https://www.cbf.com.br/futebol-brasileiro/noticias/detalhes/noticias/flamengo-campeao-do-brasileirao-betano-2025-com-recorde-de-publico). Se você tirar da base as partidas que terminaram empatadas, sobram 14 vitórias em 14 jogos. A taxa real de vitórias em casa foi **73,68%**.

[Abrir a análise no Google Colab](https://colab.research.google.com/github/JacobiusMakes/parlayapi-notebooks/blob/main/docs/pt-br/brasileirao-1x2/empate.ipynb) · [Ver o notebook no GitHub](https://github.com/JacobiusMakes/parlayapi-notebooks/blob/main/docs/pt-br/brasileirao-1x2/empate.ipynb)

Execute as células em ordem e troque `CR Flamengo` pelo nome do seu time na lista. Você só precisa de Python 3 e acesso à internet para baixar os placares. O exercício roda sem chave.

## O que acontece com os outros 19 times?

Na [base de resultados do OpenFootball](https://raw.githubusercontent.com/openfootball/football.json/0d15b452ab561042631ae2f9f94ea7a5eaa0ef4a/2025/br.1.json) há dois formatos de placar final. Em 353 partidas ele aparece em `score.ft`. Nas outras 27, o próprio `score` é uma lista com o placar final de cada equipe. Confira se, depois da leitura, cada clube recebeu os outros 19 exatamente uma vez.

Dos 380 jogos da Série A de 2025, os mandantes venceram 191, os visitantes venceram 90 e houve 99 empates.

| Jogos que entraram na conta | Vitórias dos mandantes | Frequência |
| --- | ---: | ---: |
| Todos | 191 de 380 | 50,26% |
| Só jogos com vencedor | 191 de 281 | 67,97% |

Excluir os empates aumenta a frequência em **17,71 pontos percentuais** sem mudar um único resultado. Para medir a frequência de vitórias no mercado 1X2, mantenha os empates no denominador.

## Como ler as odds 1X2 de uma API de futebol

Em uma cotação de futebol 1X2, **1** é vitória do mandante, **X** é empate e **2** é vitória do visitante. Se a casa mandar o empate por último e você pegar as duas primeiras opções, vai calcular a chance de vitória condicionada a haver um vencedor.

Na amostra da FanDuel de 28/12/2026 às 03h13 UTC, o Everton aparecia a +410, o Manchester City a −165 e o empate a +330 em odds americanas. Distribuindo a margem proporcionalmente, a estimativa para o Everton cai de **23,95%** para **18,65%** ao incluir o empate. São cotações da Premier League usadas para demonstrar a conta. Os dados brasileiros acima são resultados finais.

[Consulte uma nova amostra pública em Python, sem chave](https://github.com/JacobiusMakes/parlay-api-python/blob/main/examples/football-1x2.pt-BR.md). O exemplo da ParlayAPI procura `Draw` pelo nome e pula mercados incompletos. As partidas e as casas disponíveis variam.

Faça o teste com as odds da Premier League. [Mude só a cotação do empate](https://parlay-api.com/tools/odds-futebol-1x2?utm_source=field_notes&utm_medium=lesson&utm_campaign=field_brasileirao_futebol_br) e veja o que acontece com a probabilidade do Everton.

Vai entregar um painel a um cliente? [Teste uma queda de conexão com oito mensagens e leve a ficha de aceite à reunião](../aceite-1x2/).

## Quanto custa atualizar um painel de odds?

Com um esporte, um mercado por consulta e uma região, cada consulta padrão de odds custa um crédito. Para acompanhar quatro horas por dia em 20 dias do mês, sem contar outras chamadas ou novas tentativas, o consumo fica assim.

- **A cada cinco minutos** · 960 créditos. Para avaliação pessoal ou pesquisa sem fins comerciais, [crie uma conta Free com 1.000 créditos por mês](https://parlay-api.com/signup?utm_source=github&utm_medium=guia&utm_campaign=br_empate_guia&utm_content=free). Para a empresa analisar os dados internamente, mesmo com 960 créditos, [escolha Starter na conta da empresa](https://parlay-api.com/signup?tier=starter&billing_interval=month&utm_source=github&utm_medium=guia&utm_campaign=br_empate_guia&utm_content=interno_5min).
- **A cada minuto** · 4.800 créditos. [Escolher Starter mensal com 20.000 créditos](https://parlay-api.com/signup?tier=starter&billing_interval=month&utm_source=github&utm_medium=guia&utm_campaign=br_empate_guia&utm_content=starter)

Vai mostrar as odds para clientes ou prestar o serviço em nome de terceiros? Antes de fechar a proposta, [confira o tipo de acordo necessário](../aceite-1x2/#contratacao). Um plano pago por si só não autoriza esses usos.

Confira os [planos e preços](https://parlay-api.com/pricing) e a cobertura das partidas que você quer acompanhar antes de assinar.

[Como verificar o período disponível por fonte no Brasileirão](https://jacobiusmakes.github.io/parlayapi-collections/brasileirao/)
