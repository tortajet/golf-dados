#!/usr/bin/env python3
"""Genera manual.ca.pdf: el manual de Hole in one en català.

Ús: python3 tools/manual_ca.py   (des de l'arrel del repo)

Mateix contingut i mateix codi que tools/manual.py, amb els textos en català.
Els noms i efectes de palos.json i cartas.json es tradueixen amb tools/ca.json:
si s'hi afegeix un pal, un tret, un cop especial o una carta, cal afegir-ne la
traducció o el script s'atura dient quina falta.

Lee palos.json y cartas.json, así que las tablas de palos, rasgos, golpes
especiales y cartas siempre coinciden con las reglas. Los ejemplos de viento
y curva se calculan con las mismas reglas que el simulador (index.html).
"""
import io
import json
import math
from pathlib import Path

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (BaseDocTemplate, Flowable, Frame, Image, KeepTogether, PageBreak, PageTemplate,
                                Paragraph, Spacer, Table, TableStyle)

ROOT = Path(__file__).resolve().parent.parent
PALOS = json.loads((ROOT / 'palos.json').read_text(encoding='utf-8'))
CARTAS = json.loads((ROOT / 'cartas.json').read_text(encoding='utf-8'))
CA = json.loads((ROOT / 'tools' / 'ca.json').read_text(encoding='utf-8'))


def _ca(sec, k):
    v = CA[sec].get(k)
    if v is None:
        raise SystemExit(f'Falta la traducció de {sec}/{k} a tools/ca.json')
    return [s.replace("'", '’') for s in v] if isinstance(v, list) else v.replace("'", '’')


for _f in PALOS['familias']:
    _f['nombre'] = _ca('familias', _f['id'])
for _k, _r in PALOS['rasgos'].items():
    _r['nombre'], _r['efecto'] = _ca('rasgos', _k)
for _k, _g in PALOS['golpes'].items():
    _g['nombre'], _g['efecto'] = _ca('golpes', _k)
for _p in PALOS['palos']:
    _p['nombre'] = _ca('palos', _p['id'])
for _c in CARTAS['cartas']:
    _c['nombre'], _c['efecto'] = _ca('cartas', _c['id'])
for _p in PALOS['palos']:
    _p['papel'] = _ca('papeles', _p['id'])
for _k, _f in PALOS['fallos'].items():
    _f['nombre'], _f['efecto'] = _ca('fallos', _k)
for _k, _f in PALOS['maximos'].items():
    _f['nombre'], _f['efecto'] = _ca('maximos', _k)

FONT_DIR = next((d for d in (Path('/usr/share/fonts/TTF'), Path('/usr/share/fonts/truetype/dejavu'))
                 if (d / 'DejaVuSans.ttf').exists()), Path('/usr/share/fonts/TTF'))
pdfmetrics.registerFont(TTFont('Sans', str(FONT_DIR / 'DejaVuSans.ttf')))
pdfmetrics.registerFont(TTFont('Sans-Bold', str(FONT_DIR / 'DejaVuSans-Bold.ttf')))
pdfmetrics.registerFont(TTFont('Sans-Oblique', str(FONT_DIR / 'DejaVuSans-Oblique.ttf')))
pdfmetrics.registerFont(TTFont('Cond-Bold', str(FONT_DIR / 'DejaVuSansCondensed-Bold.ttf')))
pdfmetrics.registerFont(TTFont('Cond', str(FONT_DIR / 'DejaVuSansCondensed.ttf')))
from reportlab.pdfbase.pdfmetrics import registerFontFamily
registerFontFamily('Sans', normal='Sans', bold='Sans-Bold', italic='Sans-Oblique', boldItalic='Sans-Bold')

VERDE = colors.HexColor('#1d6a3d')
TINTA = colors.HexColor('#13241a')
MUTE = colors.HexColor('#566a5d')
LINEA = colors.HexColor('#d6ddd0')
FONDO = colors.HexColor('#f1f5ec')
ROJO = colors.HexColor('#e2402e')

DADOS = {  # nombre, color, caras
    'violeta': ('Violeta', '#8547c9', [3, 3, 4, 4, 4, 5]),
    'azul': ('Blau', '#2c66cf', [5, 6, 6, 7, 7, 8]),
    'verde': ('Verd', '#2f9a52', [6, 7, 7, 8, 8, 9]),
    'blanco': ('Blanc', '#f3f0e6', [8, 9, 9, 10, 10, 10]),
    'amarillo': ('Groc', '#f2c230', [9, 9, 10, 10, 11, 11]),
    'rojo': ('Vermell', '#d23b2c', [9, 10, 10, 11, 11, 12]),
    'fuerte': ('Violeta fort', '#4a1d86', [10, 10, 11, 12, 13, 14]),
}
CLARO = {'blanco', 'amarillo'}

# ---------- estilos ----------
st = {}
st['body'] = ParagraphStyle('body', fontName='Sans', fontSize=9.6, leading=14, textColor=TINTA, spaceAfter=5)
st['small'] = ParagraphStyle('small', parent=st['body'], fontSize=8.2, leading=11, textColor=MUTE)
st['cell'] = ParagraphStyle('cell', parent=st['body'], fontSize=8.4, leading=11, spaceAfter=0)
st['cellb'] = ParagraphStyle('cellb', parent=st['cell'], fontName='Sans-Bold')
st['cellh'] = ParagraphStyle('cellh', parent=st['cellb'], textColor=colors.white)
st['h1'] = ParagraphStyle('h1', fontName='Cond-Bold', fontSize=22, leading=26, textColor=VERDE, spaceBefore=4, spaceAfter=8, keepWithNext=1)
st['h2'] = ParagraphStyle('h2', fontName='Cond-Bold', fontSize=14, leading=18, textColor=TINTA, spaceBefore=10, spaceAfter=4, keepWithNext=1)
st['h3'] = ParagraphStyle('h3', fontName='Sans-Bold', fontSize=10, leading=14, textColor=VERDE, spaceBefore=6, spaceAfter=2, keepWithNext=1)
st['bullet'] = ParagraphStyle('bullet', parent=st['body'], leftIndent=12, bulletIndent=2, spaceAfter=2)
st['num'] = ParagraphStyle('num', parent=st['body'], leftIndent=16, bulletIndent=2, spaceAfter=3)
st['box'] = ParagraphStyle('box', parent=st['body'], fontSize=9.2, leading=13, spaceAfter=2)
st['cap'] = ParagraphStyle('cap', parent=st['small'], alignment=TA_CENTER, spaceAfter=8)


def P(t, s='body'):
    return Paragraph(t, st[s])


def bullets(items, s='bullet'):
    return [Paragraph(t, st[s], bulletText='•') for t in items]


def numbered(items):
    return [Paragraph(t, st['num'], bulletText=f'{i}.') for i, t in enumerate(items, 1)]


ANCHO = 170 * mm  # ancho útil: todas las tablas ocupan el ancho completo, salvo las que van junto a una figura


def tabla(rows, widths, header=True, zebra=True, extra=None, full=True):
    if full:
        k = ANCHO / sum(widths)
        widths = [w * k for w in widths]
    data = [[c if not isinstance(c, str) else Paragraph(c, st['cellh' if header and r == 0 else 'cell']) for c in row]
            for r, row in enumerate(rows)]
    t = Table(data, colWidths=widths, repeatRows=1 if header else 0, hAlign='LEFT')
    cmds = [('VALIGN', (0, 0), (-1, -1), 'MIDDLE'), ('LINEBELOW', (0, 0), (-1, -1), 0.4, LINEA),
            ('TOPPADDING', (0, 0), (-1, -1), 3), ('BOTTOMPADDING', (0, 0), (-1, -1), 3),
            ('LEFTPADDING', (0, 0), (-1, -1), 5), ('RIGHTPADDING', (0, 0), (-1, -1), 5)]
    if header:
        cmds += [('BACKGROUND', (0, 0), (-1, 0), VERDE), ('TOPPADDING', (0, 0), (-1, 0), 4), ('BOTTOMPADDING', (0, 0), (-1, 0), 4)]
    if zebra:
        for r in range(1 if header else 0, len(rows)):
            if r % 2 == 0:
                cmds.append(('BACKGROUND', (0, r), (-1, r), FONDO))
    if extra:
        cmds += extra
    t.setStyle(TableStyle(cmds))
    return t


def caja(flow, titulo=None):
    inner = ([Paragraph(f'<b>{titulo}</b>', st['box'])] if titulo else []) + flow
    t = Table([[inner]], colWidths=[170 * mm])
    t.setStyle(TableStyle([('BACKGROUND', (0, 0), (-1, -1), FONDO), ('BOX', (0, 0), (-1, -1), 0.6, VERDE),
                           ('LEFTPADDING', (0, 0), (-1, -1), 8), ('RIGHTPADDING', (0, 0), (-1, -1), 8),
                           ('TOPPADDING', (0, 0), (-1, -1), 6), ('BOTTOMPADDING', (0, 0), (-1, -1), 6)]))
    return t


def dado(d, txt=None):
    """Celda con el color del dado."""
    nombre, col, _ = DADOS[d]
    t = Table([[Paragraph(f'<font color="{"#222222" if d in CLARO else "#ffffff"}"><b>{txt or nombre}</b></font>', st['cell'])]])
    t.setStyle(TableStyle([('BACKGROUND', (0, 0), (-1, -1), colors.HexColor(col)), ('BOX', (0, 0), (-1, -1), 0.4, colors.HexColor('#00000055')),
                           ('LEFTPADDING', (0, 0), (-1, -1), 4), ('TOPPADDING', (0, 0), (-1, -1), 1), ('BOTTOMPADDING', (0, 0), (-1, -1), 2)]))
    return t


def nombres_dados(ds):
    return ', '.join(DADOS[d][0].lower() for d in ds)


# ---------- reglas del golpe (mismas que el simulador) ----------
WDA = [0, .5, 1, 2]
FACT = {'calle': 1, 'green': 1, 'rough': .5, 'bunker': 0}


def golpe(tramos, viento_dir_deg=0, fuerza=0, curva=0, raso=False, terreno='calle', spin=0):
    """tramos: lista de (rol, valor). Devuelve los puntos y el detalle de cada tramo.
    Ejes: x hacia delante, y hacia la derecha del jugador."""
    dos = len(tramos) == 2
    h = (1.0, 0.0)
    p = (0.0, 0.0)
    pts, det = [p], []
    wa = math.radians(viento_dir_deg)
    wv = (math.cos(wa) * WDA[fuerza], math.sin(wa) * WDA[fuerza])
    for rol, v in tramos[:-1]:
        alto = rol == 'vuelo' or dos
        vw = alto or (rol == 'golpe' and not raso)
        dx, dy = h[0] * v, h[1] * v
        l = curva if alto else 0
        dx += -h[1] * l
        dy += h[0] * l
        if vw:
            dx += wv[0]
            dy += wv[1]
        a = p
        p = (p[0] + dx, p[1] + dy)
        det.append(dict(rol=rol, v=v, a=a, b=p, l=l, w=WDA[fuerza] if vw else 0, h=h))
        L = math.hypot(dx, dy)
        h = (dx / L, dy / L)
        pts.append(p)
    rv = tramos[-1][1]
    roll = max(0, math.floor(rv * FACT[terreno]) + spin)
    end = (p[0] + h[0] * roll, p[1] + h[1] * roll)
    det.append(dict(rol='rebote', v=rv, a=p, b=end, roll=roll, h=h))
    pts.append(end)
    return pts, det


# Ejemplo 1: Madera 5 con viento de fuerza 2 de lado (60° a la derecha)
E1 = golpe([('golpe', 10), ('vuelo', 9), ('vuelo', 9), ('rebote', 7)], 60, 2)
# Ejemplo 2: Hierro 5, fade (1 a la derecha) y viento de fuerza 1 en contra
E2 = golpe([('golpe', 10), ('vuelo', 9), ('rebote', 6)], 180, 1, curva=1)
# Comprobación contra el simulador (node, mismos dados): ver commit
for (x, y), (ex, ey) in zip(E1[0][1:], [(10.5, 0.866), (19.97, 2.472), (29.343, 4.843), (36.129, 6.559)]):
    assert abs(x - ex) < .01 and abs(y - ey) < .01, (x, y, ex, ey)
for (x, y), (ex, ey) in zip(E2[0][1:], [(9.5, 0), (18, 1), (23.959, 1.701)]):
    assert abs(x - ex) < .01 and abs(y - ey) < .01, (x, y, ex, ey)


def cm(u):
    return f'{u * 2:.1f}'.replace('.', ',').replace(',0', '') + ' cm'


def m(u):
    return f'{round(u * 7)} m'


# ---------- figuras ----------
def figura(fig, ancho_mm=170):
    buf = io.BytesIO()
    fig.savefig(buf, format='png', dpi=200, bbox_inches='tight')
    plt.close(fig)
    buf.seek(0)
    w, h = fig.get_size_inches()
    img = Image(buf, width=ancho_mm * mm, height=ancho_mm * mm * h / w)
    return img


def dibujar_golpe(res, dados, titulo, viento_dir=None, fuerza=0, curva=0, recto=True):
    pts, det = res
    fig, ax = plt.subplots(figsize=(8.2, 3.0))
    ax.set_facecolor('#4e8c3c')
    xs = [p[0] for p in pts]
    ys = [p[1] for p in pts]
    xmin, xmax = -1.5, max(xs) + 2.5
    ymin, ymax = min(ys + [0]) - 3.2, max(ys + [0]) + 2.6
    ax.add_patch(plt.Rectangle((xmin, -3.2), xmax - xmin, 6.4, color='#7dbd57', zorder=0))
    if recto:
        ax.plot([0, xmax], [0, 0], ls=(0, (4, 4)), color='white', lw=1, alpha=.7, zorder=1)
        ax.text(xmax - .2, -.35, 'línia de punteria', color='white', fontsize=7, ha='right', alpha=.9)
    for i, d in enumerate(det):
        col = DADOS[dados[i]][1]
        a, b = d['a'], d['b']
        if d['rol'] == 'rebote':
            ax.plot([a[0], b[0]], [a[1], b[1]], color=col, lw=3, ls=(0, (3, 2)), zorder=3)
        else:
            h = d['h']
            base = (a[0] + h[0] * d['v'], a[1] + h[1] * d['v'])  # final de la regla
            ax.annotate('', xy=base, xytext=a, arrowprops=dict(arrowstyle='-|>', color=col, lw=2.6, shrinkA=0, shrinkB=0), zorder=3)
            ax.plot([a[0], base[0]], [a[1], base[1]], color='#13241a', lw=.6, alpha=.35, zorder=2)
            cur = base
            if d['l']:
                nxt = (cur[0] - h[1] * d['l'], cur[1] + h[0] * d['l'])
                ax.annotate('', xy=nxt, xytext=cur, arrowprops=dict(arrowstyle='-|>', color='#ff8a1f', lw=1.8, shrinkA=0, shrinkB=0), zorder=4)
                cur = nxt
            if d['w']:
                ax.annotate('', xy=b, xytext=cur, arrowprops=dict(arrowstyle='-|>', color='#9ad4ec', lw=1.6, shrinkA=0, shrinkB=0), zorder=4)
            mx, my = (a[0] + base[0]) / 2, (a[1] + base[1]) / 2
            ax.text(mx, my - .55, f"{'Cop' if d['rol'] == 'golpe' else 'Vol'} {d['v']}", color='white', fontsize=7.5, ha='center',
                    fontweight='bold', zorder=5)
        ax.plot(*b, 'o', ms=4, color='white', mec='#13241a', mew=.6, zorder=6)
    ax.plot(0, 0, 'o', ms=5, color='white', mec='#13241a', zorder=6)
    ax.text(0, .9, 'sortida', color='white', fontsize=7, ha='center')
    if viento_dir is not None and fuerza:
        wx, wy = xmin + 2.2, ymax - 1.6
        a = math.radians(viento_dir)
        ax.annotate('', xy=(wx + 1.1 * math.cos(a), wy + 1.1 * math.sin(a)), xytext=(wx - 1.1 * math.cos(a), wy - 1.1 * math.sin(a)),
                    arrowprops=dict(arrowstyle='-|>', color='white', lw=2))
        ax.text(wx + 1.9, wy, f'Vent {fuerza}', color='white', fontsize=7.5, ha='left', va='center', fontweight='bold')
    ax.set_xlim(xmin, xmax)
    ax.set_ylim(ymax, ymin)  # y hacia abajo = derecha del jugador
    ax.set_aspect('equal')
    ax.set_xticks(range(0, int(xmax) + 1, 5))
    ax.set_xticklabels([f'{x * 2} cm' for x in range(0, int(xmax) + 1, 5)], fontsize=6.5)
    ax.set_yticks([])
    for s in ax.spines.values():
        s.set_visible(False)
    ax.set_title(titulo, fontsize=9, loc='left')
    leg = [plt.Line2D([], [], color='#13241a', lw=2, label='regle (valor del dau)'),
           plt.Line2D([], [], color='#9ad4ec', lw=2, label='fletxa de vent')]
    if curva:
        leg.append(plt.Line2D([], [], color='#ff8a1f', lw=2, label='escaire (corba)'))
    leg.append(plt.Line2D([], [], color='#2f9a52', lw=2.5, ls=(0, (3, 2)), label='rebot'))
    ax.legend(handles=leg, loc='upper left', fontsize=6.5, frameon=True, ncol=len(leg))
    return figura(fig)


def figura_viento():
    fig, ax = plt.subplots(figsize=(3.2, 3.2))
    ax.set_aspect('equal')
    ax.axis('off')
    nombres = ['a favor', 'de costat ↘', 'de costat ↙', 'en contra', 'de costat ↖', 'de costat ↗']
    ax.add_patch(plt.Circle((0, 0), 1.25, fill=False, color='#d6ddd0'))
    ax.annotate('', xy=(0.9, 0), xytext=(-0.9, 0), arrowprops=dict(arrowstyle='-|>', color='#1d6a3d', lw=2))
    ax.text(0, .18, 'cap al green', ha='center', fontsize=7, color='#1d6a3d')
    for i, n in enumerate(nombres):
        a = math.radians(i * 60)
        x, y = 1.25 * math.cos(a), -1.25 * math.sin(a)
        ax.annotate('', xy=(x * 1.02, y * 1.02), xytext=(x * .72, y * .72), arrowprops=dict(arrowstyle='-|>', color='#2c66cf', lw=1.6))
        ax.text(x * 1.42, y * 1.42, n, ha='center', va='center', fontsize=7)
    ax.set_xlim(-2, 2)
    ax.set_ylim(-1.9, 1.9)
    return figura(fig, 62)


# ---------- página ----------
def pie(canvas, doc):
    canvas.saveState()
    canvas.setFont('Sans', 7.5)
    canvas.setFillColor(MUTE)
    canvas.drawString(20 * mm, 12 * mm, 'Hole in one · Manual de joc (prototip)')
    canvas.drawRightString(190 * mm, 12 * mm, str(doc.page))
    canvas.setStrokeColor(LINEA)
    canvas.line(20 * mm, 15 * mm, 190 * mm, 15 * mm)
    canvas.restoreState()


def portada(canvas, doc):
    canvas.saveState()
    W, H = A4
    canvas.setFillColor(colors.HexColor('#2f6b3a'))
    canvas.rect(0, 0, W, H, fill=1, stroke=0)
    canvas.setFillColor(colors.HexColor('#3f8a4a'))
    for i in range(0, int(W), 60):
        canvas.rect(i, 0, 30, H, fill=1, stroke=0)
    canvas.setFillColor(colors.HexColor('#a0dc77'))
    canvas.circle(W - 60 * mm, 95 * mm, 38 * mm, fill=1, stroke=0)
    canvas.setFillColor(colors.HexColor('#0d1a12'))
    canvas.circle(W - 60 * mm, 95 * mm, 3 * mm, fill=1, stroke=0)
    canvas.setStrokeColor(colors.white)
    canvas.setLineWidth(2)
    canvas.line(W - 60 * mm, 95 * mm, W - 60 * mm, 140 * mm)
    canvas.setFillColor(ROJO)
    p = canvas.beginPath()
    p.moveTo(W - 60 * mm, 140 * mm)
    p.lineTo(W - 38 * mm, 133 * mm)
    p.lineTo(W - 60 * mm, 126 * mm)
    p.close()
    canvas.drawPath(p, fill=1, stroke=0)
    x = 22 * mm
    for i, d in enumerate(['violeta', 'azul', 'verde', 'blanco', 'amarillo', 'rojo', 'fuerte']):
        canvas.setFillColor(colors.HexColor(DADOS[d][1]))
        canvas.roundRect(x + i * 17 * mm, 70 * mm, 13 * mm, 13 * mm, 2.5 * mm, fill=1, stroke=0)
        canvas.setFillColor(colors.HexColor('#222222') if d in CLARO else colors.white)
        canvas.setFont('Cond-Bold', 15)
        canvas.drawCentredString(x + i * 17 * mm + 6.5 * mm, 74.5 * mm, str(max(DADOS[d][2])))
    canvas.setFillColor(colors.white)
    canvas.setFont('Cond-Bold', 46)
    canvas.drawString(x, H - 70 * mm, 'Hole in one')
    canvas.setFont('Cond', 20)
    canvas.drawString(x, H - 84 * mm, 'Manual de joc')
    canvas.setFont('Sans', 10)
    canvas.drawString(x, H - 96 * mm, 'Un joc de taula de golf amb daus de colors, regles transparents')
    canvas.drawString(x, H - 102 * mm, 'i un tapet per forat. De 2 a 6 jugadors.')
    canvas.setFont('Sans', 8.5)
    canvas.drawString(x, 30 * mm, 'Prototip en proves. Les regles poden canviar.')
    canvas.drawString(x, 25 * mm, 'Simulador: tortajet.github.io/golf-dados')
    canvas.restoreState()


# ---------- fichas de palos (como fichas.html) ----------
FICHA = {'fam': {'madera': 'Fusta', 'hibrido': 'Híbrid', 'hierro': 'Ferro', 'wedge': 'Wedge'},
         'bolsa': {'fijo': 'sempre a la bossa', 'draft': 'draft', 'fuera': 'fora del draft'},
         'tramo': {'golpe': 'Cop', 'vuelo': 'Vol', 'rebote': 'Rebot', 'alto': 'Trams alts', 'palo': 'Pal'},
         'tipo': {'ventaja': 'Avantatge', 'inconveniente': 'Inconvenient', 'restriccion': 'Restricció'},
         'fallo': '✗ Fallada', 'maximo': '★ Màxim', 'especial': 'Cop especial', 'mesa': 'a la taula'}
FAM_COL = {'madera': '#2b4f3a', 'hibrido': '#3f5f2a', 'hierro': '#4a5560', 'wedge': '#7a5a2a'}
TAG_COL = {'ventaja': '#1d6a3d', 'inconveniente': '#b8432f', 'restriccion': '#7a5a12', 'especial': '#2c4a6a'}
FW = 84 * mm  # ancho de una ficha
st['fk'] = ParagraphStyle('fk', fontName='Sans-Bold', fontSize=6.3, leading=8, textColor=colors.HexColor('#dce6de'))
st['fn'] = ParagraphStyle('fn', fontName='Cond-Bold', fontSize=16, leading=19, textColor=colors.white)
st['fp'] = ParagraphStyle('fp', fontName='Sans', fontSize=7.4, leading=9.6, textColor=colors.white)
st['ftr'] = ParagraphStyle('ftr', fontName='Sans-Bold', fontSize=6.3, leading=8, textColor=MUTE, alignment=TA_CENTER)
st['fd'] = ParagraphStyle('fd', fontName='Cond-Bold', fontSize=13, leading=15, textColor=TINTA)
st['fdr'] = ParagraphStyle('fdr', fontName='Sans', fontSize=7, leading=9, textColor=MUTE, alignment=2)
st['fi'] = ParagraphStyle('fi', fontName='Sans', fontSize=7.4, leading=9.4, textColor=TINTA)
st['ftag'] = ParagraphStyle('ftag', fontName='Sans-Bold', fontSize=5.8, leading=7, textColor=colors.white)


class Dados(Flowable):
    """Cuadrados con los colores de dado permitidos en un tramo."""
    L, G = 4.2 * mm, 1.2 * mm

    def __init__(self, ds):
        super().__init__()
        self.ds = ds
        self.width = len(ds) * self.L + (len(ds) - 1) * self.G
        self.height = self.L
        self.hAlign = 'CENTER'

    def wrap(self, aw, ah):
        return self.width, self.height

    def draw(self):
        for i, d in enumerate(self.ds):
            self.canv.setFillColor(colors.HexColor(DADOS[d][1]))
            self.canv.setStrokeColor(colors.HexColor('#00000040'))
            self.canv.setLineWidth(0.4)
            self.canv.roundRect(i * (self.L + self.G), 0, self.L, self.L, 0.9 * mm, fill=1, stroke=1)


def etiqueta(txt, col):
    w = pdfmetrics.stringWidth(txt.upper(), 'Sans-Bold', 5.8) + 6
    t = Table([[Paragraph(txt.upper(), st['ftag'])]], colWidths=[w])
    t.setStyle(TableStyle([('BACKGROUND', (0, 0), (-1, -1), colors.HexColor(col)), ('LEFTPADDING', (0, 0), (-1, -1), 2),
                           ('RIGHTPADDING', (0, 0), (-1, -1), 2), ('TOPPADDING', (0, 0), (-1, -1), 1), ('BOTTOMPADDING', (0, 0), (-1, -1), 1.5),
                           ('ROUNDEDCORNERS', [1.5, 1.5, 1.5, 1.5])]))
    t.hAlign = 'LEFT'
    return t


def ficha(p):
    R, FA, MX, G = PALOS['rasgos'], PALOS['fallos'], PALOS['maximos'], PALOS['golpes']
    fc = colors.HexColor(FAM_COL[p['familia']])
    cab = [Paragraph(f"{FICHA['fam'][p['familia']]} · {FICHA['bolsa'][p['bolsa']]}".upper(), st['fk']),
           Paragraph(p['nombre'], st['fn']), Paragraph(p['papel'], st['fp'])]
    n = len(p['tramos'])
    tr = Table([[[Paragraph(FICHA['tramo'][t['tramo']].upper(), st['ftr']), Spacer(1, 2), Dados(t['dados'])] for t in p['tramos']]],
               colWidths=[FW / n] * n)
    tr.setStyle(TableStyle([('LINEAFTER', (0, 0), (-2, -1), 0.4, LINEA), ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
                            ('TOPPADDING', (0, 0), (-1, -1), 4), ('BOTTOMPADDING', (0, 0), (-1, -1), 5)]))
    d = p['distancia']
    rg = lambda a, u: f'{a[0]} {u}' if a[0] == a[1] else f'{a[0]}–{a[1]} {u}'
    dist = Table([[Paragraph(rg(d['m'], 'm'), st['fd']), Paragraph(f"{rg(d['cm'], 'cm')} {FICHA['mesa']}", st['fdr'])]],
                 colWidths=[FW * .45, FW * .55])
    dist.setStyle(TableStyle([('VALIGN', (0, 0), (-1, -1), 'BOTTOM'), ('LEFTPADDING', (0, 0), (-1, -1), 7), ('RIGHTPADDING', (0, 0), (-1, -1), 7),
                              ('TOPPADDING', (0, 0), (-1, -1), 3), ('BOTTOMPADDING', (0, 0), (-1, -1), 4)]))
    items = [(FICHA['fallo'], TAG_COL['inconveniente'], FA[p['fallo']]['nombre'], '', FA[p['fallo']]['efecto']),
             (FICHA['maximo'], TAG_COL['ventaja'], MX[p['maximo']]['nombre'], '', MX[p['maximo']]['efecto'])]
    for k in p['rasgos']:
        r = R[k]
        items.append((FICHA['tipo'][r['tipo']], TAG_COL[r['tipo']], r['nombre'], FICHA['tramo'][r['tramo']], r['efecto']))
    if p['golpe']:
        g = G[p['golpe']]
        items.append((FICHA['especial'], TAG_COL['especial'], g['nombre'], '', g['efecto']))
    tw = max(pdfmetrics.stringWidth(i[0].upper(), 'Sans-Bold', 5.8) for i in items) + 6 + 7 + 2
    filas = [[etiqueta(t, c), Paragraph(f'<b>{nom}</b>' + (f' <font color="#566a5d" size="6.3">· {tramo}</font>' if tramo else '') + f'<br/>{ef}', st['fi'])]
             for t, c, nom, tramo, ef in items]
    it = Table(filas, colWidths=[tw, FW - tw - 2])
    it.setStyle(TableStyle([('VALIGN', (0, 0), (-1, -1), 'TOP'), ('LEFTPADDING', (0, 0), (0, -1), 7), ('RIGHTPADDING', (0, 0), (0, -1), 0), ('LEFTPADDING', (1, 0), (1, -1), 4), ('RIGHTPADDING', (1, 0), (1, -1), 6),
                            ('TOPPADDING', (0, 0), (-1, -1), 2.5), ('BOTTOMPADDING', (0, 0), (-1, -1), 2.5), ('TOPPADDING', (0, 0), (-1, 0), 6)]))
    t = Table([[cab], [tr], [dist], [it]], colWidths=[FW])
    t.setStyle(TableStyle([('BACKGROUND', (0, 0), (-1, 0), fc), ('BOX', (0, 0), (-1, -1), 0.6, LINEA),
                           ('LINEBELOW', (0, 1), (-1, 2), 0.4, LINEA), ('ROUNDEDCORNERS', [5, 5, 5, 5]),
                           ('LEFTPADDING', (0, 0), (-1, -1), 0), ('RIGHTPADDING', (0, 0), (-1, -1), 0),
                           ('TOPPADDING', (0, 0), (-1, -1), 0), ('BOTTOMPADDING', (0, 0), (-1, -1), 0),
                           ('LEFTPADDING', (0, 0), (-1, 0), 8), ('RIGHTPADDING', (0, 0), (-1, 0), 8), ('TOPPADDING', (0, 0), (-1, 0), 6), ('BOTTOMPADDING', (0, 0), (-1, 0), 7),
                           ('BOTTOMPADDING', (0, 3), (-1, 3), 5)]))
    return t


def fichas():
    out = []
    ps = PALOS['palos']
    for i in range(0, len(ps), 2):
        par = [ficha(p) for p in ps[i:i + 2]] + ([''] if i + 1 >= len(ps) else [])
        row = Table([par], colWidths=[ANCHO / 2] * 2, hAlign='LEFT')
        row.setStyle(TableStyle([('VALIGN', (0, 0), (-1, -1), 'TOP'), ('LEFTPADDING', (0, 0), (-1, -1), 0),
                                 ('RIGHTPADDING', (0, 0), (-1, -1), 0), ('LEFTPADDING', (1, 0), (1, 0), ANCHO / 2 - FW)]))
        out += [row, Spacer(1, 5 * mm)]
    return out


def construir(salida):
    doc = BaseDocTemplate(str(salida), pagesize=A4, leftMargin=20 * mm, rightMargin=20 * mm, topMargin=18 * mm,
                          bottomMargin=20 * mm, title='Hole in one · Manual de joc', author='Hole in one',
                          subject='Regles del joc de taula Hole in one')
    fr = Frame(doc.leftMargin, doc.bottomMargin, doc.width, doc.height, id='f')
    doc.addPageTemplates([PageTemplate(id='portada', frames=[fr], onPage=portada),
                          PageTemplate(id='normal', frames=[fr], onPage=pie)])
    from reportlab.platypus.doctemplate import NextPageTemplate
    S = [NextPageTemplate('normal'), PageBreak()]
    A = S.append
    E = S.extend

    # ---------- 1. El juego ----------
    A(P('1. El joc', 'h1'))
    A(P('Cada jugador intenta ficar la bola al forat amb el menor nombre de cops, com en el golf. '
        'Cada cop es resol tirant <b>daus de colors</b>: cada dau és un <b>tram</b> del recorregut de la bola. '
        'La bola es mou sobre un tapet del forat amb un <b>regle transparent</b>, així que no hi ha caselles: '
        'el vent, la corba i el terreny s’apliquen mesurant.'))
    A(P('Quan la bola arriba al green, el putt es juga en un <b>feltre a part</b>, a una escala més gran, amb un sol dau.'))
    A(P('Escala', 'h2'))
    E(bullets(['<b>Recorregut:</b> 1 punt de dau = <b>2 cm</b> a la taula = 7 m reals. Un drive mitjà recorre uns 75–80 cm.',
               '<b>Green:</b> 1 punt de dau = <b>3 cm</b> al feltre.',
               'La taula de referència fa 190 × 100 cm. Un par 5 d’uns 500 m ocupa un tapet de 164 × 54 cm.']))
    A(P('Components', 'h2'))
    E(bullets(['<b>Daus de colors</b> (set tipus, vegeu la taula).',
               '<b>Tapet de cada forat</b>, amb carrer, rough, búnquers, aigua i green.',
               '<b>Regle transparent</b> marcat cada 2 cm, <b>escaire</b> per a la corba i <b>fletxa de vent</b> marcada cada 2 cm.',
               '<b>Cartes de vent</b> (direcció i força de 0 a 3) i <b>cartes de forat</b> (preparació del green).',
               f"<b>Fitxes de pals</b> ({len(PALOS['palos'])} pals) i <b>cartes d’habilitat</b> ({CARTAS.get('total_cartas', 30)} cartes).",
               '<b>Green:</b> feltre de 60 × 45 cm, regle de putt (cada 3 cm), marcador de punteria, 3 plantilles de caiguda i fitxes de caiguda.',
               'Una fitxa de bola per jugador.']))
    A(P('Els daus', 'h2'))
    A(P('Els daus estan ordenats en una <b>escala de graus</b>, de menys a més potència. Diverses regles fan que un dau '
        '<b>pugi o baixi un grau</b>: es canvia pel següent o l’anterior de l’escala.'))
    rows = [['Grau', 'Dau', 'Cares', 'Mitjana', 'Mitjana a la taula']]
    for i, d in enumerate(DADOS):
        n, c, caras = DADOS[d]
        med = sum(caras) / 6
        rows.append([str(i + 1), dado(d), ', '.join(map(str, caras)), f'{med:.2f}'.replace('.', ','), cm(med)])
    A(tabla(rows, [16 * mm, 34 * mm, 50 * mm, 22 * mm, 34 * mm]))
    A(P('Les cares 1 i 2 de cada dau (les dues primeres de la llista) són les de <b>cop pesat</b> des del búnquer. '
        'Si un dau repeteix valors, aquestes dues cares van marcades al dau físic.', 'small'))

    # ---------- 2. Partida ----------
    A(PageBreak())
    A(P('2. Com es juga una partida', 'h1'))
    A(P('En començar la partida', 'h2'))
    E(numbered(['<b>Draft de pals.</b> Cada jugador tria 2 pals (vegeu el capítol 5). Amb el Drive i el Pitching wedge, que porta tothom, '
                'i el putter, formen la seva bossa.',
                'Es sorteja l’ordre per al primer forat.']))
    A(P('En començar cada forat', 'h2'))
    E(numbered(['Es col·loca el tapet del forat i es prepara el green al feltre segons la carta del forat.',
                'Es revela la <b>carta de vent</b>: direcció i força (0 a 3). Val per a tot el forat.',
                '<b>Canvi de pal:</b> cada jugador pot canviar 1 dels seus 2 pals de draft per un dels que queden a la taula. '
                'Comença qui ha fet pitjor resultat al forat anterior.',
                '<b>Draft de cartes:</b> cada jugador aconsegueix 2 cartes d’habilitat per a aquest forat (capítol 6).',
                'Tothom juga des del tee.']))
    A(P('Durant el forat', 'h2'))
    A(P('Cada jugador juga els seus cops fins a arribar al green i després els putts fins a embocar. S’apunten els cops, '
        'incloses les penalitzacions. Les cartes que no s’han fet servir es descarten en acabar el forat.'))
    A(P('L’ordre de joc dins del forat encara no està decidit. La proposta és la del golf: juga primer qui és més lluny del forat.', 'small'))
    A(P('En acabar el forat', 'h2'))
    A(P('Guanya qui hagi fet menys cops en el conjunt de forats. Abans del forat següent es recullen totes les cartes d’habilitat i es barreja la baralla.'))

    # ---------- 3. El golpe ----------
    A(PageBreak())
    A(P('3. El cop', 'h1'))
    A(P('Abans de tirar', 'h2'))
    E(numbered(['<b>Triar pal</b> de la bossa. Des del búnquer hi ha pals prohibits (vegeu «Terreny»).',
                '<b>Triar un dau per a cada tram</b>, entre els colors que permet la fitxa del pal.',
                '<b>Declarar l’efecte lateral</b> (recte, draw, fade, hook o slice) i l’<b>efecte vertical</b> (neutre, backspin o topspin).',
                '<b>Declarar un cop especial</b> si es vol (capítol 5) i jugar les cartes de preparació.',
                '<b>Apuntar:</b> col·locar el regle sortint de la bola en la direcció triada.']))
    A(P('Tirar i moure', 'h2'))
    E(numbered(['<b>Tirar tots els daus.</b> Es poden jugar cartes de reacció.',
                '<b>Moure tram a tram</b>, en ordre: cop, vol i rebot. Cada tram avança el que marca el seu dau (2 cm per punt) '
                'i després s’hi apliquen la corba i el vent que li toquin.',
                '<b>Rebot:</b> la bola roda segons el terreny on ha caigut. Es poden jugar cartes d’aterratge.']))
    A(P('Els trams', 'h2'))
    A(tabla([['Tram', 'Dau', 'Vent', 'Corba'],
             ['<b>Cop</b>', 'El primer', 'Sí (excepte cop ras)', 'No: la bola surt baixa'],
             ['<b>Vol</b>', 'Els del mig', 'Sí', 'Sí: trams alts'],
             ['<b>Rebot</b>', 'L’últim', 'No', 'No: la bola roda']],
            [28 * mm, 34 * mm, 44 * mm, 64 * mm]))
    A(Spacer(1, 4))
    A(P('Les fustes tiren 4 daus (cop, dos de vol i rebot), els híbrids i els ferros 3 i els wedges 2. '
        'Als pals de 2 daus no hi ha tram de vol, així que <b>el dau de cop compta com a alt</b>: l’afecten el vent i la corba.'))
    A(P('Cada tram surt en la direcció en què ha acabat l’anterior', 'h2'))
    A(P('És la regla que fa que el vent i la corba s’acumulin, com en el golf real. A la taula, el regle del tram següent es recolza '
        'en els dos últims punts de la bola (on ha començat el tram i on ha quedat) i segueix aquella línia. '
        'El rebot roda en la direcció de l’últim tram.'))

    # ---------- viento ----------
    t1 = tabla([['Força', 'Desplaçament per tram', 'A la taula'], ['0', '0', '0 cm'], ['1', '½ punt', '1 cm'],
                ['2', '1 punt', '2 cm'], ['3', '2 punts', '4 cm']], [18 * mm, 42 * mm, 24 * mm], full=False)
    S.append(KeepTogether([P('El vent', 'h2'),
                           P('La carta de vent marca una de sis direccions i una força. En cada tram afectat, després d’avançar el que marca el dau, '
                             'la bola es desplaça en la direcció del vent amb la fletxa de vent:'),
                           Table([[t1, figura_viento()]], colWidths=[96 * mm, 74 * mm],
                                 style=[('VALIGN', (0, 0), (-1, -1), 'MIDDLE'), ('LEFTPADDING', (0, 0), (-1, -1), 0)])]))
    A(P('El desplaçament sembla petit, però com que cada tram surt en la direcció en què ha acabat l’anterior, el vent també '
        '<b>gira la bola</b> i la desviació creix tram a tram. Amb vent de costat, un drive mitjà es desvia uns 29 m amb força 1, '
        'uns 52 m amb força 2 i uns 93 m amb força 3.'))

    pts, det = E1
    pasos = [
        f"<b>Cop (groc, 10):</b> el regle avança 10 punts ({cm(10)}) cap a on s’apunta. El vent empeny la bola 1 punt ({cm(1)}) "
        f"en la seva direcció. La bola queda {cm(det[0]['b'][1])} a la dreta de la línia de punteria.",
        f"<b>Vol 1 (blanc, 9):</b> el regle es recolza en la sortida i en la bola, i segueix aquella línia {cm(9)}. Fletxa de vent: {cm(1)}. "
        f"Desviació acumulada: {cm(det[1]['b'][1])}.",
        f"<b>Vol 2 (blanc, 9):</b> igual que l’anterior: {cm(9)} seguint la línia del vol 1 i {cm(1)} de vent. "
        f"Desviació: {cm(det[2]['b'][1])}. Aquí cau la bola.",
        f"<b>Rebot (verd, 7):</b> cau al carrer (×1) i roda {cm(7)} en la direcció de l’últim tram.",
        f"<b>Resultat:</b> la bola recorre uns {m(math.hypot(*pts[-1]))} i acaba {cm(pts[-1][1])} (uns {m(pts[-1][1])}) a la dreta d’on s’ha apuntat. "
        f"Sense vent hauria anat recta {m(35)}."]
    S.append(KeepTogether([P('Exemple: Fusta 5 amb vent de força 2 de costat', 'h3'),
                           dibujar_golpe(E1, ['amarillo', 'blanco', 'blanco', 'verde'], 'Fusta 5 · groc 10, blanc 9, blanc 9, verd 7 · vent 2 de costat ↘', 60, 2),
                           P('Vista des de dalt, a escala. La bola surt cap a la dreta del dibuix; avall és la dreta del jugador.', 'cap')]))
    E(numbered(pasos))
    A(P('Alguns trets canvien la força: <b>Exposat al vent</b> suma 1 als trams alts, <b>Vol penetrant</b> resta 1 amb vent a favor o en contra, '
        'i el <b>cop ras</b> deixa el dau de cop sense vent. El cop especial <b>Stinger</b> deixa tots els trams sense vent.', 'small'))

    # ---------- curva ----------
    S.append(KeepTogether([P('Cops amb efecte lateral (corba)', 'h2'),
                           P('L’efecte lateral es declara abans de tirar. En cada tram alt, després d’avançar, la bola es desplaça cap a un costat amb l’'
                             '<b>escaire</b>, perpendicular al regle i recolzat al final del tram:'),
                           tabla([['Efecte', 'Cap a', 'Desplaçament per tram alt', 'A la taula'],
             ['Recte', '—', '0', '0 cm'], ['Draw', 'Esquerra', '1 punt', '2 cm'], ['Fade', 'Dreta', '1 punt', '2 cm'],
             ['Hook', 'Esquerra', '2 punts', '4 cm'], ['Slice', 'Dreta', '2 punts', '4 cm']],
            [24 * mm, 26 * mm, 52 * mm, 26 * mm])]))
    A(Spacer(1, 4))
    A(P('Com que cada tram hereta la direcció de l’anterior, la corba creix cap al final del vol. El dau de cop no fa corba, perquè la bola surt baixa '
        '(excepte als pals de 2 daus). Ordre a cada tram: primer el regle, després l’escaire i finalment la fletxa de vent.'))
    pts, det = E2
    pasos2 = [
        f"<b>Cop (groc, 10):</b> surt baix, així que no fa corba. Avança {cm(10)} i el vent en contra el frena ½ punt ({cm(.5)}): queda a {cm(9.5)}.",
        f"<b>Vol (blanc, 9):</b> {cm(9)} amb el regle; l’escaire el desplaça 1 punt ({cm(1)}) a la dreta pel fade, i el vent el frena "
        f"{cm(.5)}. La bola cau {cm(det[1]['b'][1])} a la dreta de la línia de punteria.",
        f"<b>Rebot (blau, 6):</b> cau al carrer i roda {cm(6)} seguint la direcció del vol, que ja va cap a la dreta: acaba {cm(pts[-1][1])} a la dreta.",
        f"<b>Resultat:</b> uns {m(math.hypot(*pts[-1]))} de cop. Per deixar-la al centre del carrer, el jugador hauria d’haver apuntat una mica a l’esquerra."]
    S.append(KeepTogether([P('Exemple: Ferro 5 amb fade i vent de força 1 en contra', 'h3'),
                           dibujar_golpe(E2, ['amarillo', 'blanco', 'azul'], 'Ferro 5 · groc 10, blanc 9, blau 6 · fade · vent 1 en contra', 180, 1, curva=1),
                           P('La fletxa taronja és l’escaire de la corba; la blau clar, la fletxa de vent.', 'cap')]))
    E(numbered(pasos2))

    # ---------- rebote ----------
    A(P('Rebot i efecte vertical', 'h2'))
    A(P('El dau de rebot es multiplica pel terreny on cau la bola, i després s’hi aplica l’efecte vertical:'))
    A(tabla([['Terreny on cau', 'Rebot'], ['Carrer o green', '×1'], ['Rough', '×½, arrodonint cap avall'],
             ['Búnquer', '×0: la bola es clava'], ['Aigua o fora de límits', 'La bola no roda (penalització)']],
            [60 * mm, 80 * mm]))
    A(Spacer(1, 4))
    E(bullets(['<b>Backspin:</b> −3 al rebot (la bola no roda enrere, excepte amb el tret Retrocés).',
               '<b>Topspin:</b> +2 al rebot.',
               'Alguns pals canvien el backspin (Efecte: −4, Retrocés: −5) o no el permeten (Sense backspin).']))

    # ---------- golpe fallado y terreno ----------
    A(P('Fallada i cop màxim', 'h2'))
    A(P('Cada dau porta dues cares marcades: <b>✗</b> a la cara més baixa i <b>★</b> a la més alta. Si un dau repeteix valors, només se’n marca una, '
        'així que cada marca surt 1 de cada 6 vegades amb qualsevol dau. Només compta el <b>dau de cop</b>:'))
    E(bullets(['<b>Cara ✗: fallada.</b> El cop surt malament, cada pal a la seva manera: el Drive fa slice, els híbrids tiren a l’esquerra, '
               'els ferros llargs surten topats i els wedges agafen terra o surten calbs.',
               '<b>Cara ★: cop màxim.</b> El cop surt perfecte: els pals llargs guanyen distància i els curts, control.',
               'Cada fitxa diu la fallada i el cop màxim del seu pal (taules al capítol 5). Des del búnquer, el cop pesat substitueix la fallada.']))
    A(P('Terreny des del qual es colpeja', 'h2'))
    A(tabla([['Des de', 'Regla'],
             ['<b>Rough</b>', '−2 al dau de cop.'],
             ['<b>Búnquer de carrer</b>', 'Només ferros 5 a 9, wedges i pals amb Surt de la sorra. El dau de cop baixa un grau.'],
             ['<b>Búnquer de green</b>', 'Només wedges. El dau de cop baixa un grau.'],
             ['<b>Cop pesat</b> (búnquer)', 'Si el dau de cop treu la cara 1 o 2, compta la meitat (arrodonint cap avall) i la corba de cada '
                                              'tram de vol augmenta 1 punt a la dreta. Substitueix la fallada del pal.'],
             ['<b>Aigua o fora de límits</b>', 'Un cop de penalització i es repeteix des del mateix lloc.']],
            [42 * mm, 128 * mm]))
    A(Spacer(1, 4))
    A(P('Com que el Pitching wedge sempre va a la bossa, sempre hi ha un pal vàlid per sortir del búnquer. '
        'La carta <b>Joc des del rough</b> anul·la la penalització del rough i totes les restriccions del búnquer.', 'small'))

    # ---------- 4. green ----------
    A(PageBreak())
    A(P('4. El green', 'h1'))
    A(P('Quan la bola acaba al green del tapet, es passa al feltre a la mateixa casella (tots dos tenen una quadrícula de la A a la E i de l’1 al 5). '
        'Al green <b>no es mesura res abans de tirar</b>: l’angle i la força es calculen a ull.'))
    E(numbered(['<b>Llegir el green:</b> mirar les fitxes de caiguda.',
                '<b>Apuntar a ull:</b> col·locar el marcador de punteria compensant la caiguda.',
                '<b>Triar un dau</b> de qualsevol color: és la força.',
                '<b>Tirar</b> i col·locar el regle de putt (o la plantilla) sortint de la bola cap al marcador. La bola avança el que marca el dau, a 3 cm per punt.',
                '<b>Comprovar si entra</b> segons els punts que li quedaven en passar pel forat.']))
    A(P('Caigudes', 'h2'))
    A(tabla([['Direcció del putt', 'Què es fa servir', 'Efecte'],
             ['Costa avall (±30° a favor de la fletxa)', 'Regle recte', 'El dau suma la força de la caiguda'],
             ['Costa amunt (±30° contra la fletxa)', 'Regle recte', 'El dau resta la força'],
             ['De costat (la resta)', 'Plantilla d’aquella força (suau, mitjana o forta)', 'El dau no canvia; la bola fa corba cap avall']],
            [56 * mm, 52 * mm, 62 * mm]))
    A(Spacer(1, 4))
    A(P('Si la bola travessa una carena, al punt on la travessa es canvia de regle o de plantilla i se segueix amb el recorregut que li queda.'))
    A(P('Embocar', 'h2'))
    A(tabla([['Punts que li quedaven en passar pel forat', 'Resultat'], ['0–2', '<b>Entra</b>'],
             ['3–4', 'Toca la vora i es queda 1 punt per darrere del forat'], ['5 o més', 'Passa per sobre i recorre la distància completa']],
            [80 * mm, 90 * mm]))
    A(Spacer(1, 4))
    E(bullets(['<b>Putt concedit:</b> si la bola acaba a 1 punt (3 cm) o menys del forat, s’emboca amb un cop més, sense tirar.',
               '<b>Putt suau:</b> declarat abans de tirar, el dau compta la meitat, arrodonint cap amunt.',
               '<b>Sortir del feltre:</b> la bola es col·loca a la vora per on ha sortit, sense penalització.']))

    # ---------- 5. palos ----------
    A(PageBreak())
    A(P('5. Els pals', 'h1'))
    A(P('La bossa', 'h2'))
    A(P('Cada jugador porta <b>4 pals</b> i el putter: el <b>Drive</b> i el <b>Pitching wedge</b>, que porta tothom i no tenen trets, '
        'i <b>2 pals del draft</b>, triats entre fustes, híbrids i ferros. Només es pot colpejar amb els pals de la bossa.'))
    A(P('Draft de pals', 'h2'))
    nd = sum(p['bolsa'] == 'draft' for p in PALOS['palos'])
    E(numbered([f'En començar la partida es posen cap per amunt les {nd} fitxes de draft (una de cada pal).',
                '<b>Primera ronda:</b> cada jugador tria 1 pal. L’ordre es sorteja.',
                '<b>Segona ronda:</b> en ordre invers; qui ha triat l’últim tria ara el primer.',
                '<b>A cada forat</b>, després de veure el vent, cada jugador pot canviar 1 dels seus 2 pals per un de la taula.']))
    A(P('Com es llegeix una fitxa', 'h2'))
    A(P('La fitxa indica els daus permesos a cada tram, la distància mitjana, la <b>fallada</b> (cara ✗) i el <b>cop màxim</b> (cara ★), '
        'els <b>trets</b> del pal (avantatges, inconvenients i restriccions) i el <b>cop especial</b> que desbloqueja.'))
    G = PALOS['golpes']
    R = PALOS['rasgos']
    FAM = {f['id']: f['nombre'] for f in PALOS['familias']}
    rows = [['Pal', 'Daus (cop · vol · rebot)', 'Distància', 'Trets', 'Cop especial']]
    for p in PALOS['palos']:
        if p['bolsa'] == 'fuera':
            continue
        dd = ' · '.join(nombres_dados(t['dados']) for t in p['tramos'])
        d = p['distancia']['m']
        rs = ', '.join(R[k]['nombre'] for k in p['rasgos']) or '—'
        tag = ' <font color="#1d6a3d">(fix)</font>' if p['bolsa'] == 'fijo' else ''
        rows.append([f"<b>{p['nombre']}</b>{tag}", dd, f'{d[0]}–{d[1]} m', rs, G[p['golpe']]['nombre'] if p['golpe'] else '—'])
    A(tabla(rows, [24 * mm, 50 * mm, 23 * mm, 45 * mm, 28 * mm]))
    fuera = [p['nombre'] for p in PALOS['palos'] if p['bolsa'] == 'fuera']
    if fuera:
        A(P(f"Fora del draft de moment: {', '.join(fuera)}.", 'small'))
    FA, MX = PALOS['fallos'], PALOS['maximos']
    NP = lambda campo, k: ', '.join(p['nombre'] for p in PALOS['palos'] if p[campo] == k and p['bolsa'] != 'fuera')
    A(P('Fallades (cara ✗)', 'h2'))
    rows = [['Fallada', 'Efecte', 'Pals']] + [[f"<b>{f['nombre']}</b>", f['efecto'], NP('fallo', k)] for k, f in FA.items()]
    A(tabla(rows, [28 * mm, 92 * mm, 50 * mm]))
    A(P('Cops màxims (cara ★)', 'h2'))
    rows = [['Cop màxim', 'Efecte', 'Pals']] + [[f"<b>{f['nombre']}</b>", f['efecto'], NP('maximo', k)] for k, f in MX.items()]
    A(tabla(rows, [28 * mm, 92 * mm, 50 * mm]))
    A(P('Les fitxes completes de cada pal són al capítol 8.', 'small'))
    A(P('Cops especials', 'h2'))
    A(P('Cada pal del draft <b>desbloqueja un cop especial</b>, que es declara abans de tirar sense gastar cap carta. La carta d’habilitat del mateix nom '
        'permet fer aquest cop amb qualsevol pal. Com a màxim es fa un cop especial per cop.'))
    rows = [['Cop', 'Efecte', 'El desbloquegen']]
    for k, g in G.items():
        rows.append([f"<b>{g['nombre']}</b>", g['efecto'], ', '.join(p['nombre'] for p in PALOS['palos'] if p['golpe'] == k)])
    A(tabla(rows, [28 * mm, 92 * mm, 50 * mm]))
    A(Spacer(1, 4))
    S.append(caja([P('El cop Stinger és el cop ras portat a l’extrem: amb una Fusta 3, en lloc de 266 m de mitjana en fa 238, però amb vent 3 de costat '
                     'el cop normal es desvia entre 46 i 86 m i el Stinger no es desvia gens. Si la bola cau a l’aigua, rebota: '
                     'amb un dau de rebot de 7, roda 3 punts (6 cm) i pot sortir a la vora.', 'box')], 'Exemple: quan compensa el cop Stinger'))
    A(P('Trets', 'h2'))
    TIPO = {'ventaja': 'Avantatge', 'inconveniente': 'Inconvenient', 'restriccion': 'Restricció'}
    TR = {'golpe': 'Cop', 'vuelo': 'Vol', 'rebote': 'Rebot', 'alto': 'Trams alts', 'palo': 'Pal'}
    rows = [['Tret', 'Tram', 'Tipus', 'Regla']]
    for k, r in R.items():
        rows.append([f"<b>{r['nombre']}</b>", TR[r['tramo']], TIPO[r['tipo']], r['efecto']])
    A(tabla(rows, [36 * mm, 22 * mm, 27 * mm, 85 * mm]))
    A(P('Si una carta i un tret canvien el mateix, mana la carta.', 'small'))

    # ---------- 6. cartas ----------
    A(PageBreak())
    A(P('6. Cartes d’habilitat', 'h1'))
    A(P(f"Cada jugador té <b>2 cartes per forat</b>. La baralla té {CARTAS.get('total_cartas', 30)} cartes. "
        'Es poden jugar al cop que es vulgui, fins i tot totes dues al mateix cop, però mai dues cartes iguals al mateix cop.'))
    A(P('Draft de cartes', 'h2'))
    E(numbered(['Es revelen a la taula tantes cartes com jugadors més 2.',
                '<b>Primera ronda:</b> cada jugador tria 1 carta. Comença qui ha fet pitjor resultat al forat anterior (al primer forat, es sorteja).',
                'Es reposa la taula fins a tenir altra vegada jugadors + 2 cartes.',
                '<b>Segona ronda:</b> en ordre invers.',
                'Les cartes que queden a la taula es descarten.']))
    MOM = [('preparacion', 'Preparació (abans de tirar)'), ('reaccion', 'Reacció (després de tirar, abans de moure)'),
           ('aterrizaje', 'Aterratge (en caure o en acabar de rodar)'), ('green', 'Green (minijoc de putt)')]
    for mid, mnom in MOM:
        cs = [c for c in CARTAS['cartas'] if c['momento'] == mid]
        if not cs:
            continue
        A(P(mnom, 'h3'))
        rows = [['Carta', 'Efecte', 'Còpies']]
        for c in cs:
            rows.append([f"<b>{c['nombre']}</b>" + (' <font color="#1d6a3d">(cop especial)</font>' if c.get('golpe_especial') else ''),
                         c['efecto'], str(c['copias'])])
        A(tabla(rows, [40 * mm, 112 * mm, 18 * mm]))

    # ---------- 7. referencia rápida ----------
    A(PageBreak())
    A(P('7. Referència ràpida', 'h1'))
    A(tabla([['Concepte', 'Regla'],
             ['Escala', '1 punt = 2 cm (recorregut) · 3 cm (green) · 7 m reals'],
             ['Ordre d’un tram', 'Regle (dau) → escaire (corba, només trams alts) → fletxa de vent'],
             ['Direcció', 'Cada tram surt en la direcció en què ha acabat l’anterior'],
             ['Vent per tram', 'Força 1: 1 cm · 2: 2 cm · 3: 4 cm. Afecta el cop i el vol, no el rebot'],
             ['Corba per tram alt', 'Draw/fade 2 cm · hook/slice 4 cm'],
             ['Rebot', 'Carrer i green ×1 · rough ×½ · búnquer ×0 · backspin −3 · topspin +2'],
             ['Fallada / màxim', 'Cara ✗ o ★ del dau de cop: s’aplica la fallada o el cop màxim del pal (1 de cada 6 cadascuna)'],
             ['Rough', '−2 al dau de cop'],
             ['Búnquer', 'Carrer: ferros 5–9, wedges i Surt de la sorra · green: només wedges · cop −1 grau · cares 1–2: cop pesat (½)'],
             ['Aigua / fora', '+1 cop i es repeteix des del mateix lloc'],
             ['Bossa', 'Drive + Pitching wedge + 2 pals de draft + putter'],
             ['Cop especial', 'Un per cop: gratis amb el seu pal, amb carta amb qualsevol pal'],
             ['Green', 'Un dau a ull · entra amb 0–2 punts de sobra · putt concedit a 1 punt o menys']],
            [40 * mm, 130 * mm]))
    A(P('Pendent de decidir', 'h2'))
    E(bullets(['Ordre de joc dins del forat (proposta: primer qui és més lluny).',
               'Joc curt: el Pitching wedge fa 79 m com a mínim i costa aturar la bola al green des de menys de 50 m. '
               'Proposta: cop d’aproximació amb qualsevol pal, tirant només el dau de rebot.',
               'Què fer amb el Gap wedge, el Sand wedge i el Lob wedge, que ara queden fora del draft.',
               'Escala del green (3 o 4 cm per punt) i si es recull la bola després del tercer putt.']))
    # ---------- 8. fichas ----------
    A(PageBreak())
    A(P('8. Fitxes dels pals', 'h1'))
    A(P('Les mateixes fitxes que s’imprimeixen per jugar: els daus de cada tram, la distància, la fallada (cara ✗), el cop màxim (cara ★), '
        'els trets i el cop especial. També es poden imprimir a mida de joc des de fichas.html.'))
    for f in fichas():
        A(f)
    doc.build(S)


if __name__ == '__main__':
    out = ROOT / 'manual.ca.pdf'
    construir(out)
    print(out)
