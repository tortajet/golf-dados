# Cartas de habilidad

En cada hoyo, cada jugador tiene **2 cartas de habilidad**. El mazo tiene 30 cartas: 24 habilidades distintas, 6 de ellas con 2 copias. Los datos de este documento también están en [`cartas.json`](cartas.json).

## Reglas generales

- **2 cartas por hoyo.** Cada jugador consigue 2 cartas en el draft y puede jugarlas en el tiro que quiera, incluidas las dos en el mismo tiro.
- **Momento.** Cada carta dice cuándo se juega:
  - **Preparación:** antes de tirar los dados.
  - **Reacción:** después de tirar, antes de mover la bola.
  - **Aterrizaje:** cuando la bola cae o termina de rodar.
  - **Green:** en el minijuego de putt (ver [`green.md`](green.md)).
- **Copias.** No se pueden jugar dos cartas iguales en el mismo tiro.
- **Final del hoyo.** Las cartas no usadas se descartan. Antes del siguiente hoyo se recogen todas las cartas y se baraja el mazo.

## Draft

Para 2 a 6 jugadores. Se juega al empezar cada hoyo, después de revelar el hoyo y su carta de viento.

1. **Se revelan en la mesa tantas cartas como jugadores más 2.**
2. **Primera ronda:** cada jugador elige 1 carta, por turnos. Empieza quien hizo peor resultado en el hoyo anterior. En el primer hoyo, el orden se sortea.
3. **Se repone la mesa** con cartas del mazo hasta volver a tener jugadores + 2 cartas.
4. **Segunda ronda:** cada jugador elige otra carta, en orden inverso. Quien eligió el último en la primera ronda elige ahora el primero.
5. Las 2 cartas que quedan en la mesa se descartan.

| Jugadores | Cartas en la mesa | Cartas usadas por hoyo |
|---|---|---|
| 2 | 4 | 6 |
| 3 | 5 | 8 |
| 4 | 6 | 10 |
| 5 | 7 | 12 |
| 6 | 8 | 14 |

Como el mazo tiene 30 cartas, incluso con 6 jugadores quedan 16 sin salir en cada hoyo, así que la oferta cambia mucho de un hoyo a otro.

## Penalizaciones según dónde está la bola

Varias cartas dependen de estas reglas:

- **Desde el rough:** −2 al dado de golpe.
- **Desde el búnker:** desde un búnker de calle solo valen los hierros 5 a 9 y los wedges; desde uno de green, solo los wedges. El dado de golpe baja un grado en la escalera (el violeta no puede bajar más). Si sale su cara 1 o 2, es un **golpe pesado**: el dado de golpe cuenta la mitad, redondeando hacia abajo, y la curva de cada tramo de vuelo aumenta 1 punto hacia la derecha. Sustituye al golpe fallado normal. Si no llevas ningún palo permitido, juegas el más corto de tu bolsa como si fuera de 2 dados (solo su dado de golpe y su dado de rebote), el dado de golpe baja dos grados en lugar de uno y el palo pierde sus rasgos de ventaja; el golpe pesado se aplica igual. Así nunca sale a cuenta no llevar un palo válido.
- **Agua o fuera de límites:** un golpe de penalización y se repite desde el mismo sitio.

## Las cartas

### Preparación (antes de tirar)

| # | Carta | Efecto | Copias |
|---|---|---|---|
| 1 | **Golpe perfecto** | Eliges la cara de 1 dado en lugar de tirarlo. | 1 |
| 2 | **Leer el viento** | Este tiro ignora el viento. | 2 |
| 3 | **Stinger** | Bola rasa: los tramos de vuelo cuentan como bajos, sin viento ni curva. −1 a cada dado de vuelo y +2 al rebote. | 1 |
| 4 | **Brazo fuerte** | Añades un dado de vuelo más, de uno de los colores permitidos para el vuelo de ese palo. Solo con drive o madera. | 1 |
| 5 | **Swing seguro** | No hay golpe fallado y el desplazamiento del viento se reduce a la mitad. | 1 |
| 6 | **Moldear el golpe** | Eliges la curva de cada tramo de vuelo por separado (0, 1 o 2 hacia cualquier lado). | 1 |
| 7 | **Bola alta** | La bola sobrevuela árboles y obstáculos altos, pero el rebote cuenta ×½. | 1 |
| 8 | **Mordida** | El backspin resta 6 en vez de 3. | 1 |
| 9 | **Bump & run** | Si la bola cae en calle o green, el rebote cuenta ×2. | 1 |
| 10 | **Caddie** | Giras la dirección del viento 1 lado (60°) o cambias su fuerza en ±1. | 1 |
| 11 | **Cambio de grado** | Un dado del tiro sube o baja un grado en la escalera de dados, aunque el palo no permita ese color. | 2 |
| 12 | **Juego desde el rough** | Ignoras la penalización por jugar desde rough y todas las restricciones del búnker: puedes usar cualquier palo, el dado de golpe no baja de grado y no hay golpe pesado. | 2 |

### Reacción (después de tirar, antes de mover)

| # | Carta | Efecto | Copias |
|---|---|---|---|
| 13 | **Segunda oportunidad** | Vuelves a tirar 1 dado y te quedas el nuevo resultado. | 2 |
| 14 | **Ajuste fino** | +1 o −1 al resultado de un dado. | 2 |
| 15 | **Cambio de tramo** | Intercambias los resultados de dos dados. | 1 |
| 16 | **Medio swing** | Un dado cuenta la mitad, redondeando hacia arriba. | 1 |
| 17 | **Mulligan** | Repites el tiro entero y te quedas el segundo. | 1 |

### Aterrizaje (al caer o al acabar de rodar)

| # | Carta | Efecto | Copias |
|---|---|---|---|
| 18 | **Bote afortunado** | El rebote cuenta ×1 en cualquier terreno salvo agua. | 2 |
| 19 | **Freno en seco** | La bola se para donde cae (rebote 0). | 1 |
| 20 | **Pendiente a favor** | Desplazas la posición final 1 punto (2 cm) en cualquier dirección. | 1 |
| 21 | **Salvada en la orilla** | Si la bola acaba en el agua, la dejas en la orilla más cercana sin penalización. | 1 |

### Green (minijuego de putt)

| # | Carta | Efecto | Copias |
|---|---|---|---|
| 22 | **Leer la caída** | Puedes colocar la plantilla antes de apuntar: es la única forma de medir en el green. | 1 |
| 23 | **Ojo de caddie** | Mides la distancia al hoyo antes de elegir el dado. | 1 |
| 24 | **Putt firme** | La bola entra aunque le queden 3–4 puntos al pasar por el hoyo. | 1 |

## Composición del mazo

| Copias | Cartas | Total |
|---|---|---|
| ×2 | Leer el viento, Cambio de grado, Juego desde el rough, Segunda oportunidad, Ajuste fino, Bote afortunado | 12 |
| ×1 | Las otras 18 | 18 |
| | **24 cartas distintas** | **30** |

Las cartas con 2 copias son las más sencillas y las que sirven en más situaciones. Las más fuertes (Golpe perfecto, Brazo fuerte, Mulligan, Salvada en la orilla) tienen una sola copia, así que en muchos hoyos no salen y, cuando salen, se las disputan.

## Escalera de dados (para Cambio de grado)

Violeta → Azul → Verde → Blanco → Amarillo → Rojo → Violeta fuerte

## Pendiente

- Medir el valor de cada carta con el simulador y revisar las copias.
