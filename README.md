# Hole in one

Prototipo de un juego de mesa de golf que se juega tirando dados de colores.

Juega en: https://tortajet.github.io/golf-dados/

Manual de juego en PDF: https://tortajet.github.io/golf-dados/manual.pdf (se genera con `python3 tools/manual.py` a partir de `palos.json` y `cartas.json`).

Manual en català (*Hole in one*): https://tortajet.github.io/golf-dados/manual.ca.pdf (es genera amb `python3 tools/manual_ca.py`; les traduccions dels pals, trets i cartes són a `tools/ca.json`).

`index.html` es un simulador de golpe que se abre directamente en el navegador, sin instalar nada:

- Catálogo completo de 23 palos con sus rasgos y bolsa de 4 palos por hoyo.
- Eliges palo y asignas un dado a cada tramo del golpe (golpe, vuelo, rebote), con las restricciones de color de cada palo.
- Efecto lateral y vertical, viento acumulado (cada tramo sigue la dirección del anterior), apunte, y fallo (cara ✗) y golpe máximo (cara ★) propios de cada palo.
- Carta "Cambio de grado": un dado sube o baja un grado en la escalera.
- Vista en hexágonos o en una mesa a escala en centímetros (2 cm por punto de dado).
- Distribución exacta de distancias para cada combinación de dados.
- Minijuego de putt en un fieltro de 60 × 45 cm con caídas, plantillas de curva y probabilidad de embocar con cada dado.

Las reglas para mover la bola en el recorrido están en [`golpe.md`](golpe.md).

## Dados (por grado)

| Dado | Caras |
|---|---|
| Violeta | 3, 3, 4, 4, 4, 5 |
| Azul | 5, 6, 6, 7, 7, 8 |
| Verde | 6, 7, 7, 8, 8, 9 |
| Blanco | 8, 9, 9, 10, 10, 10 |
| Amarillo | 9, 9, 10, 10, 11, 11 |
| Rojo | 9, 10, 10, 11, 11, 12 |
| Violeta fuerte | 10, 10, 11, 12, 13, 14 |

## Cartas de habilidad

Las 24 cartas de habilidad (2 por jugador en cada hoyo), el draft y la composición del mazo (30 cartas) están en [`cartas.md`](cartas.md). Los mismos datos, en formato para código, están en [`cartas.json`](cartas.json).

## Palos

El catálogo tiene 23 palos (maderas, híbridos, hierros y wedges) con sus dados por tramo y sus rasgos. Cada jugador elige 4 por hoyo, más el putter. Está en [`palos.md`](palos.md) y [`palos.json`](palos.json), generados con `tools/palos.py`. Fichas para imprimir: https://tortajet.github.io/golf-dados/fichas.html

## El green

El minijuego de putt (fieltro aparte, un dado de cualquier color, caídas y plantillas curvas) está en [`green.md`](green.md).
