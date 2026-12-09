#!/usr/bin/env python3
"""Genera palos.json, palos.md y el catálogo del simulador (index.html) a partir de la definición del catálogo de palos.

Uso: python3 tools/palos.py   (desde la raíz del repo)

Las distancias se calculan con las caras de los dados de DADOS: media de la
combinación más corta y de la más larga que permite cada palo, cayendo en
calle, sin viento, sin efecto y sin rasgos. 1 punto = 7 m = 2 cm.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

DADOS = {
    'violeta': [3, 3, 4, 4, 4, 5],
    'azul': [5, 6, 6, 7, 7, 8],
    'verde': [6, 7, 7, 8, 8, 9],
    'blanco': [8, 9, 9, 10, 10, 10],
    'amarillo': [9, 9, 10, 10, 11, 11],
    'rojo': [9, 10, 10, 11, 11, 12],
    'fuerte': [10, 10, 11, 12, 13, 14],
}
NOMBRE_DADO = {'violeta': 'violeta', 'azul': 'azul', 'verde': 'verde', 'blanco': 'blanco',
               'amarillo': 'amarillo', 'rojo': 'rojo', 'fuerte': 'violeta fuerte'}
CORTO = {'Vi': 'violeta', 'A': 'azul', 'Ve': 'verde', 'B': 'blanco', 'Am': 'amarillo', 'R': 'rojo', 'F': 'fuerte'}

RASGOS = {
    'golpe_raso': ('Golpe raso', 'golpe', 'ventaja', 'El viento no afecta al dado de golpe.'),
    'desde_calle': ('Buena desde la calle', 'golpe', 'ventaja', 'Si golpeas desde la calle (no desde el tee), +1 al dado de golpe.'),
    'sale_arena': ('Sale de la arena', 'golpe', 'ventaja', 'Se puede usar desde un búnker de calle, como un hierro corto.'),
    'voladora': ('Bola voladora', 'golpe', 'ventaja', 'Desde el rough, el dado de golpe suma 1 en vez de restar 2, pero no se puede declarar backspin.'),
    'tapado': ('Golpe tapado', 'golpe', 'ventaja', 'Antes de tirar, puedes declarar golpe tapado: −1 a cada dado de vuelo y el viento cuenta 1 punto de fuerza menos en todos los tramos.'),
    'corta_hierba': ('Corta la hierba', 'golpe', 'ventaja', 'Desde el rough no hay −2 al dado de golpe.'),
    'medio_golpe': ('Medio golpe', 'golpe', 'ventaja', 'Antes de tirar, puedes declarar que el dado de golpe cuenta la mitad, redondeando hacia arriba.'),
    'explosion': ('Explosión', 'golpe', 'ventaja', 'Desde el búnker no hay golpe pesado. El dado de golpe sí baja un grado.'),
    'flop': ('Flop', 'golpe', 'ventaja', 'Antes de tirar, puedes declarar flop: el dado de golpe resta 1 y la bola no rueda (rebote 0).'),
    'se_engancha': ('Se engancha en el rough', 'golpe', 'inconveniente', 'Desde el rough, además del −2, el dado de golpe baja un grado.'),
    'penetrante': ('Vuelo penetrante', 'vuelo', 'ventaja', 'Con viento a favor o en contra, el viento cuenta 1 punto de fuerza menos.'),
    'regular': ('Regular', 'vuelo', 'ventaja', 'Si un dado de vuelo saca su cara más baja, cuenta como su segunda cara.'),
    'tendencia_draw': ('Tendencia al draw', 'vuelo', 'inconveniente', 'Si juegas recto, el último tramo de vuelo curva 1 punto a la izquierda.'),
    'trabajable': ('Trabajable', 'vuelo', 'ventaja', 'Tiras primero el dado de golpe; después declaras el efecto lateral y tiras el resto.'),
    'dosificable': ('Dosificable', 'alto', 'ventaja', 'Después de tirar, puedes restar 1 o 2 al último dado alto.'),
    'expuesto': ('Expuesto al viento', 'alto', 'inconveniente', 'En los tramos altos, el viento cuenta 1 punto de fuerza más (máximo 3). Sin viento no cambia nada.'),
    'efecto': ('Efecto', 'rebote', 'ventaja', 'El backspin resta 4 en vez de 3.'),
    'retroceso': ('Retroceso', 'rebote', 'ventaja', 'El backspin resta 5 en vez de 3. Si el rebote queda en negativo, la bola retrocede esos puntos.'),
    'rodada': ('Rodada', 'rebote', 'ventaja', 'Si la bola cae en calle, +2 al rebote.'),
    'cae_suave': ('Cae suave', 'rebote', 'ventaja', 'Si la bola cae en el green, el rebote cuenta la mitad, redondeando hacia abajo.'),
    'sin_backspin': ('Sin backspin', 'rebote', 'inconveniente', 'No se puede declarar backspin.'),
    'solo_tee': ('Solo desde el tee', 'palo', 'restriccion', 'Fuera del tee, el dado de golpe baja un grado.'),
}

# Fallo y golpe máximo: los marca el dado de golpe. Cara ✗ (la más baja, 1 de cada 6) y cara ★ (la más alta, 1 de cada 6).
FALLOS = {
    'slice': ('Slice', '+2 de curva a la derecha en cada tramo alto.'),
    'desviada': ('Desviada', '+1 de curva a la derecha en cada tramo alto.'),
    'desviada_leve': ('Desviada leve', '+1 de curva a la derecha solo en el primer tramo alto.'),
    'gancho': ('Gancho', '+2 de curva a la izquierda en cada tramo alto.'),
    'topada': ('Topada', '+1 de curva a la derecha en cada tramo alto y el primer dado de vuelo resta 2.'),
    'globo': ('Globo', 'La bola se va hacia arriba: −1 a cada dado de vuelo y el viento cuenta 1 punto de fuerza más en los tramos altos (máximo 3).'),
    'volador': ('Volador', 'Sale sin efecto: no hay backspin y +2 al rebote.'),
    'tierra': ('Tierra', 'Coges tierra antes que la bola: el dado de golpe resta 3.'),
    'calvo': ('Calvo', 'Le pegas a la bola por el centro: sale rasa, el dado de golpe suma 3, no hay curva y no hay backspin.'),
}
MAXIMOS = {
    'potente': ('Potente', '+1 a cada dado de vuelo.'),
    'canonazo': ('Cañonazo', '+2 al primer dado de vuelo.'),
    'bola_tensa': ('Bola tensa', 'El viento no afecta a los tramos de vuelo.'),
    'rodada_larga': ('Rodada larga', 'Si cae en calle, +3 al rebote.'),
    'precision': ('Precisión', 'Al acabar el golpe, puedes mover la bola hasta 1 punto (2 cm) en cualquier dirección.'),
    'frena': ('Bola muerta', 'Si cae en el green, se queda muerta: no rueda.'),
    'curva_libre': ('Curva libre', 'Eliges el efecto lateral después de ver los dados.'),
}
# palo: (fallo, máximo)
CARAS = {
    'drive': ('slice', 'potente'), 'madera3': ('desviada', 'potente'), 'madera4': ('desviada_leve', 'bola_tensa'),
    'madera5': ('desviada_leve', 'rodada_larga'), 'madera7': ('globo', 'precision'), 'madera9': ('globo', 'frena'),
    'hibrido2': ('gancho', 'canonazo'), 'hibrido3': ('gancho', 'canonazo'), 'hibrido4': ('desviada_leve', 'rodada_larga'),
    'hibrido5': ('desviada_leve', 'frena'),
    'hierro1': ('topada', 'rodada_larga'), 'hierro2': ('topada', 'canonazo'), 'hierro3': ('topada', 'bola_tensa'),
    'hierro4': ('topada', 'curva_libre'), 'hierro5': ('topada', 'precision'), 'hierro6': ('desviada', 'curva_libre'),
    'hierro7': ('desviada_leve', 'precision'), 'hierro8': ('volador', 'frena'), 'hierro9': ('volador', 'frena'),
    'pitching': ('tierra', 'frena'), 'gap': ('tierra', 'precision'), 'sand': ('calvo', 'frena'), 'lob': ('calvo', 'precision'),
}

# Golpes especiales: el palo los desbloquea sin carta; la carta del mismo nombre permite hacerlos con cualquier palo.
GOLPES = {
    'stinger': ('Stinger', 'stinger', 'Bola rasa: todos los tramos cuentan como bajos, sin viento ni curva, pero −2 a cada dado de vuelo. Si la bola cae al agua, rebota en ella: el dado de rebote cuenta ×½ y la bola sigue rodando. Si acaba en el agua, penalización normal.'),
    'bola_alta': ('Bola alta', 'bola-alta', 'La bola sobrevuela árboles y obstáculos altos y cae casi vertical: el rebote cuenta ×½, redondeando hacia abajo.'),
    'bump': ('Bump & run', 'bump-and-run', 'Si la bola cae en calle o green, el rebote cuenta ×2.'),
    'moldear': ('Moldear el golpe', 'moldear-el-golpe', 'Eliges la curva de cada tramo de vuelo por separado (0, 1 o 2 hacia cualquier lado).'),
    'mordida': ('Mordida', 'mordida', 'El backspin resta 6 en vez de 3.'),
}
GOLPE_DE = {
    'madera3': 'stinger', 'madera4': 'stinger', 'hierro1': 'stinger', 'hierro2': 'stinger',
    'madera5': 'bola_alta', 'madera7': 'bola_alta', 'madera9': 'bola_alta', 'hibrido5': 'bola_alta',
    'hibrido2': 'bump', 'hibrido3': 'bump', 'hibrido4': 'bump', 'hierro3': 'bump',
    'hierro4': 'moldear', 'hierro5': 'moldear', 'hierro6': 'moldear', 'hierro7': 'moldear',
    'hierro8': 'mordida', 'hierro9': 'mordida',
}

FIJOS = ['drive', 'pitching']          # siempre en la bolsa de todos los jugadores
DRAFT_FAMILIAS = ['madera', 'hibrido', 'hierro']
POR_DRAFT = 2

FAMILIAS = [
    ('madera', 'Maderas', 'Cuatro dados: golpe, dos de vuelo y rebote. Las más largas. Las de número bajo salen rasas; las de número alto vuelan más alto y caen más suave.'),
    ('hibrido', 'Híbridos', 'Tres dados. Entre madera y hierro: casi la distancia de un hierro largo, pero mucho más fáciles desde el rough.'),
    ('hierro', 'Hierros', 'Tres dados. Los largos (1–4) son exigentes; los medios (5–7) permiten trabajar la curva; los cortos (8–9) controlan la distancia y frenan la bola.'),
    ('wedge', 'Wedges', 'Dos dados: no hay tramo de vuelo, así que el dado de golpe cuenta como alto. Para aproximarse al green y salir del búnker.'),
]

# id, nombre, familia, papel, tramos ('golpe|vuelo...|rebote' con colores abreviados), rasgos
PALOS = [
    ('drive', 'Drive', 'madera', 'El más largo. Lo llevan todos los jugadores y no tiene rasgos.', 'R F|R Am|R Am|Ve', []),
    ('madera3', 'Madera 3', 'madera', 'Casi tan larga como el drive y más estable con viento, también desde la calle.', 'R Am|Am B|Am B|Ve A', ['golpe_raso', 'penetrante', 'se_engancha']),
    ('madera4', 'Madera 4', 'madera', 'Algo más corta que la 3 y más fácil de pegar desde la calle.', 'Am B|Am B|B|Ve A', ['golpe_raso', 'desde_calle', 'se_engancha']),
    ('madera5', 'Madera 5', 'madera', 'La madera fácil: perdona el mal contacto y sale de los búnkeres de calle.', 'Am B|B|B Ve|Ve A', ['sale_arena', 'cae_suave']),
    ('madera7', 'Madera 7', 'madera', 'Bola alta y suave que sale bien del rough.', 'B|B Ve|B Ve|A Ve', ['corta_hierba', 'cae_suave']),
    ('madera9', 'Madera 9', 'madera', 'La más alta de las maderas: sale del rough y frena, pero el viento la mueve.', 'B Ve|B Ve|Ve|A', ['corta_hierba', 'cae_suave', 'expuesto']),
    ('hibrido2', 'Híbrido 2', 'hibrido', 'Pegada máxima desde cualquier sitio, también desde el rough, pero tira a la izquierda.', 'F|R F|Ve A', ['corta_hierba', 'sin_backspin', 'tendencia_draw']),
    ('hibrido3', 'Híbrido 3', 'hibrido', 'El comodín para salir lejos del rough, aunque tira a la izquierda.', 'R F|R Am|Ve A', ['corta_hierba', 'sin_backspin']),
    ('hibrido4', 'Híbrido 4', 'hibrido', 'Sustituye a los hierros largos: misma distancia, mucho más fácil, también desde la arena.', 'R Am|Am B|Ve A', ['corta_hierba', 'sale_arena']),
    ('hibrido5', 'Híbrido 5', 'hibrido', 'El híbrido más alto: perdona, sale del rough y para en el green.', 'Am B|B Ve|A', ['corta_hierba', 'desde_calle', 'cae_suave']),
    ('hierro1', 'Hierro 1', 'hierro', 'Hierro de salida: bola rasa que corre mucho, pero solo rinde desde el tee.', 'R F|R Am|B Ve', ['golpe_raso', 'rodada', 'solo_tee']),
    ('hierro2', 'Hierro 2', 'hierro', 'Bola baja y sin efecto que no sufre con el viento, pero castiga el mal contacto.', 'R F|Am|A Ve', ['golpe_raso', 'sin_backspin']),
    ('hierro3', 'Hierro 3', 'hierro', 'Trayectoria baja y estable: se puede tapar para jugar bajo el viento.', 'R Am|Am B|A', ['penetrante', 'tapado']),
    ('hierro4', 'Hierro 4', 'hierro', 'El hierro largo más manejable: trabaja la curva y su vuelo es regular.', 'R Am|B|A Vi', ['trabajable', 'regular']),
    ('hierro5', 'Hierro 5', 'hierro', 'Mucho rango y control de la curva, también desde el rough, pero castiga el mal contacto.', 'R Am B|B Ve|A Vi', ['trabajable', 'voladora']),
    ('hierro6', 'Hierro 6', 'hierro', 'Un hierro medio que trabaja la curva y se juega bajo el viento.', 'Am B|Ve|A Vi', ['trabajable', 'tapado']),
    ('hierro7', 'Hierro 7', 'hierro', 'El más versátil: curva a voluntad, sale bien del rough y perdona el mal contacto.', 'B Ve|Ve|A Vi', ['trabajable', 'voladora']),
    ('hierro8', 'Hierro 8', 'hierro', 'Para atacar el green: se ajusta la distancia y la bola frena.', 'B Ve|Ve A|Vi', ['dosificable', 'efecto']),
    ('hierro9', 'Hierro 9', 'hierro', 'Aproximación corta con hierro: la bola frena y se queda en el green.', 'Ve A|A|Vi', ['efecto', 'cae_suave']),
    ('pitching', 'Pitching wedge', 'wedge', 'Aproximaciones de media distancia. Lo llevan todos los jugadores y no tiene rasgos.', 'B Ve|A Vi', []),
    ('gap', 'Gap wedge', 'wedge', 'Cubre el hueco entre el pitching y el sand: distancia a medida.', 'Ve A|A Vi', ['dosificable', 'medio_golpe']),
    ('sand', 'Sand wedge', 'wedge', 'Saca la bola del búnker y la frena, pero vuela alta.', 'A Vi|Vi', ['explosion', 'efecto', 'expuesto']),
    ('lob', 'Lob wedge', 'wedge', 'Golpes muy cortos y altos que caen muertos o incluso retroceden.', 'Vi|Vi', ['flop', 'retroceso', 'expuesto']),
]

TRAMO_N = {'golpe': 'Golpe', 'vuelo': 'Vuelo', 'rebote': 'Rebote', 'alto': 'Tramos altos', 'palo': 'Palo'}
TIPO_N = {'ventaja': 'Ventaja', 'inconveniente': 'Inconveniente', 'restriccion': 'Restricción'}


def media(d):
    return sum(DADOS[d]) / 6


def construir():
    palos = []
    for pid, nombre, fam, papel, tramos, rasgos in PALOS:
        grupos = [[CORTO[x] for x in g.split()] for g in tramos.split('|')]
        roles = ['golpe'] + ['vuelo'] * (len(grupos) - 2) + ['rebote']
        lo = sum(min(media(d) for d in g) for g in grupos)
        hi = sum(max(media(d) for d in g) for g in grupos)
        for r in rasgos:
            assert r in RASGOS, r
        palos.append({
            'id': pid, 'nombre': nombre, 'familia': fam, 'papel': papel,
            'tramos': [{'tramo': t, 'dados': g} for t, g in zip(roles, grupos)],
            'rasgos': rasgos,
            'distancia': {'m': [round(lo * 7), round(hi * 7)], 'cm': [round(lo * 2), round(hi * 2)]},
            'bolsa': 'fijo' if pid in FIJOS else 'draft' if fam in DRAFT_FAMILIAS else 'fuera',
            'golpe': GOLPE_DE.get(pid),
            'fallo': CARAS[pid][0], 'maximo': CARAS[pid][1],
        })
    usados = {r for p in palos for r in p['rasgos']}
    assert usados == set(RASGOS), set(RASGOS) ^ usados
    assert {p['fallo'] for p in palos} == set(FALLOS) and {p['maximo'] for p in palos} == set(MAXIMOS)
    return {
        'version': 3,
        'notas': 'Catálogo de palos. Cada jugador lleva Drive y Pitching wedge fijos, 2 palos del draft (maderas, híbridos y hierros) y el putter. Distancia: media con la combinación de dados más corta y la más larga que permite el palo, cayendo en calle, sin viento ni efecto ni rasgos. Generado con tools/palos.py.',
        'bolsa': {'fijos': FIJOS, 'draft': POR_DRAFT, 'familias_draft': DRAFT_FAMILIAS},
        'familias': [{'id': f, 'nombre': n, 'descripcion': d} for f, n, d in FAMILIAS],
        'rasgos': {k: {'nombre': n, 'tramo': t, 'tipo': ti, 'efecto': e} for k, (n, t, ti, e) in RASGOS.items()},
        'golpes': {k: {'nombre': n, 'carta': c, 'efecto': e} for k, (n, c, e) in GOLPES.items()},
        'fallos': {k: {'nombre': n, 'efecto': e} for k, (n, e) in FALLOS.items()},
        'maximos': {k: {'nombre': n, 'efecto': e} for k, (n, e) in MAXIMOS.items()},
        'palos': palos,
    }


def rng(a, b, u):
    return f'{a} {u}' if a == b else f'{a}–{b} {u}'


def dados_txt(g):
    t = ', '.join(NOMBRE_DADO[d] for d in g)
    return t[0].upper() + t[1:]


def markdown(cat):
    R = cat['rasgos']
    o = []
    w = o.append
    w('# Palos\n')
    w('Catálogo de palos del juego. Cada ficha dice qué dados tira el palo en cada tramo y sus **rasgos**, las peculiaridades que lo distinguen de los demás. Los datos también están en [`palos.json`](palos.json), y las fichas para imprimir en [`fichas.html`](https://tortajet.github.io/golf-dados/fichas.html).\n')
    w('> Este documento se genera con `python3 tools/palos.py`. Para cambiar un palo o un rasgo, edita el script y vuelve a ejecutarlo.\n')
    w('## La bolsa y el draft\n')
    w('Cada jugador lleva **4 palos**, más el putter:\n')
    w('- **Drive y Pitching wedge**, que lleva todo el mundo. Son los palos de referencia: no tienen rasgos, pero sí fallo y golpe máximo.')
    w('- **2 palos del draft**, elegidos entre las maderas, los híbridos y los hierros. Son los que tienen rasgos.\n')
    w('Con el Pitching wedge siempre en la bolsa, todos los jugadores tienen un palo corto y un palo válido para salir de cualquier búnker.\n')
    w('### Draft de palos\n')
    w('1. Al empezar la partida se ponen boca arriba las fichas de draft: maderas (salvo el Drive), híbridos y hierros. Hay una ficha de cada palo.')
    w('2. **Primera ronda:** cada jugador elige 1 palo, por turnos. El orden se sortea.')
    w('3. **Segunda ronda:** cada jugador elige otro palo, en orden inverso: quien eligió el último elige ahora el primero.')
    w('4. **Cambio en cada hoyo:** después de revelar el hoyo y su carta de viento, cada jugador puede cambiar 1 de sus 2 palos por uno de los que siguen en la mesa. Empieza quien hizo peor resultado en el hoyo anterior. Así el viento sigue pesando en la elección.\n')
    n = sum(p['bolsa'] == 'draft' for p in cat['palos'])
    w(f'Hay {n} fichas de draft, así que con 6 jugadores (12 elecciones) quedan {n - 12} en la mesa para los cambios.\n')
    fuera = [p['nombre'] for p in cat['palos'] if p['bolsa'] == 'fuera']
    if fuera:
        w(f"**Fuera del draft:** {', '.join(fuera)}. Siguen en el catálogo, pero de momento no se juegan.\n")
    w('El simulador (`index.html`) tiene el catálogo completo y esta bolsa, y aplica todos los rasgos, fallos y golpes máximos salvo Trabajable y Curva libre, que solo cambian el orden de las decisiones en la mesa.\n')
    w('## Cómo se lee una ficha\n')
    w('- **Tramos:** un dado por tramo, en orden: golpe, vuelo (si lo hay) y rebote, con los colores permitidos en cada uno.')
    w('- **✗ Fallo y ★ golpe máximo:** lo que pasa cuando el dado de golpe saca su cara más baja o la más alta.')
    w('- **Rasgos:** reglas propias del palo. Cada rasgo dice a qué tramo afecta y si es una ventaja, un inconveniente o una restricción.')
    w('- **Distancia:** media con la combinación de dados más corta y la más larga que permite el palo, cayendo en calle, sin viento, sin efecto y sin contar los rasgos.\n')
    w('## Escalera de distancias\n')
    w('| Palo | Distancia | En la mesa |')
    w('|---|---|---|')
    for p in sorted(cat['palos'], key=lambda p: -sum(p['distancia']['m'])):
        d = p['distancia']
        w(f"| {p['nombre']} | {rng(*d['m'], 'm')} | {rng(*d['cm'], 'cm')} |")
    w('')
    w('## Rasgos\n')
    w('Los rasgos tienen nombre y regla fijos: el mismo rasgo significa siempre lo mismo en todos los palos.\n')
    w('| Rasgo | Tramo | Tipo | Regla | Palos |')
    w('|---|---|---|---|---|')
    orden_t = ['golpe', 'vuelo', 'alto', 'rebote', 'palo']
    orden_ti = ['ventaja', 'inconveniente', 'restriccion']
    for k, r in sorted(R.items(), key=lambda kv: (orden_t.index(kv[1]['tramo']), orden_ti.index(kv[1]['tipo']))):
        quien = ', '.join(p['nombre'] for p in cat['palos'] if k in p['rasgos'])
        w(f"| **{r['nombre']}** | {TRAMO_N[r['tramo']]} | {TIPO_N[r['tipo']]} | {r['efecto']} | {quien} |")
    w('')
    w('**Tramos altos** son los de vuelo y, en los palos de 2 dados (wedges), también el de golpe.\n')
    w('**Cartas y rasgos.** Si una carta y un rasgo cambian lo mismo, manda la carta. Por ejemplo, con la carta Mordida el backspin resta 6, aunque el palo tenga Efecto o Retroceso. Con Stinger los tramos de vuelo son bajos, así que Expuesto al viento no se aplica.\n')
    w('## Fallo y golpe máximo\n')
    w('Cada dado lleva dos caras marcadas: **✗** en la cara más baja y **★** en la más alta. Si un dado repite valores, se marca solo una de ellas, así que cada marca sale exactamente 1 de cada 6 veces con cualquier dado.\n')
    w('Si el **dado de golpe** saca la cara ✗, se aplica el **fallo** del palo; si saca la ★, su **golpe máximo**. Los dados de vuelo y de rebote no cuentan. Desde el búnker, el golpe pesado sustituye al fallo; el golpe máximo se aplica igual.\n')
    w('Los fallos imitan los errores típicos de cada palo: el driver hace slice, los híbridos tiran a la izquierda, los hierros largos salen topados, los cortos vuelan sin efecto y los wedges cogen tierra o salen calvos. Los palos largos ganan distancia con el golpe máximo; los cortos, control.\n')
    w('### Fallos\n')
    w('| Fallo | Efecto | Palos |')
    w('|---|---|---|')
    for k, f in cat['fallos'].items():
        w(f"| **{f['nombre']}** | {f['efecto']} | {', '.join(p['nombre'] for p in cat['palos'] if p['fallo'] == k)} |")
    w('')
    w('### Golpes máximos\n')
    w('| Golpe máximo | Efecto | Palos |')
    w('|---|---|---|')
    for k, f in cat['maximos'].items():
        w(f"| **{f['nombre']}** | {f['efecto']} | {', '.join(p['nombre'] for p in cat['palos'] if p['maximo'] == k)} |")
    w('')
    w('## Golpes especiales\n')
    w('Cada palo del draft **desbloquea un golpe especial**: se puede declarar antes de tirar sin gastar carta. Las cartas del mismo nombre permiten hacer ese golpe con cualquier palo. Como mucho se hace un golpe especial por tiro. Drive y Pitching wedge no desbloquean ninguno.\n')
    w('| Golpe | Efecto | Lo desbloquean |')
    w('|---|---|---|')
    for k, g in cat['golpes'].items():
        quien = ', '.join(p['nombre'] for p in cat['palos'] if p['golpe'] == k)
        w(f"| **{g['nombre']}** | {g['efecto']} | {quien} |")
    w('')
    w('El **Stinger** es la versión extendida del golpe raso: con un palo de golpe raso, además del dado de golpe, todos los tramos quedan libres del viento, a costa de distancia. Es el único golpe que puede rebotar en el agua.\n')
    w('## Las fichas\n')
    for fid, fnom, fdesc in FAMILIAS:
        w(f'### {fnom}\n')
        w(f'{fdesc}\n')
        for p in [p for p in cat['palos'] if p['familia'] == fid]:
            w(f"#### {p['nombre']}\n")
            w(f"*{p['papel']}*\n")
            cab = [TRAMO_N[t['tramo']] for t in p['tramos']] + ['Distancia']
            d = p['distancia']
            fila = [dados_txt(t['dados']) for t in p['tramos']] + [f"{rng(*d['m'], 'm')} ({rng(*d['cm'], 'cm')})"]
            w('| ' + ' | '.join(cab) + ' |')
            w('|' + '---|' * len(cab))
            w('| ' + ' | '.join(fila) + ' |\n')
            for k in p['rasgos']:
                r = R[k]
                w(f"- **{r['nombre']}** ({TIPO_N[r['tipo']].lower()}): {r['efecto'][0].lower() + r['efecto'][1:]}")
            w(f"- **✗ {cat['fallos'][p['fallo']]['nombre']}:** {cat['fallos'][p['fallo']]['efecto'][0].lower() + cat['fallos'][p['fallo']]['efecto'][1:]}")
            w(f"- **★ {cat['maximos'][p['maximo']]['nombre']}:** {cat['maximos'][p['maximo']]['efecto'][0].lower() + cat['maximos'][p['maximo']]['efecto'][1:]}")
            if p['golpe']:
                w(f"- **Golpe especial: {cat['golpes'][p['golpe']]['nombre']}.**")
            w('')
    w('## Equilibrio\n')
    w('Los palos largos tienen más inconvenientes, porque ya ganan en distancia. Los cortos tienen sobre todo ventajas de control.\n')
    w('| Palo | Ventajas | Inconvenientes y restricciones |')
    w('|---|---|---|')
    for p in cat['palos']:
        v = sum(R[k]['tipo'] == 'ventaja' for k in p['rasgos'])
        w(f"| {p['nombre']} | {v} | {len(p['rasgos']) - v} |")
    w('')
    w('## Fuera del catálogo\n')
    w('Existen otros palos poco habituales que no se han incluido: maderas 11 y superiores, mini driver, híbrido 6, chipper y wedges de más de 60°. El putter no tiene ficha: se usa siempre en el green (ver [`green.md`](green.md)).\n')
    w('## Pendiente\n')
    w('- Decidir qué hacer con Gap wedge, Sand wedge y Lob wedge, que ahora quedan fuera del draft.')
    w('- Medir con el simulador cuánto vale cada rasgo y equilibrar los palos.')
    w('- El hueco entre el Hierro 9 (121 m de media) y el Pitching wedge (95 m) es el mayor de la escalera.')
    return '\n'.join(o) + '\n'


if __name__ == '__main__':
    cat = construir()
    (ROOT / 'palos.json').write_text(json.dumps(cat, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    (ROOT / 'palos.md').write_text(markdown(cat), encoding='utf-8')
    # Catálogo incrustado en el simulador (index.html), entre los marcadores
    html = (ROOT / 'index.html').read_text(encoding='utf-8')
    ini, fin = '/*catalogo*/', '/*fin catalogo*/'
    i, j = html.index(ini) + len(ini), html.index(fin)
    mini = {k: cat[k] for k in ('familias', 'rasgos', 'golpes', 'fallos', 'maximos', 'palos')}
    html = html[:i] + json.dumps(mini, ensure_ascii=False, separators=(',', ':')) + html[j:]
    (ROOT / 'index.html').write_text(html, encoding='utf-8')
    print(f"{len(cat['palos'])} palos, {len(cat['rasgos'])} rasgos")
