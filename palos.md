# Palos

Cada palo tiene una ficha: qué dados tira en cada tramo y sus **rasgos**, las peculiaridades que lo distinguen de los demás. Los datos de este documento también están en [`palos.json`](palos.json), y las fichas para imprimir en [`fichas.html`](https://tortajet.github.io/golf-dados/fichas.html).

## Cómo se lee una ficha

- **Tramos:** un dado por tramo, en orden: golpe, vuelo (si lo hay) y rebote. Los puntos de color son los dados permitidos en cada tramo (ver [`golpe.md`](golpe.md)).
- **Rasgos:** reglas propias del palo. Cada rasgo dice a qué tramo afecta y si es una ventaja, un inconveniente o una restricción.
- **Distancia:** media con la combinación de dados más corta y la más larga que permite el palo, cayendo en calle, sin viento, sin efecto y sin contar los rasgos.

## Rasgos

Los rasgos tienen nombre y regla fijos, para que el mismo rasgo signifique siempre lo mismo en todos los palos del catálogo.

| Rasgo | Tramo | Tipo | Regla |
|---|---|---|---|
| **Golpe raso** | Golpe | Ventaja | El viento no afecta al dado de golpe. |
| **Potente** | Golpe | Ventaja | Si el dado de golpe saca su cara más alta, +1 a cada dado de vuelo. |
| **Corta la hierba** | Golpe | Ventaja | Desde el rough no hay −2 al dado de golpe. |
| **Medio golpe** | Golpe | Ventaja | Antes de tirar, puedes declarar que el dado de golpe cuenta la mitad, redondeando hacia arriba. |
| **Explosión** | Golpe | Ventaja | Desde el búnker no hay golpe pesado. El dado de golpe sí baja un grado. |
| **Exigente** | Golpe | Inconveniente | Si el dado de golpe saca su cara más baja, además del golpe fallado, el primer dado de vuelo resta 2. |
| **Se engancha en el rough** | Golpe | Inconveniente | Desde el rough, además del −2, el dado de golpe baja un grado. |
| **Vuelo penetrante** | Vuelo | Ventaja | Con viento a favor o en contra, el viento cuenta 1 punto de fuerza menos. |
| **Trabajable** | Vuelo | Ventaja | Tiras primero el dado de golpe; después declaras el efecto lateral y tiras el resto. |
| **Dosificable** | Vuelo | Ventaja | Después de tirar, puedes restar 1 o 2 al dado de vuelo. |
| **Expuesto al viento** | Tramos altos | Inconveniente | En los tramos altos, el viento cuenta 1 punto de fuerza más (máximo 3). Sin viento no cambia nada. |
| **Efecto** | Rebote | Ventaja | El backspin resta 4 en vez de 3. |
| **Retroceso** | Rebote | Ventaja | El backspin resta 5 en vez de 3. Si el rebote queda en negativo, la bola retrocede esos puntos. |
| **Sin backspin** | Rebote | Inconveniente | No se puede declarar backspin. |
| **Solo desde el tee** | Palo | Restricción | Fuera del tee, el dado de golpe baja un grado. |

**Tramos altos** son los de vuelo y, en los palos de 2 dados, también el de golpe.

**Cartas y rasgos.** Si una carta y un rasgo cambian lo mismo, manda la carta. Por ejemplo, con la carta Mordida el backspin resta 6, aunque el palo tenga Efecto o Retroceso. Con Stinger los tramos de vuelo son bajos, así que Expuesto al viento no se aplica.

## Las fichas

### Drive

*El más largo, pero solo rinde desde el tee y sufre con el viento.*

| Golpe | Vuelo | Vuelo | Rebote | Distancia |
|---|---|---|---|---|
| Rojo, violeta fuerte | Rojo, amarillo | Rojo, amarillo | Verde | 266–281 m (76–80 cm) |

- **Golpe raso** (ventaja): el viento no afecta al dado de golpe.
- **Potente** (ventaja): si el dado de golpe saca su cara más alta, +1 a cada dado de vuelo.
- **Expuesto al viento** (inconveniente): en los tramos altos, el viento cuenta 1 punto de fuerza más.
- **Solo desde el tee** (restricción): fuera del tee, el dado de golpe baja un grado.

### Madera 3

*Casi tan larga como el drive y más estable con viento, también desde la calle.*

| Golpe | Vuelo | Vuelo | Rebote | Distancia |
|---|---|---|---|---|
| Rojo, amarillo | Amarillo, blanco | Amarillo, blanco | Verde, azul | 246–266 m (70–76 cm) |

- **Golpe raso** (ventaja): el viento no afecta al dado de golpe.
- **Vuelo penetrante** (ventaja): con viento a favor o en contra, el viento cuenta 1 punto de fuerza menos.
- **Se engancha en el rough** (inconveniente): desde el rough, además del −2, el dado de golpe baja un grado.

### Híbrido

*El comodín para salir lejos del rough.*

| Golpe | Vuelo | Rebote | Distancia |
|---|---|---|---|
| Rojo, violeta fuerte | Rojo, amarillo | Verde, azul | 189–208 m (54–59 cm) |

- **Corta la hierba** (ventaja): desde el rough no hay −2 al dado de golpe.
- **Sin backspin** (inconveniente): no se puede declarar backspin.

### Hierro 5

*Mucho rango y control de la curva, pero castiga el mal contacto.*

| Golpe | Vuelo | Rebote | Distancia |
|---|---|---|---|
| Rojo, amarillo, blanco | Blanco, verde | Azul, violeta | 145–184 m (41–53 cm) |

- **Trabajable** (ventaja): tiras primero el dado de golpe; después declaras el efecto lateral y tiras el resto.
- **Exigente** (inconveniente): si el dado de golpe saca su cara más baja, además del golpe fallado, el dado de vuelo resta 2.

### Hierro 8

*Para atacar el green: se ajusta la distancia y la bola frena.*

| Golpe | Vuelo | Rebote | Distancia |
|---|---|---|---|
| Blanco, verde | Verde, azul | Violeta | 125–145 m (36–41 cm) |

- **Dosificable** (ventaja): después de tirar, puedes restar 1 o 2 al dado de vuelo.
- **Efecto** (ventaja): el backspin resta 4 en vez de 3.

### Pitching

*Aproximaciones de media distancia, con golpe completo o medio.*

| Golpe | Rebote | Distancia |
|---|---|---|
| Blanco, verde | Azul, violeta | 79–111 m (23–32 cm) |

- **Medio golpe** (ventaja): antes de tirar, puedes declarar que el dado de golpe cuenta la mitad, redondeando hacia arriba.
- **Efecto** (ventaja): el backspin resta 4 en vez de 3.

### Wedge

*Saca la bola del búnker y la para en seco, pero vuela alta.*

| Golpe | Rebote | Distancia |
|---|---|---|
| Azul, violeta | Violeta | 54–72 m (15–21 cm) |

- **Explosión** (ventaja): desde el búnker no hay golpe pesado. El dado de golpe sí baja un grado.
- **Retroceso** (ventaja): el backspin resta 5 en vez de 3. Si el rebote queda en negativo, la bola retrocede esos puntos.
- **Expuesto al viento** (inconveniente): el dado de golpe cuenta como alto, así que el viento cuenta 1 punto de fuerza más.

## Equilibrio

Los palos largos tienen más inconvenientes, porque ya ganan en distancia. Los cortos tienen sobre todo ventajas de control.

| Palo | Ventajas | Inconvenientes y restricciones |
|---|---|---|
| Drive | 2 | 2 |
| Madera 3 | 2 | 1 |
| Híbrido | 1 | 1 |
| Hierro 5 | 1 | 1 |
| Hierro 8 | 2 | 0 |
| Pitching | 2 | 0 |
| Wedge | 2 | 1 |

## Elegir los palos del hoyo (propuesta)

- Al empezar cada hoyo, después de revelar el hoyo y su carta de viento, cada jugador elige **3 o 4 palos**. El putter no cuenta: siempre se lleva.
- Elegir después de ver el viento hace que los rasgos de viento pesen en la decisión: con fuerza 3, el Drive (Expuesto al viento) es arriesgado y la Madera 3 se vuelve atractiva.

## Pendiente

- Decidir si son 3 o 4 palos por hoyo.
- **Búnker sin palo válido:** desde un búnker de green solo valen Pitching y Wedge. Si el jugador no lleva ninguno, hace falta una regla. Propuesta: juega con el palo más corto que lleve y el dado de golpe baja dos grados.
- Aplicar los rasgos en el simulador y medir el efecto de cada uno. Ahora el simulador solo aplica Golpe raso.
- Crear el catálogo: variantes de cada familia (maderas, híbridos, hierros, wedges) que combinan los mismos rasgos de otra forma.
