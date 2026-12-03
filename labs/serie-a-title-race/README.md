# Ricalcolare i punti di Napoli e Inter

[Prova i nove scenari dell’ultima giornata](https://jacobiusmakes.github.io/parlayapi-notebooks/it/corsa-scudetto-2025/). Il CSV contiene 38 partite per squadra, con avversaria, campo, gol fatti e subiti, punti della partita, totale per giornata e URL della fonte del risultato.

Dalla radice del repository, con Python 3, scarica la versione indicata del file italiano e genera il CSV.

```sh
curl -fL -o 1-seriea.txt https://raw.githubusercontent.com/openfootball/italy/e21d2f8d288dae9c906d174ef49b16a62eda534b/2024-25/1-seriea.txt
python3 labs/serie-a-title-race/export.py 1-seriea.txt > napoli-inter.csv
```

Lo script verifica l’impronta del file italiano e abbina tutte le partite dell’ultima giornata per squadra di casa e ospite. Le prime 37 giornate provengono dalla copia del calendario in `docs/_data/serie_a_2024_25.json`. Nell’ultima riga di ciascuna squadra i punti totali sono 82 per il Napoli e 81 per l’Inter.

I risultati di [OpenFootball](https://github.com/openfootball/football.json) sono dati di pubblico dominio (CC0).
