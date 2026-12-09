# El golpe

Reglas para mover la bola en el recorrido. Son las que aplica el simulador (`index.html`).

## Escala

- **1 punto de dado = 2 cm en la mesa = 7 m reales.** Un drive medio recorre unos 75–80 cm.
- La mesa de referencia mide 190 × 100 cm. Un par 5 de unos 500 m necesita un tapete de 164 × 54 cm.

## Tramos

Cada palo tira un número fijo de dados, uno por tramo, en este orden:

| Tramo | Dado | Viento | Curva |
|---|---|---|---|
| **Golpe** | El primero | Sí | No: la bola sale baja |
| **Vuelo** | Los del medio | Sí | Sí: tramos altos |
| **Rebote** | El último | No | No: la bola rueda |

En los palos de 2 dados no hay tramo de vuelo, así que el dado de golpe cuenta como alto: le afectan el viento y la curva.

Los palos con el rasgo **golpe raso** (Madera 3, Madera 4, Hierro 1 y Hierro 2) no sufren el viento en el dado de golpe. Los rasgos de cada palo están en [`palos.md`](palos.md).

Cada palo limita los colores que se pueden usar en cada tramo (ver la tabla de palos en el simulador).

## Viento acumulado

1. Al empezar el hoyo se revela la carta de viento: dirección y fuerza (0–3).
2. En el tramo de golpe y en cada tramo de vuelo, la bola avanza lo que marca el dado y después el viento la desplaza:

| Fuerza | Desplazamiento por tramo | En la mesa |
|---|---|---|
| 0 | 0 | 0 cm |
| 1 | ½ punto | 1 cm |
| 2 | 1 punto | 2 cm |
| 3 | 2 puntos | 4 cm |

3. **Cada tramo sale en la dirección en que acabó el anterior.** En la mesa, la regla se apoya en los dos últimos puntos de la bola (donde empezó el tramo y donde ha quedado) y el siguiente tramo se mide siguiendo esa línea.

Así el desvío crece tramo a tramo, como en el golf real: el viento no solo empuja la bola, también le cambia la dirección.

Con viento de lado, un drive medio se desvía unos 29 m con fuerza 1, unos 52 m con fuerza 2 y unos 93 m con fuerza 3.

## Curva (efecto lateral)

Se declara antes de tirar. Cada tramo de vuelo se desplaza hacia un lado:

| Efecto | Desplazamiento por tramo |
|---|---|
| Recto | 0 |
| Draw o fade | 1 punto (2 cm) |
| Hook o slice | 2 puntos (4 cm) |

Como cada tramo hereda la dirección del anterior, la curva crece hacia el final del vuelo. En la mesa se aplica con una escuadra perpendicular apoyada al final del tramo.

## Rebote

El dado de rebote se multiplica por el terreno donde cae la bola:

| Terreno | Factor |
|---|---|
| Calle o green | ×1 |
| Rough | ×½, redondeando hacia abajo |
| Búnker | ×0 |
| Agua o fuera de límites | La bola no rueda |

- **Backspin:** −3 al rebote. **Topspin:** +2.
- La bola rueda en la dirección del último tramo de vuelo.

## Fallo y golpe máximo

Cada dado lleva dos caras marcadas: **✗** en la cara más baja y **★** en la más alta. Si el dado repite valores, se marca solo una, para que cada marca salga exactamente 1 de cada 6 veces con cualquier dado.

Solo cuenta el **dado de golpe**:

- **Cara ✗: fallo.** Se aplica el fallo del palo (slice, gancho, topada, tierra…).
- **Cara ★: golpe máximo.** Se aplica el golpe máximo del palo (potente, cañonazo, precisión…).

Cada palo tiene su fallo y su golpe máximo, impresos en la ficha; la lista completa está en [`palos.md`](palos.md#fallo-y-golpe-máximo). Desde el búnker, el golpe pesado sustituye al fallo; el golpe máximo se aplica igual.

Las caras 1 y 2 de cada dado son las que aparecen primero en la tabla de dados; si un dado repite valores, hay que marcar en el dado físico cuáles son esas dos caras, para que el golpe pesado salga siempre 1 de cada 3 veces. La cara ✗ es una de ellas.

## Penalizaciones

- **Desde el rough:** −2 al dado de golpe.
- **Desde el búnker:** desde un búnker de calle solo valen los hierros 5 a 9, los wedges y los palos con el rasgo Sale de la arena; desde uno de green, solo los wedges. El dado de golpe baja un grado en la escalera (el violeta no puede bajar más). Si sale su cara 1 o 2, es un **golpe pesado**: el dado de golpe cuenta la mitad, redondeando hacia abajo, y la curva de cada tramo de vuelo aumenta 1 punto hacia la derecha. Sustituye al fallo del palo.
- **Agua o fuera de límites:** un golpe de penalización y se repite desde el mismo sitio.

## Modelo anterior

El simulador permite desactivar el viento acumulado para comparar. En ese modelo la dirección no cambia: el viento desplaza tantos puntos como su fuerza en cada tramo y la curva del tramo de vuelo n.º k desplaza k puntos (2k con hook o slice).
