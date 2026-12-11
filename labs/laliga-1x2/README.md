# La Liga 2024/25 antes y después de la corrección

[Explorar la temporada](https://jacobiusmakes.github.io/parlayapi-notebooks/es/laliga-1x2/) · [Abrir el cuaderno en Colab](https://colab.research.google.com/github/JacobiusMakes/parlayapi-notebooks/blob/main/labs/laliga-1x2/laliga-1x2.ipynb)

El cuaderno incluye las mismas 380 filas y se puede ejecutar sin red.

Los archivos de OpenFootball son de dominio público. Para reconstruir el CSV desde la raíz del repositorio, usa Python 3.9 o posterior.

```sh
curl --fail --location https://raw.githubusercontent.com/openfootball/football.json/e0819dc1af0f2e38c95e7c402529725d16316b71/2024-25/es.1.json -o es.1.json
curl --fail --location https://raw.githubusercontent.com/openfootball/espana/80035a93dd4920985af52aa097a54a6fb888563b/2024-25/1-liga.txt -o espana.txt
python3 labs/laliga-1x2/build.py es.1.json espana.txt temporada.csv
```

La unión exige que coincidan la jornada, el local y el visitante. Las dos columnas por fuente preservan el resultado registrado en cada una. Una pareja de celdas vacías indica que falta el marcador en esa fuente. La fecha de cada fila procede del JSON. Se rechazan partidos sin correspondencia y marcadores contradictorios. El CSV original contiene 380 filas y su SHA-256 es `3921b8439baa3eccf1c5c93c602622eb034ae3ff37d43a033c74f4bbaa1793e4`.

De los 380 encuentros, 370 tienen el mismo marcador en ambas ediciones. Los otros diez están en la jornada 38. Los resultados del archivo de texto se cotejaron con los [resultados oficiales de La Liga](https://www.laliga.com/laliga-easports/resultados/2024-25/jornada-38).

## Reproducir la edición corregida

OpenFootball [incorporó los diez marcadores finales de la jornada 38](https://github.com/openfootball/football.json/pull/58) el 10 de diciembre de 2026. A partir de los dos archivos del ejemplo anterior, añade el JSON corregido y genera la [versión 1.1 del CSV](https://raw.githubusercontent.com/JacobiusMakes/parlayapi-notebooks/7c01164c2540ec515019ab6d14c4537c06eb5830/docs/_data/laliga_2024_25_revisada.csv).

```sh
curl --fail --location https://raw.githubusercontent.com/openfootball/football.json/3b8066e9c5825a84536185b8f11482cee3c7cb97/2024-25/es.1.json -o es.1.revisada.json
python3 labs/laliga-1x2/build.py es.1.json espana.txt temporada-revisada.csv --revised-json es.1.revisada.json
```

Las primeras ocho columnas conservan el ejercicio original. Las columnas `revisado_local` y `revisado_visitante` proceden del JSON corregido. Los 380 partidos tienen el mismo resultado final que en el archivo español. El SHA-256 de la edición 1.1 es `d134736bce833c036c1a5c6da6629308b6e7db55564aced6675c39526d7ead2b`.
