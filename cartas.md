# Cartas de habilidad

Mazo de 98 cartas: 24 habilidades distintas, con copias según su frecuencia. Los datos de este documento también están en [`cartas.json`](cartas.json).

## Reglas generales

- **Momento.** Cada carta dice cuándo se juega:
  - **Preparación:** antes de tirar los dados.
  - **Reacción:** después de tirar, antes de mover la bola.
  - **Aterrizaje:** cuando la bola cae o termina de rodar.
  - **Green:** en el minijuego de putt (ver [`green.md`](green.md)).
- **Coste.** Las cartas cuestan 1 o 2. Se pueden jugar cartas por un coste total de 2 en cada tiro. Una carta de coste 2 ocupa el tiro entero y no se combina con ninguna otra.
- **Copias.** No se pueden jugar dos cartas iguales en el mismo tiro.
- **Cartas ocultas.** Las cartas elegidas en el draft se guardan boca abajo hasta que se juegan.
- **Final del hoyo.** Las cartas no usadas se descartan. Antes del siguiente hoyo se recogen todas las cartas y se baraja el mazo.

## Draft: "elige 2 y pasa"

Para 2 a 6 jugadores. Todos eligen a la vez.

1. Se revelan el hoyo y su carta de viento.
2. Cada jugador recibe una mano de **2 × par + 2** cartas.
3. Cada jugador elige 2 cartas en secreto, las deja boca abajo y pasa el resto al jugador de al lado.
4. Se repite tantas veces como el par del hoyo.
5. Las 2 cartas que quedan en cada mano se descartan.
6. En los hoyos impares la mano se pasa a la izquierda y en los pares a la derecha.

| Hoyo | Mano inicial | Rondas | Cartas por jugador | Cartas para 6 jugadores |
|---|---|---|---|---|
| Par 3 | 8 | 3 | 6 | 48 |
| Par 4 | 10 | 4 | 8 | 60 |
| Par 5 | 12 | 5 | 10 | 72 |

**Variante para 2 o 3 jugadores:** se revelan 20 cartas en la mesa y los jugadores eligen por turnos en orden de ida y vuelta (1-2-3-3-2-1) hasta tener 2 × par cartas cada uno.

## Penalizaciones según dónde está la bola

Varias cartas dependen de estas reglas:

- **Desde el rough:** −2 al dado de golpe.
- **Desde el búnker:** no se puede usar el dado rojo y −2 al dado de golpe.
- **Agua o fuera de límites:** un golpe de penalización y se repite desde el mismo sitio.

## Las cartas

### Preparación (antes de tirar)

| # | Carta | Efecto | Coste | Copias |
|---|---|---|---|---|
| 1 | **Golpe perfecto** | Eliges la cara de 1 dado en lugar de tirarlo. | 1 | 3 |
| 2 | **Leer el viento** | Este tiro ignora el viento. | 1 | 6 |
| 3 | **Stinger** | Bola rasa: los tramos de vuelo cuentan como bajos, sin viento ni curva. −1 a cada dado de vuelo y +2 al rebote. | 1 | 3 |
| 4 | **Brazo fuerte** | Añades un dado de vuelo más, de uno de los colores permitidos para el vuelo de ese palo. Solo con drive o madera. | 2 | 2 |
| 5 | **Swing seguro** | No hay golpe fallado y el desplazamiento del viento se reduce a la mitad. | 1 | 5 |
| 6 | **Moldear el golpe** | Eliges la curva de cada tramo de vuelo por separado (0, 1 o 2 hacia cualquier lado). | 1 | 3 |
| 7 | **Bola alta** | La bola sobrevuela árboles y obstáculos altos, pero el rebote cuenta ×½. | 1 | 3 |
| 8 | **Mordida** | El backspin resta 6 en vez de 3. | 1 | 5 |
| 9 | **Bump & run** | Si la bola cae en calle o green, el rebote cuenta ×2. | 1 | 5 |
| 10 | **Caddie** | Giras la dirección del viento 1 lado (60°) o cambias su fuerza en ±1. | 1 | 5 |
| 11 | **Cambio de grado** | Un dado del tiro sube o baja un grado en la escalera de dados, aunque el palo no permita ese color. | 1 | 5 |
| 12 | **Juego desde el rough** | Ignoras la penalización por jugar desde rough o búnker. | 1 | 6 |

### Reacción (después de tirar, antes de mover)

| # | Carta | Efecto | Coste | Copias |
|---|---|---|---|---|
| 13 | **Segunda oportunidad** | Vuelves a tirar 1 dado y te quedas el nuevo resultado. | 1 | 6 |
| 14 | **Ajuste fino** | +1 o −1 al resultado de un dado. | 1 | 6 |
| 15 | **Cambio de tramo** | Intercambias los resultados de dos dados. | 1 | 3 |
| 16 | **Medio swing** | Un dado cuenta la mitad, redondeando hacia arriba. | 1 | 5 |
| 17 | **Mulligan** | Repites el tiro entero y te quedas el segundo. | 2 | 2 |

### Aterrizaje (al caer o al acabar de rodar)

| # | Carta | Efecto | Coste | Copias |
|---|---|---|---|---|
| 18 | **Bote afortunado** | El rebote cuenta ×1 en cualquier terreno salvo agua. | 1 | 6 |
| 19 | **Freno en seco** | La bola se para donde cae (rebote 0). | 1 | 5 |
| 20 | **Pendiente a favor** | Desplazas la posición final 1 punto (2 cm) en cualquier dirección. | 1 | 3 |
| 21 | **Salvada en la orilla** | Si la bola acaba en el agua, la dejas en la orilla más cercana sin penalización. | 2 | 2 |

### Green (minijuego de putt)

| # | Carta | Efecto | Coste | Copias |
|---|---|---|---|---|
| 22 | **Leer la caída** | Puedes colocar la plantilla antes de apuntar: es la única forma de medir en el green. | 1 | 3 |
| 23 | **Ojo de caddie** | Mides la distancia al hoyo antes de elegir el dado. | 1 | 3 |
| 24 | **Putt firme** | La bola entra aunque le queden 3–4 puntos al pasar por el hoyo. | 1 | 3 |

## Composición del mazo

| Frecuencia | Copias | Cartas | Total |
|---|---|---|---|
| Común | ×6 | Leer el viento, Juego desde el rough, Segunda oportunidad, Ajuste fino, Bote afortunado | 30 |
| Normal | ×5 | Swing seguro, Mordida, Bump & run, Caddie, Cambio de grado, Medio swing, Freno en seco | 35 |
| Especial | ×3 | Golpe perfecto, Stinger, Moldear el golpe, Bola alta, Cambio de tramo, Pendiente a favor, Leer la caída, Ojo de caddie, Putt firme | 27 |
| Rara | ×2 | Brazo fuerte, Mulligan, Salvada en la orilla | 6 |
| | | **24 cartas distintas** | **98** |

Un par 5 con 6 jugadores reparte 72 cartas, así que siempre quedan cartas fuera del draft.

## Escalera de dados (para Cambio de grado)

Violeta → Azul → Verde → Blanco → Amarillo → Rojo → Violeta fuerte

## Pendiente

- Medir el valor de cada carta con el simulador y revisar costes y copias.
