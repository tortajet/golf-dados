# Palos

Catálogo de palos del juego. Cada ficha dice qué dados tira el palo en cada tramo y sus **rasgos**, las peculiaridades que lo distinguen de los demás. Los datos también están en [`palos.json`](palos.json), y las fichas para imprimir en [`fichas.html`](https://tortajet.github.io/golf-dados/fichas.html).

> Este documento se genera con `python3 tools/palos.py`. Para cambiar un palo o un rasgo, edita el script y vuelve a ejecutarlo.

## La bolsa y el draft

Cada jugador lleva **4 palos**, más el putter:

- **Drive y Pitching wedge**, que lleva todo el mundo. Son los palos de referencia: no tienen rasgos, pero sí fallo y golpe máximo.
- **2 palos del draft**, elegidos entre las maderas, los híbridos y los hierros. Son los que tienen rasgos.

Con el Pitching wedge siempre en la bolsa, todos los jugadores tienen un palo corto y un palo válido para salir de cualquier búnker.

### Draft de palos

1. Al empezar la partida se ponen boca arriba las fichas de draft: maderas (salvo el Drive), híbridos y hierros. Hay una ficha de cada palo.
2. **Primera ronda:** cada jugador elige 1 palo, por turnos. El orden se sortea.
3. **Segunda ronda:** cada jugador elige otro palo, en orden inverso: quien eligió el último elige ahora el primero.
4. **Cambio en cada hoyo:** después de revelar el hoyo y su carta de viento, cada jugador puede cambiar 1 de sus 2 palos por uno de los que siguen en la mesa. Empieza quien hizo peor resultado en el hoyo anterior. Así el viento sigue pesando en la elección.

Hay 18 fichas de draft, así que con 6 jugadores (12 elecciones) quedan 6 en la mesa para los cambios.

**Fuera del draft:** Gap wedge, Sand wedge, Lob wedge. Siguen en el catálogo, pero de momento no se juegan.

El simulador (`index.html`) tiene el catálogo completo y esta bolsa, y aplica todos los rasgos, fallos y golpes máximos salvo Trabajable y Curva libre, que solo cambian el orden de las decisiones en la mesa.

## Cómo se lee una ficha

- **Tramos:** un dado por tramo, en orden: golpe, vuelo (si lo hay) y rebote, con los colores permitidos en cada uno.
- **✗ Fallo y ★ golpe máximo:** lo que pasa cuando el dado de golpe saca su cara más baja o la más alta.
- **Rasgos:** reglas propias del palo. Cada rasgo dice a qué tramo afecta y si es una ventaja, un inconveniente o una restricción.
- **Distancia:** media con la combinación de dados más corta y la más larga que permite el palo, cayendo en calle, sin viento, sin efecto y sin contar los rasgos.

## Escalera de distancias

| Palo | Distancia | En la mesa |
|---|---|---|
| Drive | 266–281 m | 76–80 cm |
| Madera 3 | 246–266 m | 70–76 cm |
| Madera 4 | 242–258 m | 69–74 cm |
| Madera 5 | 229–253 m | 65–72 cm |
| Madera 7 | 216–248 m | 62–71 cm |
| Madera 9 | 203–229 m | 58–65 cm |
| Híbrido 2 | 201–216 m | 57–62 cm |
| Hierro 1 | 196–220 m | 56–63 cm |
| Híbrido 3 | 189–208 m | 54–59 cm |
| Hierro 2 | 189–204 m | 54–58 cm |
| Híbrido 4 | 181–196 m | 52–56 cm |
| Hierro 3 | 181–189 m | 52–54 cm |
| Hierro 4 | 162–184 m | 46–53 cm |
| Híbrido 5 | 163–181 m | 47–52 cm |
| Hierro 5 | 145–184 m | 41–53 cm |
| Hierro 6 | 145–168 m | 41–48 cm |
| Hierro 7 | 132–163 m | 38–47 cm |
| Hierro 8 | 125–145 m | 36–41 cm |
| Hierro 9 | 118–125 m | 34–36 cm |
| Pitching wedge | 79–111 m | 23–32 cm |
| Gap wedge | 72–98 m | 21–28 cm |
| Sand wedge | 54–72 m | 15–21 cm |
| Lob wedge | 54 m | 15 cm |

## Rasgos

Los rasgos tienen nombre y regla fijos: el mismo rasgo significa siempre lo mismo en todos los palos.

| Rasgo | Tramo | Tipo | Regla | Palos |
|---|---|---|---|---|
| **Golpe raso** | Golpe | Ventaja | El viento no afecta al dado de golpe. | Madera 3, Madera 4, Hierro 1, Hierro 2 |
| **Buena desde la calle** | Golpe | Ventaja | Si golpeas desde la calle (no desde el tee), +1 al dado de golpe. | Madera 4, Híbrido 5 |
| **Sale de la arena** | Golpe | Ventaja | Se puede usar desde un búnker de calle, como un hierro corto. | Madera 5, Híbrido 4 |
| **Bola voladora** | Golpe | Ventaja | Desde el rough, el dado de golpe suma 1 en vez de restar 2, pero no se puede declarar backspin. | Hierro 5, Hierro 7 |
| **Golpe tapado** | Golpe | Ventaja | Antes de tirar, puedes declarar golpe tapado: −1 a cada dado de vuelo y el viento cuenta 1 punto de fuerza menos en todos los tramos. | Hierro 3, Hierro 6 |
| **Corta la hierba** | Golpe | Ventaja | Desde el rough no hay −2 al dado de golpe. | Madera 7, Madera 9, Híbrido 2, Híbrido 3, Híbrido 4, Híbrido 5 |
| **Medio golpe** | Golpe | Ventaja | Antes de tirar, puedes declarar que el dado de golpe cuenta la mitad, redondeando hacia arriba. | Gap wedge |
| **Explosión** | Golpe | Ventaja | Desde el búnker no hay golpe pesado. El dado de golpe sí baja un grado. | Sand wedge |
| **Flop** | Golpe | Ventaja | Antes de tirar, puedes declarar flop: el dado de golpe resta 1 y la bola no rueda (rebote 0). | Lob wedge |
| **Se engancha en el rough** | Golpe | Inconveniente | Desde el rough, además del −2, el dado de golpe baja un grado. | Madera 3, Madera 4 |
| **Vuelo penetrante** | Vuelo | Ventaja | Con viento a favor o en contra, el viento cuenta 1 punto de fuerza menos. | Madera 3, Hierro 3 |
| **Regular** | Vuelo | Ventaja | Si un dado de vuelo saca su cara más baja, cuenta como su segunda cara. | Hierro 4 |
| **Trabajable** | Vuelo | Ventaja | Tiras primero el dado de golpe; después declaras el efecto lateral y tiras el resto. | Hierro 4, Hierro 5, Hierro 6, Hierro 7 |
| **Tendencia al draw** | Vuelo | Inconveniente | Si juegas recto, el último tramo de vuelo curva 1 punto a la izquierda. | Híbrido 2 |
| **Dosificable** | Tramos altos | Ventaja | Después de tirar, puedes restar 1 o 2 al último dado alto. | Hierro 8, Gap wedge |
| **Expuesto al viento** | Tramos altos | Inconveniente | En los tramos altos, el viento cuenta 1 punto de fuerza más (máximo 3). Sin viento no cambia nada. | Madera 9, Sand wedge, Lob wedge |
| **Efecto** | Rebote | Ventaja | El backspin resta 4 en vez de 3. | Hierro 8, Hierro 9, Sand wedge |
| **Retroceso** | Rebote | Ventaja | El backspin resta 5 en vez de 3. Si el rebote queda en negativo, la bola retrocede esos puntos. | Lob wedge |
| **Rodada** | Rebote | Ventaja | Si la bola cae en calle, +2 al rebote. | Hierro 1 |
| **Cae suave** | Rebote | Ventaja | Si la bola cae en el green, el rebote cuenta la mitad, redondeando hacia abajo. | Madera 5, Madera 7, Madera 9, Híbrido 5, Hierro 9 |
| **Sin backspin** | Rebote | Inconveniente | No se puede declarar backspin. | Híbrido 2, Híbrido 3, Hierro 2 |
| **Solo desde el tee** | Palo | Restricción | Fuera del tee, el dado de golpe baja un grado. | Hierro 1 |

**Tramos altos** son los de vuelo y, en los palos de 2 dados (wedges), también el de golpe.

**Cartas y rasgos.** Si una carta y un rasgo cambian lo mismo, manda la carta. Por ejemplo, con la carta Mordida el backspin resta 6, aunque el palo tenga Efecto o Retroceso. Con Stinger los tramos de vuelo son bajos, así que Expuesto al viento no se aplica.

## Fallo y golpe máximo

Cada dado lleva dos caras marcadas: **✗** en la cara más baja y **★** en la más alta. Si un dado repite valores, se marca solo una de ellas, así que cada marca sale exactamente 1 de cada 6 veces con cualquier dado.

Si el **dado de golpe** saca la cara ✗, se aplica el **fallo** del palo; si saca la ★, su **golpe máximo**. Los dados de vuelo y de rebote no cuentan. Desde el búnker, el golpe pesado sustituye al fallo; el golpe máximo se aplica igual.

Los fallos imitan los errores típicos de cada palo: el driver hace slice, los híbridos tiran a la izquierda, los hierros largos salen topados, los cortos vuelan sin efecto y los wedges cogen tierra o salen calvos. Los palos largos ganan distancia con el golpe máximo; los cortos, control.

### Fallos

| Fallo | Efecto | Palos |
|---|---|---|
| **Slice** | +2 de curva a la derecha en cada tramo alto. | Drive |
| **Desviada** | +1 de curva a la derecha en cada tramo alto. | Madera 3, Hierro 6 |
| **Desviada leve** | +1 de curva a la derecha solo en el primer tramo alto. | Madera 4, Madera 5, Híbrido 4, Híbrido 5, Hierro 7 |
| **Gancho** | +2 de curva a la izquierda en cada tramo alto. | Híbrido 2, Híbrido 3 |
| **Topada** | +1 de curva a la derecha en cada tramo alto y el primer dado de vuelo resta 2. | Hierro 1, Hierro 2, Hierro 3, Hierro 4, Hierro 5 |
| **Globo** | La bola se va hacia arriba: −1 a cada dado de vuelo y el viento cuenta 1 punto de fuerza más en los tramos altos (máximo 3). | Madera 7, Madera 9 |
| **Volador** | Sale sin efecto: no hay backspin y +2 al rebote. | Hierro 8, Hierro 9 |
| **Tierra** | Coges tierra antes que la bola: el dado de golpe resta 3. | Pitching wedge, Gap wedge |
| **Calvo** | Le pegas a la bola por el centro: sale rasa, el dado de golpe suma 3, no hay curva y no hay backspin. | Sand wedge, Lob wedge |

### Golpes máximos

| Golpe máximo | Efecto | Palos |
|---|---|---|
| **Potente** | +1 a cada dado de vuelo. | Drive, Madera 3 |
| **Cañonazo** | +2 al primer dado de vuelo. | Híbrido 2, Híbrido 3, Hierro 2 |
| **Bola tensa** | El viento no afecta a los tramos de vuelo. | Madera 4, Hierro 3 |
| **Rodada larga** | Si cae en calle, +3 al rebote. | Madera 5, Híbrido 4, Hierro 1 |
| **Precisión** | Al acabar el golpe, puedes mover la bola hasta 1 punto (2 cm) en cualquier dirección. | Madera 7, Hierro 5, Hierro 7, Gap wedge, Lob wedge |
| **Bola muerta** | Si cae en el green, se queda muerta: no rueda. | Madera 9, Híbrido 5, Hierro 8, Hierro 9, Pitching wedge, Sand wedge |
| **Curva libre** | Eliges el efecto lateral después de ver los dados. | Hierro 4, Hierro 6 |

## Golpes especiales

Cada palo del draft **desbloquea un golpe especial**: se puede declarar antes de tirar sin gastar carta. Las cartas del mismo nombre permiten hacer ese golpe con cualquier palo. Como mucho se hace un golpe especial por tiro. Drive y Pitching wedge no desbloquean ninguno.

| Golpe | Efecto | Lo desbloquean |
|---|---|---|
| **Stinger** | Bola rasa: todos los tramos cuentan como bajos, sin viento ni curva, pero −2 a cada dado de vuelo. Si la bola cae al agua, rebota en ella: el dado de rebote cuenta ×½ y la bola sigue rodando. Si acaba en el agua, penalización normal. | Madera 3, Madera 4, Hierro 1, Hierro 2 |
| **Bola alta** | La bola sobrevuela árboles y obstáculos altos y cae casi vertical: el rebote cuenta ×½, redondeando hacia abajo. | Madera 5, Madera 7, Madera 9, Híbrido 5 |
| **Bump & run** | Si la bola cae en calle o green, el rebote cuenta ×2. | Híbrido 2, Híbrido 3, Híbrido 4, Hierro 3 |
| **Moldear el golpe** | Eliges la curva de cada tramo de vuelo por separado (0, 1 o 2 hacia cualquier lado). | Hierro 4, Hierro 5, Hierro 6, Hierro 7 |
| **Mordida** | El backspin resta 6 en vez de 3. | Hierro 8, Hierro 9 |

El **Stinger** es la versión extendida del golpe raso: con un palo de golpe raso, además del dado de golpe, todos los tramos quedan libres del viento, a costa de distancia. Es el único golpe que puede rebotar en el agua.

## Las fichas

### Maderas

Cuatro dados: golpe, dos de vuelo y rebote. Las más largas. Las de número bajo salen rasas; las de número alto vuelan más alto y caen más suave.

#### Drive

*El más largo. Lo llevan todos los jugadores y no tiene rasgos.*

| Golpe | Vuelo | Vuelo | Rebote | Distancia |
|---|---|---|---|---|
| Rojo, violeta fuerte | Rojo, amarillo | Rojo, amarillo | Verde | 266–281 m (76–80 cm) |

- **✗ Slice:** +2 de curva a la derecha en cada tramo alto.
- **★ Potente:** +1 a cada dado de vuelo.

#### Madera 3

*Casi tan larga como el drive y más estable con viento, también desde la calle.*

| Golpe | Vuelo | Vuelo | Rebote | Distancia |
|---|---|---|---|---|
| Rojo, amarillo | Amarillo, blanco | Amarillo, blanco | Verde, azul | 246–266 m (70–76 cm) |

- **Golpe raso** (ventaja): el viento no afecta al dado de golpe.
- **Vuelo penetrante** (ventaja): con viento a favor o en contra, el viento cuenta 1 punto de fuerza menos.
- **Se engancha en el rough** (inconveniente): desde el rough, además del −2, el dado de golpe baja un grado.
- **✗ Desviada:** +1 de curva a la derecha en cada tramo alto.
- **★ Potente:** +1 a cada dado de vuelo.
- **Golpe especial: Stinger.**

#### Madera 4

*Algo más corta que la 3 y más fácil de pegar desde la calle.*

| Golpe | Vuelo | Vuelo | Rebote | Distancia |
|---|---|---|---|---|
| Amarillo, blanco | Amarillo, blanco | Blanco | Verde, azul | 242–258 m (69–74 cm) |

- **Golpe raso** (ventaja): el viento no afecta al dado de golpe.
- **Buena desde la calle** (ventaja): si golpeas desde la calle (no desde el tee), +1 al dado de golpe.
- **Se engancha en el rough** (inconveniente): desde el rough, además del −2, el dado de golpe baja un grado.
- **✗ Desviada leve:** +1 de curva a la derecha solo en el primer tramo alto.
- **★ Bola tensa:** el viento no afecta a los tramos de vuelo.
- **Golpe especial: Stinger.**

#### Madera 5

*La madera fácil: perdona el mal contacto y sale de los búnkeres de calle.*

| Golpe | Vuelo | Vuelo | Rebote | Distancia |
|---|---|---|---|---|
| Amarillo, blanco | Blanco | Blanco, verde | Verde, azul | 229–253 m (65–72 cm) |

- **Sale de la arena** (ventaja): se puede usar desde un búnker de calle, como un hierro corto.
- **Cae suave** (ventaja): si la bola cae en el green, el rebote cuenta la mitad, redondeando hacia abajo.
- **✗ Desviada leve:** +1 de curva a la derecha solo en el primer tramo alto.
- **★ Rodada larga:** si cae en calle, +3 al rebote.
- **Golpe especial: Bola alta.**

#### Madera 7

*Bola alta y suave que sale bien del rough.*

| Golpe | Vuelo | Vuelo | Rebote | Distancia |
|---|---|---|---|---|
| Blanco | Blanco, verde | Blanco, verde | Azul, verde | 216–248 m (62–71 cm) |

- **Corta la hierba** (ventaja): desde el rough no hay −2 al dado de golpe.
- **Cae suave** (ventaja): si la bola cae en el green, el rebote cuenta la mitad, redondeando hacia abajo.
- **✗ Globo:** la bola se va hacia arriba: −1 a cada dado de vuelo y el viento cuenta 1 punto de fuerza más en los tramos altos (máximo 3).
- **★ Precisión:** al acabar el golpe, puedes mover la bola hasta 1 punto (2 cm) en cualquier dirección.
- **Golpe especial: Bola alta.**

#### Madera 9

*La más alta de las maderas: sale del rough y frena, pero el viento la mueve.*

| Golpe | Vuelo | Vuelo | Rebote | Distancia |
|---|---|---|---|---|
| Blanco, verde | Blanco, verde | Verde | Azul | 203–229 m (58–65 cm) |

- **Corta la hierba** (ventaja): desde el rough no hay −2 al dado de golpe.
- **Cae suave** (ventaja): si la bola cae en el green, el rebote cuenta la mitad, redondeando hacia abajo.
- **Expuesto al viento** (inconveniente): en los tramos altos, el viento cuenta 1 punto de fuerza más (máximo 3). Sin viento no cambia nada.
- **✗ Globo:** la bola se va hacia arriba: −1 a cada dado de vuelo y el viento cuenta 1 punto de fuerza más en los tramos altos (máximo 3).
- **★ Bola muerta:** si cae en el green, se queda muerta: no rueda.
- **Golpe especial: Bola alta.**

### Híbridos

Tres dados. Entre madera y hierro: casi la distancia de un hierro largo, pero mucho más fáciles desde el rough.

#### Híbrido 2

*Pegada máxima desde cualquier sitio, también desde el rough, pero tira a la izquierda.*

| Golpe | Vuelo | Rebote | Distancia |
|---|---|---|---|
| Violeta fuerte | Rojo, violeta fuerte | Verde, azul | 201–216 m (57–62 cm) |

- **Corta la hierba** (ventaja): desde el rough no hay −2 al dado de golpe.
- **Sin backspin** (inconveniente): no se puede declarar backspin.
- **Tendencia al draw** (inconveniente): si juegas recto, el último tramo de vuelo curva 1 punto a la izquierda.
- **✗ Gancho:** +2 de curva a la izquierda en cada tramo alto.
- **★ Cañonazo:** +2 al primer dado de vuelo.
- **Golpe especial: Bump & run.**

#### Híbrido 3

*El comodín para salir lejos del rough, aunque tira a la izquierda.*

| Golpe | Vuelo | Rebote | Distancia |
|---|---|---|---|
| Rojo, violeta fuerte | Rojo, amarillo | Verde, azul | 189–208 m (54–59 cm) |

- **Corta la hierba** (ventaja): desde el rough no hay −2 al dado de golpe.
- **Sin backspin** (inconveniente): no se puede declarar backspin.
- **✗ Gancho:** +2 de curva a la izquierda en cada tramo alto.
- **★ Cañonazo:** +2 al primer dado de vuelo.
- **Golpe especial: Bump & run.**

#### Híbrido 4

*Sustituye a los hierros largos: misma distancia, mucho más fácil, también desde la arena.*

| Golpe | Vuelo | Rebote | Distancia |
|---|---|---|---|
| Rojo, amarillo | Amarillo, blanco | Verde, azul | 181–196 m (52–56 cm) |

- **Corta la hierba** (ventaja): desde el rough no hay −2 al dado de golpe.
- **Sale de la arena** (ventaja): se puede usar desde un búnker de calle, como un hierro corto.
- **✗ Desviada leve:** +1 de curva a la derecha solo en el primer tramo alto.
- **★ Rodada larga:** si cae en calle, +3 al rebote.
- **Golpe especial: Bump & run.**

#### Híbrido 5

*El híbrido más alto: perdona, sale del rough y para en el green.*

| Golpe | Vuelo | Rebote | Distancia |
|---|---|---|---|
| Amarillo, blanco | Blanco, verde | Azul | 163–181 m (47–52 cm) |

- **Corta la hierba** (ventaja): desde el rough no hay −2 al dado de golpe.
- **Buena desde la calle** (ventaja): si golpeas desde la calle (no desde el tee), +1 al dado de golpe.
- **Cae suave** (ventaja): si la bola cae en el green, el rebote cuenta la mitad, redondeando hacia abajo.
- **✗ Desviada leve:** +1 de curva a la derecha solo en el primer tramo alto.
- **★ Bola muerta:** si cae en el green, se queda muerta: no rueda.
- **Golpe especial: Bola alta.**

### Hierros

Tres dados. Los largos (1–4) son exigentes; los medios (5–7) permiten trabajar la curva; los cortos (8–9) controlan la distancia y frenan la bola.

#### Hierro 1

*Hierro de salida: bola rasa que corre mucho, pero solo rinde desde el tee.*

| Golpe | Vuelo | Rebote | Distancia |
|---|---|---|---|
| Rojo, violeta fuerte | Rojo, amarillo | Blanco, verde | 196–220 m (56–63 cm) |

- **Golpe raso** (ventaja): el viento no afecta al dado de golpe.
- **Rodada** (ventaja): si la bola cae en calle, +2 al rebote.
- **Solo desde el tee** (restricción): fuera del tee, el dado de golpe baja un grado.
- **✗ Topada:** +1 de curva a la derecha en cada tramo alto y el primer dado de vuelo resta 2.
- **★ Rodada larga:** si cae en calle, +3 al rebote.
- **Golpe especial: Stinger.**

#### Hierro 2

*Bola baja y sin efecto que no sufre con el viento, pero castiga el mal contacto.*

| Golpe | Vuelo | Rebote | Distancia |
|---|---|---|---|
| Rojo, violeta fuerte | Amarillo | Azul, verde | 189–204 m (54–58 cm) |

- **Golpe raso** (ventaja): el viento no afecta al dado de golpe.
- **Sin backspin** (inconveniente): no se puede declarar backspin.
- **✗ Topada:** +1 de curva a la derecha en cada tramo alto y el primer dado de vuelo resta 2.
- **★ Cañonazo:** +2 al primer dado de vuelo.
- **Golpe especial: Stinger.**

#### Hierro 3

*Trayectoria baja y estable: se puede tapar para jugar bajo el viento.*

| Golpe | Vuelo | Rebote | Distancia |
|---|---|---|---|
| Rojo, amarillo | Amarillo, blanco | Azul | 181–189 m (52–54 cm) |

- **Vuelo penetrante** (ventaja): con viento a favor o en contra, el viento cuenta 1 punto de fuerza menos.
- **Golpe tapado** (ventaja): antes de tirar, puedes declarar golpe tapado: −1 a cada dado de vuelo y el viento cuenta 1 punto de fuerza menos en todos los tramos.
- **✗ Topada:** +1 de curva a la derecha en cada tramo alto y el primer dado de vuelo resta 2.
- **★ Bola tensa:** el viento no afecta a los tramos de vuelo.
- **Golpe especial: Bump & run.**

#### Hierro 4

*El hierro largo más manejable: trabaja la curva y su vuelo es regular.*

| Golpe | Vuelo | Rebote | Distancia |
|---|---|---|---|
| Rojo, amarillo | Blanco | Azul, violeta | 162–184 m (46–53 cm) |

- **Trabajable** (ventaja): tiras primero el dado de golpe; después declaras el efecto lateral y tiras el resto.
- **Regular** (ventaja): si un dado de vuelo saca su cara más baja, cuenta como su segunda cara.
- **✗ Topada:** +1 de curva a la derecha en cada tramo alto y el primer dado de vuelo resta 2.
- **★ Curva libre:** eliges el efecto lateral después de ver los dados.
- **Golpe especial: Moldear el golpe.**

#### Hierro 5

*Mucho rango y control de la curva, también desde el rough, pero castiga el mal contacto.*

| Golpe | Vuelo | Rebote | Distancia |
|---|---|---|---|
| Rojo, amarillo, blanco | Blanco, verde | Azul, violeta | 145–184 m (41–53 cm) |

- **Trabajable** (ventaja): tiras primero el dado de golpe; después declaras el efecto lateral y tiras el resto.
- **Bola voladora** (ventaja): desde el rough, el dado de golpe suma 1 en vez de restar 2, pero no se puede declarar backspin.
- **✗ Topada:** +1 de curva a la derecha en cada tramo alto y el primer dado de vuelo resta 2.
- **★ Precisión:** al acabar el golpe, puedes mover la bola hasta 1 punto (2 cm) en cualquier dirección.
- **Golpe especial: Moldear el golpe.**

#### Hierro 6

*Un hierro medio que trabaja la curva y se juega bajo el viento.*

| Golpe | Vuelo | Rebote | Distancia |
|---|---|---|---|
| Amarillo, blanco | Verde | Azul, violeta | 145–168 m (41–48 cm) |

- **Trabajable** (ventaja): tiras primero el dado de golpe; después declaras el efecto lateral y tiras el resto.
- **Golpe tapado** (ventaja): antes de tirar, puedes declarar golpe tapado: −1 a cada dado de vuelo y el viento cuenta 1 punto de fuerza menos en todos los tramos.
- **✗ Desviada:** +1 de curva a la derecha en cada tramo alto.
- **★ Curva libre:** eliges el efecto lateral después de ver los dados.
- **Golpe especial: Moldear el golpe.**

#### Hierro 7

*El más versátil: curva a voluntad, sale bien del rough y perdona el mal contacto.*

| Golpe | Vuelo | Rebote | Distancia |
|---|---|---|---|
| Blanco, verde | Verde | Azul, violeta | 132–163 m (38–47 cm) |

- **Trabajable** (ventaja): tiras primero el dado de golpe; después declaras el efecto lateral y tiras el resto.
- **Bola voladora** (ventaja): desde el rough, el dado de golpe suma 1 en vez de restar 2, pero no se puede declarar backspin.
- **✗ Desviada leve:** +1 de curva a la derecha solo en el primer tramo alto.
- **★ Precisión:** al acabar el golpe, puedes mover la bola hasta 1 punto (2 cm) en cualquier dirección.
- **Golpe especial: Moldear el golpe.**

#### Hierro 8

*Para atacar el green: se ajusta la distancia y la bola frena.*

| Golpe | Vuelo | Rebote | Distancia |
|---|---|---|---|
| Blanco, verde | Verde, azul | Violeta | 125–145 m (36–41 cm) |

- **Dosificable** (ventaja): después de tirar, puedes restar 1 o 2 al último dado alto.
- **Efecto** (ventaja): el backspin resta 4 en vez de 3.
- **✗ Volador:** sale sin efecto: no hay backspin y +2 al rebote.
- **★ Bola muerta:** si cae en el green, se queda muerta: no rueda.
- **Golpe especial: Mordida.**

#### Hierro 9

*Aproximación corta con hierro: la bola frena y se queda en el green.*

| Golpe | Vuelo | Rebote | Distancia |
|---|---|---|---|
| Verde, azul | Azul | Violeta | 118–125 m (34–36 cm) |

- **Efecto** (ventaja): el backspin resta 4 en vez de 3.
- **Cae suave** (ventaja): si la bola cae en el green, el rebote cuenta la mitad, redondeando hacia abajo.
- **✗ Volador:** sale sin efecto: no hay backspin y +2 al rebote.
- **★ Bola muerta:** si cae en el green, se queda muerta: no rueda.
- **Golpe especial: Mordida.**

### Wedges

Dos dados: no hay tramo de vuelo, así que el dado de golpe cuenta como alto. Para aproximarse al green y salir del búnker.

#### Pitching wedge

*Aproximaciones de media distancia. Lo llevan todos los jugadores y no tiene rasgos.*

| Golpe | Rebote | Distancia |
|---|---|---|
| Blanco, verde | Azul, violeta | 79–111 m (23–32 cm) |

- **✗ Tierra:** coges tierra antes que la bola: el dado de golpe resta 3.
- **★ Bola muerta:** si cae en el green, se queda muerta: no rueda.

#### Gap wedge

*Cubre el hueco entre el pitching y el sand: distancia a medida.*

| Golpe | Rebote | Distancia |
|---|---|---|
| Verde, azul | Azul, violeta | 72–98 m (21–28 cm) |

- **Dosificable** (ventaja): después de tirar, puedes restar 1 o 2 al último dado alto.
- **Medio golpe** (ventaja): antes de tirar, puedes declarar que el dado de golpe cuenta la mitad, redondeando hacia arriba.
- **✗ Tierra:** coges tierra antes que la bola: el dado de golpe resta 3.
- **★ Precisión:** al acabar el golpe, puedes mover la bola hasta 1 punto (2 cm) en cualquier dirección.

#### Sand wedge

*Saca la bola del búnker y la frena, pero vuela alta.*

| Golpe | Rebote | Distancia |
|---|---|---|
| Azul, violeta | Violeta | 54–72 m (15–21 cm) |

- **Explosión** (ventaja): desde el búnker no hay golpe pesado. El dado de golpe sí baja un grado.
- **Efecto** (ventaja): el backspin resta 4 en vez de 3.
- **Expuesto al viento** (inconveniente): en los tramos altos, el viento cuenta 1 punto de fuerza más (máximo 3). Sin viento no cambia nada.
- **✗ Calvo:** le pegas a la bola por el centro: sale rasa, el dado de golpe suma 3, no hay curva y no hay backspin.
- **★ Bola muerta:** si cae en el green, se queda muerta: no rueda.

#### Lob wedge

*Golpes muy cortos y altos que caen muertos o incluso retroceden.*

| Golpe | Rebote | Distancia |
|---|---|---|
| Violeta | Violeta | 54 m (15 cm) |

- **Flop** (ventaja): antes de tirar, puedes declarar flop: el dado de golpe resta 1 y la bola no rueda (rebote 0).
- **Retroceso** (ventaja): el backspin resta 5 en vez de 3. Si el rebote queda en negativo, la bola retrocede esos puntos.
- **Expuesto al viento** (inconveniente): en los tramos altos, el viento cuenta 1 punto de fuerza más (máximo 3). Sin viento no cambia nada.
- **✗ Calvo:** le pegas a la bola por el centro: sale rasa, el dado de golpe suma 3, no hay curva y no hay backspin.
- **★ Precisión:** al acabar el golpe, puedes mover la bola hasta 1 punto (2 cm) en cualquier dirección.

## Equilibrio

Los palos largos tienen más inconvenientes, porque ya ganan en distancia. Los cortos tienen sobre todo ventajas de control.

| Palo | Ventajas | Inconvenientes y restricciones |
|---|---|---|
| Drive | 0 | 0 |
| Madera 3 | 2 | 1 |
| Madera 4 | 2 | 1 |
| Madera 5 | 2 | 0 |
| Madera 7 | 2 | 0 |
| Madera 9 | 2 | 1 |
| Híbrido 2 | 1 | 2 |
| Híbrido 3 | 1 | 1 |
| Híbrido 4 | 2 | 0 |
| Híbrido 5 | 3 | 0 |
| Hierro 1 | 2 | 1 |
| Hierro 2 | 1 | 1 |
| Hierro 3 | 2 | 0 |
| Hierro 4 | 2 | 0 |
| Hierro 5 | 2 | 0 |
| Hierro 6 | 2 | 0 |
| Hierro 7 | 2 | 0 |
| Hierro 8 | 2 | 0 |
| Hierro 9 | 2 | 0 |
| Pitching wedge | 0 | 0 |
| Gap wedge | 2 | 0 |
| Sand wedge | 2 | 1 |
| Lob wedge | 2 | 1 |

## Fuera del catálogo

Existen otros palos poco habituales que no se han incluido: maderas 11 y superiores, mini driver, híbrido 6, chipper y wedges de más de 60°. El putter no tiene ficha: se usa siempre en el green (ver [`green.md`](green.md)).

## Pendiente

- Decidir qué hacer con Gap wedge, Sand wedge y Lob wedge, que ahora quedan fuera del draft.
- Medir con el simulador cuánto vale cada rasgo y equilibrar los palos.
- El hueco entre el Hierro 9 (121 m de media) y el Pitching wedge (95 m) es el mayor de la escalera.
