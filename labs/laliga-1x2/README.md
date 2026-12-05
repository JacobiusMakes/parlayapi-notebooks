# La Liga 2024/25 en dos archivos

[Explorar la temporada](https://jacobiusmakes.github.io/parlayapi-notebooks/es/laliga-1x2/) · [Abrir el cuaderno en Colab](https://colab.research.google.com/github/JacobiusMakes/parlayapi-notebooks/blob/main/labs/laliga-1x2/laliga-1x2.ipynb)

El cuaderno incluye las mismas 380 filas y se puede ejecutar sin red.

Los archivos de OpenFootball son de dominio público. Para reconstruir el CSV desde la raíz del repositorio, usa Python 3.9 o posterior.

```sh
curl --fail --location https://raw.githubusercontent.com/openfootball/football.json/e0819dc1af0f2e38c95e7c402529725d16316b71/2024-25/es.1.json -o es.1.json
curl --fail --location https://raw.githubusercontent.com/openfootball/espana/80035a93dd4920985af52aa097a54a6fb888563b/2024-25/1-liga.txt -o espana.txt
python3 labs/laliga-1x2/build.py es.1.json espana.txt temporada.csv
```

La unión exige que coincidan la jornada, el local y el visitante. Las dos columnas por fuente preservan el resultado registrado en cada una. Una pareja de celdas vacías indica que falta el marcador en esa fuente. La fecha de cada fila procede del JSON. Se rechazan partidos sin correspondencia y marcadores contradictorios. El CSV publicado contiene 380 filas y su SHA-256 es `3921b8439baa3eccf1c5c93c602622eb034ae3ff37d43a033c74f4bbaa1793e4`.

De los 380 encuentros, 370 tienen el mismo marcador en ambas ediciones. Los otros diez están en la jornada 38. Los resultados del archivo de texto se cotejaron con los [resultados oficiales de La Liga](https://www.laliga.com/laliga-easports/resultados/2024-25/jornada-38).
