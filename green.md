# El green: minijuego de putt

Cuando la bola llega al green, el putt se juega en un fieltro aparte. Se tira **un solo dado, del color que quiera el jugador**, que marca la fuerza. **El ángulo y la fuerza se calculan a ojo**: en el green no se mide nada antes de tirar.

## Escala y material

- **Escala del green: 1 punto de dado = 3 cm en el fieltro.** Es distinta de la del recorrido (2 cm por punto).
- **Fieltro** de unos 60 × 45 cm (20 × 15 puntos), con una cuadrícula suave de A a E y de 1 a 5.
- **Hoyo:** círculo de 3 cm (1 punto). Cada fieltro tiene 3 o 4 posiciones de hoyo marcadas (A, B, C…).
- **Regla de putt:** transparente, marcada cada 3 cm, de otro color que la del recorrido.
- **Marcador de apunte:** una ficha pequeña, por ejemplo un cono.
- **3 plantillas de caída:** curvas transparentes (suave, media y fuerte), con marcas cada 3 cm a lo largo de la curva. Se pueden dar la vuelta para curvar a izquierda o derecha.
- **Fichas de caída:** flechas de cartón grueso con una fuerza de 1 a 3. Alrededor de cada flecha van marcados los sectores de ±30° (cuesta abajo y cuesta arriba).

| Dado | Distancia en el fieltro |
|---|---|
| Violeta | 9–15 cm |
| Azul | 15–24 cm |
| Verde | 18–27 cm |
| Blanco | 24–30 cm |
| Amarillo | 27–33 cm |
| Rojo | 27–36 cm |
| Violeta fuerte | 30–42 cm |

## Preparar el green

La carta de cada hoyo indica:

- en qué posición está el hoyo;
- dónde se colocan las fichas de caída, con qué dirección y fuerza;
- si el green tiene una loma (una línea que lo divide en dos zonas con caídas distintas).

Con un fieltro liso y unas 6 fichas se pueden montar los 18 greens.

**Pasar la bola del recorrido al fieltro:** el green del tapete del recorrido lleva una cuadrícula pequeña de A a E y de 1 a 5, igual que la del fieltro. La bola se coloca en la misma casilla del fieltro.

## Cómo se juega un putt

1. **Leer el green.** Mirar las fichas de caída.
2. **Apuntar a ojo.** Colocar el marcador de apunte donde se quiere apuntar, compensando la caída. No se puede medir.
3. **Elegir la fuerza a ojo.** Elegir un dado de cualquier color.
4. **Tirar el dado.**
5. **Resolver el recorrido.** Colocar la regla o la plantilla saliendo de la bola en dirección al marcador. La bola avanza lo que marca el dado, con la caída aplicada.
6. **Comprobar si entra** según la velocidad con la que pasa por el hoyo.

## Las caídas

La dirección del putt se compara con la ficha de caída de la zona donde está la bola:

| Dirección del putt | Qué se usa | Efecto |
|---|---|---|
| **Cuesta abajo** (a favor de la flecha, ±30°) | Regla recta | El dado suma la fuerza de la caída |
| **Cuesta arriba** (contra la flecha, ±30°) | Regla recta | El dado resta la fuerza |
| **De lado** (el resto de ángulos) | Plantilla de esa fuerza (1 suave, 2 media, 3 fuerte), curvando hacia abajo | El dado no cambia |

La curva de las plantillas se cierra a medida que avanza: un putt corto apenas curva y uno largo curva mucho al final, cuando la bola va lenta.

**Greens con loma:** si la bola cruza a otra zona, en el punto de cruce se cambia de regla o plantilla y se sigue con el recorrido que le queda, aplicando la caída de la nueva zona.

## Embocar

Si el recorrido pasa por encima del hoyo, se cuentan los puntos que le quedaban por recorrer al llegar:

| Puntos que le quedaban | Resultado |
|---|---|
| **0–2** | Entra |
| **3–4** | Toca el borde y no entra: la bola se queda 1 punto por detrás del hoyo |
| **5 o más** | Pasa por encima y recorre la distancia completa |

## Putts cortos y casos especiales

- **Putt dado:** si la bola acaba a 1 punto (3 cm) o menos del hoyo, se emboca con un golpe más, sin tirar.
- **Putt suave:** declarado antes de tirar, el dado cuenta la mitad, redondeando hacia arriba. Un violeta da entonces 2–3 puntos (6–9 cm).
- **Salirse del fieltro:** la bola se coloca en el borde por donde salió y se juega desde ahí, sin penalización.

## Cartas para el green

Se añaden al mazo de cartas de habilidad (ver [`cartas.md`](cartas.md)):

| Carta | Efecto | Copias |
|---|---|---|
| **Leer la caída** | Puedes colocar la plantilla antes de apuntar: es la única forma de medir en el green. | 1 |
| **Ojo de caddie** | Mides la distancia al hoyo antes de elegir el dado. | 1 |
| **Putt firme** | La bola entra aunque le queden 3–4 puntos al pasar por el hoyo. | 1 |

Como cada jugador solo tiene 2 cartas por hoyo, elegir una carta de green significa renunciar a una carta para el golpe largo.

Las cartas generales también sirven en el green. Golpe perfecto es la más fuerte allí: eliges el valor exacto del dado.

## Ejemplo

La bola está a 25 cm del hoyo. Hay una caída de fuerza 2 que cruza el putt de izquierda a derecha.

1. El jugador ve que el putt va de lado y pone el marcador unos 5 cm a la izquierda del hoyo.
2. Elige el blanco, que da 24–30 cm.
3. Sale un 9, es decir, 27 cm.
4. Coloca la plantilla de caída media saliendo de la bola hacia el marcador. La curva pasa por el hoyo a los 24 cm, con 1 punto todavía por recorrer: entra.

## Simulador

El simulador (`index.html`) incluye el minijuego: fieltro con fichas de caída, cuatro greens de ejemplo (llano, caída lateral, loma y rápido), tres posiciones de hoyo y una tabla con el porcentaje de putts que entran con cada dado para el apunte elegido.

## Pendiente

- Elegir entre 3 cm por punto (fieltro de 60 × 45 cm) y 4 cm por punto (unos 80 × 60 cm).
- Decidir si se recoge la bola después del tercer putt.
- Comprobar en mesa que la ventana de 0–2 puntos para embocar no es demasiado estricta. En el simulador, desde 32 cm con buen apunte, el mejor dado entra la mitad de las veces.
