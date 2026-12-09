#!/usr/bin/env python3
"""Genera manual.pdf: cómo se juega a Hole in one.

Uso: python3 tools/manual.py   (desde la raíz del repo)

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
    'azul': ('Azul', '#2c66cf', [5, 6, 6, 7, 7, 8]),
    'verde': ('Verde', '#2f9a52', [6, 7, 7, 8, 8, 9]),
    'blanco': ('Blanco', '#f3f0e6', [8, 9, 9, 10, 10, 10]),
    'amarillo': ('Amarillo', '#f2c230', [9, 9, 10, 10, 11, 11]),
    'rojo': ('Rojo', '#d23b2c', [9, 10, 10, 11, 11, 12]),
    'fuerte': ('Violeta fuerte', '#4a1d86', [10, 10, 11, 12, 13, 14]),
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
        ax.text(xmax - .2, -.35, 'línea de apunte', color='white', fontsize=7, ha='right', alpha=.9)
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
            ax.text(mx, my - .55, f"{'Golpe' if d['rol'] == 'golpe' else 'Vuelo'} {d['v']}", color='white', fontsize=7.5, ha='center',
                    fontweight='bold', zorder=5)
        ax.plot(*b, 'o', ms=4, color='white', mec='#13241a', mew=.6, zorder=6)
    ax.plot(0, 0, 'o', ms=5, color='white', mec='#13241a', zorder=6)
    ax.text(0, .9, 'salida', color='white', fontsize=7, ha='center')
    if viento_dir is not None and fuerza:
        wx, wy = xmin + 2.2, ymax - 1.6
        a = math.radians(viento_dir)
        ax.annotate('', xy=(wx + 1.1 * math.cos(a), wy + 1.1 * math.sin(a)), xytext=(wx - 1.1 * math.cos(a), wy - 1.1 * math.sin(a)),
                    arrowprops=dict(arrowstyle='-|>', color='white', lw=2))
        ax.text(wx + 1.9, wy, f'Viento {fuerza}', color='white', fontsize=7.5, ha='left', va='center', fontweight='bold')
    ax.set_xlim(xmin, xmax)
    ax.set_ylim(ymax, ymin)  # y hacia abajo = derecha del jugador
    ax.set_aspect('equal')
    ax.set_xticks(range(0, int(xmax) + 1, 5))
    ax.set_xticklabels([f'{x * 2} cm' for x in range(0, int(xmax) + 1, 5)], fontsize=6.5)
    ax.set_yticks([])
    for s in ax.spines.values():
        s.set_visible(False)
    ax.set_title(titulo, fontsize=9, loc='left')
    leg = [plt.Line2D([], [], color='#13241a', lw=2, label='regla (valor del dado)'),
           plt.Line2D([], [], color='#9ad4ec', lw=2, label='flecha de viento')]
    if curva:
        leg.append(plt.Line2D([], [], color='#ff8a1f', lw=2, label='escuadra (curva)'))
    leg.append(plt.Line2D([], [], color='#2f9a52', lw=2.5, ls=(0, (3, 2)), label='rebote'))
    ax.legend(handles=leg, loc='upper left', fontsize=6.5, frameon=True, ncol=len(leg))
    return figura(fig)


def figura_viento():
    fig, ax = plt.subplots(figsize=(3.2, 3.2))
    ax.set_aspect('equal')
    ax.axis('off')
    nombres = ['a favor', 'de lado ↘', 'de lado ↙', 'en contra', 'de lado ↖', 'de lado ↗']
    ax.add_patch(plt.Circle((0, 0), 1.25, fill=False, color='#d6ddd0'))
    ax.annotate('', xy=(0.9, 0), xytext=(-0.9, 0), arrowprops=dict(arrowstyle='-|>', color='#1d6a3d', lw=2))
    ax.text(0, .18, 'hacia el green', ha='center', fontsize=7, color='#1d6a3d')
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
    canvas.drawString(20 * mm, 12 * mm, 'Hole in one · Manual de juego (prototipo)')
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
    canvas.drawString(x, H - 84 * mm, 'Manual de juego')
    canvas.setFont('Sans', 10)
    canvas.drawString(x, H - 96 * mm, 'Un juego de mesa de golf con dados de colores, reglas transparentes')
    canvas.drawString(x, H - 102 * mm, 'y un tapete por hoyo. De 2 a 6 jugadores.')
    canvas.setFont('Sans', 8.5)
    canvas.drawString(x, 30 * mm, 'Prototipo en pruebas. Las reglas pueden cambiar.')
    canvas.drawString(x, 25 * mm, 'Simulador: tortajet.github.io/golf-dados')
    canvas.restoreState()


# ---------- fichas de palos (como fichas.html) ----------
FICHA = {'fam': {'madera': 'Madera', 'hibrido': 'Híbrido', 'hierro': 'Hierro', 'wedge': 'Wedge'},
         'bolsa': {'fijo': 'siempre en la bolsa', 'draft': 'draft', 'fuera': 'fuera del draft'},
         'tramo': {'golpe': 'Golpe', 'vuelo': 'Vuelo', 'rebote': 'Rebote', 'alto': 'Tramos altos', 'palo': 'Palo'},
         'tipo': {'ventaja': 'Ventaja', 'inconveniente': 'Inconveniente', 'restriccion': 'Restricción'},
         'fallo': '✗ Fallo', 'maximo': '★ Máximo', 'especial': 'Golpe especial', 'mesa': 'en la mesa'}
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
                          bottomMargin=20 * mm, title='Hole in one · Manual de juego', author='Hole in one',
                          subject='Reglas del juego de mesa Hole in one')
    fr = Frame(doc.leftMargin, doc.bottomMargin, doc.width, doc.height, id='f')
    doc.addPageTemplates([PageTemplate(id='portada', frames=[fr], onPage=portada),
                          PageTemplate(id='normal', frames=[fr], onPage=pie)])
    from reportlab.platypus.doctemplate import NextPageTemplate
    S = [NextPageTemplate('normal'), PageBreak()]
    A = S.append
    E = S.extend

    # ---------- 1. El juego ----------
    A(P('1. El juego', 'h1'))
    A(P('Cada jugador intenta meter la bola en el hoyo con el menor número de golpes, como en el golf. '
        'Cada golpe se resuelve tirando <b>dados de colores</b>: cada dado es un <b>tramo</b> del recorrido de la bola. '
        'La bola se mueve sobre un tapete del hoyo con una <b>regla transparente</b>, así que no hay casillas: '
        'el viento, la curva y el terreno se aplican midiendo.'))
    A(P('Cuando la bola llega al green, el putt se juega en un <b>fieltro aparte</b>, a mayor escala, con un solo dado.'))
    A(P('Escala', 'h2'))
    E(bullets(['<b>Recorrido:</b> 1 punto de dado = <b>2 cm</b> en la mesa = 7 m reales. Un drive medio recorre unos 75–80 cm.',
               '<b>Green:</b> 1 punto de dado = <b>3 cm</b> en el fieltro.',
               'La mesa de referencia mide 190 × 100 cm. Un par 5 de unos 500 m ocupa un tapete de 164 × 54 cm.']))
    A(P('Componentes', 'h2'))
    E(bullets(['<b>Dados de colores</b> (siete tipos, ver la tabla).',
               '<b>Tapete de cada hoyo</b>, con calle, rough, búnkeres, agua y green.',
               '<b>Regla transparente</b> marcada cada 2 cm, <b>escuadra</b> para la curva y <b>flecha de viento</b> marcada cada 2 cm.',
               '<b>Cartas de viento</b> (dirección y fuerza de 0 a 3) y <b>cartas de hoyo</b> (preparación del green).',
               f"<b>Fichas de palos</b> ({len(PALOS['palos'])} palos) y <b>cartas de habilidad</b> ({CARTAS.get('total_cartas', 30)} cartas).",
               '<b>Green:</b> fieltro de 60 × 45 cm, regla de putt (cada 3 cm), marcador de apunte, 3 plantillas de caída y fichas de caída.',
               'Una ficha de bola por jugador.']))
    A(P('Los dados', 'h2'))
    A(P('Los dados están ordenados en una <b>escalera de grados</b>, de menos a más potencia. Varias reglas hacen que un dado '
        '<b>suba o baje un grado</b>: se cambia por el siguiente o el anterior de la escalera.'))
    rows = [['Grado', 'Dado', 'Caras', 'Media', 'Media en la mesa']]
    for i, d in enumerate(DADOS):
        n, c, caras = DADOS[d]
        med = sum(caras) / 6
        rows.append([str(i + 1), dado(d), ', '.join(map(str, caras)), f'{med:.2f}'.replace('.', ','), cm(med)])
    A(tabla(rows, [16 * mm, 34 * mm, 50 * mm, 22 * mm, 34 * mm]))
    A(P('Las caras 1 y 2 de cada dado (las dos primeras de la lista) son las de <b>golpe pesado</b> desde el búnker. '
        'Si un dado repite valores, esas dos caras van marcadas en el dado físico.', 'small'))

    # ---------- 2. Partida ----------
    A(PageBreak())
    A(P('2. Cómo se juega una partida', 'h1'))
    A(P('Al empezar la partida', 'h2'))
    E(numbered(['<b>Draft de palos.</b> Cada jugador elige 2 palos (ver el capítulo 5). Con el Drive y el Pitching wedge, que lleva todo el mundo, '
                'y el putter, forman su bolsa.',
                'Se sortea el orden para el primer hoyo.']))
    A(P('Al empezar cada hoyo', 'h2'))
    E(numbered(['Se coloca el tapete del hoyo y se prepara el green en el fieltro según la carta del hoyo.',
                'Se revela la <b>carta de viento</b>: dirección y fuerza (0 a 3). Vale para todo el hoyo.',
                '<b>Cambio de palo:</b> cada jugador puede cambiar 1 de sus 2 palos de draft por uno de los que quedan en la mesa. '
                'Empieza quien hizo peor resultado en el hoyo anterior.',
                '<b>Draft de cartas:</b> cada jugador consigue 2 cartas de habilidad para este hoyo (capítulo 6).',
                'Todos juegan desde el tee.']))
    A(P('Durante el hoyo', 'h2'))
    A(P('Cada jugador juega sus golpes hasta llegar al green y después los putts hasta embocar. Se apuntan los golpes, '
        'incluidas las penalizaciones. Las cartas que no se han usado se descartan al terminar el hoyo.'))
    A(P('El orden de juego dentro del hoyo todavía no está decidido. La propuesta es la del golf: juega primero quien está más lejos del hoyo.', 'small'))
    A(P('Al terminar el hoyo', 'h2'))
    A(P('Gana quien haya hecho menos golpes en el conjunto de hoyos. Antes del siguiente hoyo se recogen todas las cartas de habilidad y se baraja el mazo.'))

    # ---------- 3. El golpe ----------
    A(PageBreak())
    A(P('3. El golpe', 'h1'))
    A(P('Antes de tirar', 'h2'))
    E(numbered(['<b>Elegir palo</b> de la bolsa. Desde el búnker hay palos prohibidos (ver «Terreno»).',
                '<b>Elegir un dado para cada tramo</b>, entre los colores que permite la ficha del palo.',
                '<b>Declarar el efecto lateral</b> (recto, draw, fade, hook o slice) y el <b>efecto vertical</b> (neutro, backspin o topspin).',
                '<b>Declarar un golpe especial</b> si se quiere (capítulo 5) y jugar las cartas de preparación.',
                '<b>Apuntar:</b> colocar la regla saliendo de la bola en la dirección elegida.']))
    A(P('Tirar y mover', 'h2'))
    E(numbered(['<b>Tirar todos los dados.</b> Se pueden jugar cartas de reacción.',
                '<b>Mover tramo a tramo</b>, en orden: golpe, vuelo y rebote. Cada tramo avanza lo que marca su dado (2 cm por punto) '
                'y después se aplican la curva y el viento que le toquen.',
                '<b>Rebote:</b> la bola rueda según el terreno donde ha caído. Se pueden jugar cartas de aterrizaje.']))
    A(P('Los tramos', 'h2'))
    A(tabla([['Tramo', 'Dado', 'Viento', 'Curva'],
             ['<b>Golpe</b>', 'El primero', 'Sí (salvo golpe raso)', 'No: la bola sale baja'],
             ['<b>Vuelo</b>', 'Los del medio', 'Sí', 'Sí: tramos altos'],
             ['<b>Rebote</b>', 'El último', 'No', 'No: la bola rueda']],
            [28 * mm, 34 * mm, 44 * mm, 64 * mm]))
    A(Spacer(1, 4))
    A(P('Las maderas tiran 4 dados (golpe, dos de vuelo y rebote), los híbridos y los hierros 3 y los wedges 2. '
        'En los palos de 2 dados no hay tramo de vuelo, así que <b>el dado de golpe cuenta como alto</b>: le afectan el viento y la curva.'))
    A(P('Cada tramo sale en la dirección en la que acabó el anterior', 'h2'))
    A(P('Es la regla que hace que el viento y la curva se acumulen, como en el golf real. En la mesa, la regla del siguiente tramo se apoya '
        'en los dos últimos puntos de la bola (donde empezó el tramo y donde ha quedado) y sigue esa línea. '
        'El rebote rueda en la dirección del último tramo.'))

    # ---------- viento ----------
    t1 = tabla([['Fuerza', 'Desplazamiento por tramo', 'En la mesa'], ['0', '0', '0 cm'], ['1', '½ punto', '1 cm'],
                ['2', '1 punto', '2 cm'], ['3', '2 puntos', '4 cm']], [18 * mm, 42 * mm, 24 * mm], full=False)
    S.append(KeepTogether([P('El viento', 'h2'),
                           P('La carta de viento marca una de seis direcciones y una fuerza. En cada tramo afectado, después de avanzar lo que marca el dado, '
                             'la bola se desplaza en la dirección del viento con la flecha de viento:'),
                           Table([[t1, figura_viento()]], colWidths=[96 * mm, 74 * mm],
                                 style=[('VALIGN', (0, 0), (-1, -1), 'MIDDLE'), ('LEFTPADDING', (0, 0), (-1, -1), 0)])]))
    A(P('El desplazamiento parece pequeño, pero como cada tramo sale en la dirección en que acabó el anterior, el viento también '
        '<b>gira la bola</b> y el desvío crece tramo a tramo. Con viento de lado, un drive medio se desvía unos 29 m con fuerza 1, '
        'unos 52 m con fuerza 2 y unos 93 m con fuerza 3.'))

    pts, det = E1
    pasos = [
        f"<b>Golpe (amarillo, 10):</b> la regla avanza 10 puntos ({cm(10)}) hacia el apunte. El viento la empuja 1 punto ({cm(1)}) "
        f"en su dirección. La bola queda {cm(det[0]['b'][1])} a la derecha de la línea de apunte.",
        f"<b>Vuelo 1 (blanco, 9):</b> la regla se apoya en la salida y en la bola, y sigue esa línea {cm(9)}. Flecha de viento: {cm(1)}. "
        f"Desvío acumulado: {cm(det[1]['b'][1])}.",
        f"<b>Vuelo 2 (blanco, 9):</b> igual que el anterior: {cm(9)} siguiendo la línea del vuelo 1 y {cm(1)} de viento. "
        f"Desvío: {cm(det[2]['b'][1])}. Aquí cae la bola.",
        f"<b>Rebote (verde, 7):</b> cae en calle (×1) y rueda {cm(7)} en la dirección del último tramo.",
        f"<b>Resultado:</b> la bola recorre unos {m(math.hypot(*pts[-1]))} y acaba {cm(pts[-1][1])} (unos {m(pts[-1][1])}) a la derecha de donde se apuntó. "
        f"Sin viento habría ido recta {m(35)}."]
    S.append(KeepTogether([P('Ejemplo: Madera 5 con viento de fuerza 2 de lado', 'h3'),
                           dibujar_golpe(E1, ['amarillo', 'blanco', 'blanco', 'verde'], 'Madera 5 · amarillo 10, blanco 9, blanco 9, verde 7 · viento 2 de lado ↘', 60, 2),
                           P('Vista desde arriba, a escala. La bola sale hacia la derecha del dibujo; abajo es la derecha del jugador.', 'cap')]))
    E(numbered(pasos))
    A(P('Algunos rasgos cambian la fuerza: <b>Expuesto al viento</b> suma 1 en los tramos altos, <b>Vuelo penetrante</b> resta 1 con viento a favor o en contra, '
        'y el <b>golpe raso</b> deja el dado de golpe sin viento. El golpe especial <b>Stinger</b> deja todos los tramos sin viento.', 'small'))

    # ---------- curva ----------
    S.append(KeepTogether([P('Golpes con efecto lateral (curva)', 'h2'),
                           P('El efecto lateral se declara antes de tirar. En cada tramo alto, después de avanzar, la bola se desplaza hacia un lado con la '
                             '<b>escuadra</b>, perpendicular a la regla y apoyada en el final del tramo:'),
                           tabla([['Efecto', 'Hacia', 'Desplazamiento por tramo alto', 'En la mesa'],
             ['Recto', '—', '0', '0 cm'], ['Draw', 'Izquierda', '1 punto', '2 cm'], ['Fade', 'Derecha', '1 punto', '2 cm'],
             ['Hook', 'Izquierda', '2 puntos', '4 cm'], ['Slice', 'Derecha', '2 puntos', '4 cm']],
            [24 * mm, 26 * mm, 52 * mm, 26 * mm])]))
    A(Spacer(1, 4))
    A(P('Como cada tramo hereda la dirección del anterior, la curva crece hacia el final del vuelo. El dado de golpe no curva, porque la bola sale baja '
        '(salvo en los palos de 2 dados). Orden en cada tramo: primero la regla, luego la escuadra y por último la flecha de viento.'))
    pts, det = E2
    pasos2 = [
        f"<b>Golpe (amarillo, 10):</b> sale bajo, así que no curva. Avanza {cm(10)} y el viento en contra lo frena ½ punto ({cm(.5)}): queda a {cm(9.5)}.",
        f"<b>Vuelo (blanco, 9):</b> {cm(9)} con la regla; la escuadra lo desplaza 1 punto ({cm(1)}) a la derecha por el fade, y el viento lo frena "
        f"{cm(.5)}. La bola cae {cm(det[1]['b'][1])} a la derecha de la línea de apunte.",
        f"<b>Rebote (azul, 6):</b> cae en calle y rueda {cm(6)} siguiendo la dirección del vuelo, que ya va hacia la derecha: acaba {cm(pts[-1][1])} a la derecha.",
        f"<b>Resultado:</b> unos {m(math.hypot(*pts[-1]))} de golpe. Para dejarla en el centro de la calle, el jugador tendría que haber apuntado un poco a la izquierda."]
    S.append(KeepTogether([P('Ejemplo: Hierro 5 con fade y viento de fuerza 1 en contra', 'h3'),
                           dibujar_golpe(E2, ['amarillo', 'blanco', 'azul'], 'Hierro 5 · amarillo 10, blanco 9, azul 6 · fade · viento 1 en contra', 180, 1, curva=1),
                           P('La flecha naranja es la escuadra de la curva; la azul clara, la flecha de viento.', 'cap')]))
    E(numbered(pasos2))

    # ---------- rebote ----------
    A(P('Rebote y efecto vertical', 'h2'))
    A(P('El dado de rebote se multiplica por el terreno donde cae la bola, y después se aplica el efecto vertical:'))
    A(tabla([['Terreno donde cae', 'Rebote'], ['Calle o green', '×1'], ['Rough', '×½, redondeando hacia abajo'],
             ['Búnker', '×0: la bola se clava'], ['Agua o fuera de límites', 'La bola no rueda (penalización)']],
            [60 * mm, 80 * mm]))
    A(Spacer(1, 4))
    E(bullets(['<b>Backspin:</b> −3 al rebote (la bola no rueda hacia atrás, salvo con el rasgo Retroceso).',
               '<b>Topspin:</b> +2 al rebote.',
               'Algunos palos cambian el backspin (Efecto: −4, Retroceso: −5) o no lo permiten (Sin backspin).']))

    # ---------- golpe fallado y terreno ----------
    A(P('Fallo y golpe máximo', 'h2'))
    A(P('Cada dado lleva dos caras marcadas: <b>✗</b> en la cara más baja y <b>★</b> en la más alta. Si un dado repite valores, se marca solo una, '
        'así que cada marca sale 1 de cada 6 veces con cualquier dado. Solo cuenta el <b>dado de golpe</b>:'))
    E(bullets(['<b>Cara ✗: fallo.</b> El golpe sale mal, cada palo a su manera: el Drive hace slice, los híbridos tiran a la izquierda, '
               'los hierros largos salen topados y los wedges cogen tierra o salen calvos.',
               '<b>Cara ★: golpe máximo.</b> El golpe sale perfecto: los palos largos ganan distancia y los cortos, control.',
               'Cada ficha dice el fallo y el golpe máximo de su palo (tablas en el capítulo 5). Desde el búnker, el golpe pesado sustituye al fallo.']))
    A(P('Terreno desde el que se golpea', 'h2'))
    A(tabla([['Desde', 'Regla'],
             ['<b>Rough</b>', '−2 al dado de golpe.'],
             ['<b>Búnker de calle</b>', 'Solo hierros 5 a 9, wedges y palos con Sale de la arena. El dado de golpe baja un grado.'],
             ['<b>Búnker de green</b>', 'Solo wedges. El dado de golpe baja un grado.'],
             ['<b>Golpe pesado</b> (búnker)', 'Si el dado de golpe saca su cara 1 o 2, cuenta la mitad (redondeando hacia abajo) y la curva de cada '
                                              'tramo de vuelo aumenta 1 punto a la derecha. Sustituye al fallo del palo.'],
             ['<b>Agua o fuera de límites</b>', 'Un golpe de penalización y se repite desde el mismo sitio.']],
            [42 * mm, 128 * mm]))
    A(Spacer(1, 4))
    A(P('Como el Pitching wedge va siempre en la bolsa, siempre hay un palo válido para salir del búnker. '
        'La carta <b>Juego desde el rough</b> anula la penalización del rough y todas las restricciones del búnker.', 'small'))

    # ---------- 4. green ----------
    A(PageBreak())
    A(P('4. El green', 'h1'))
    A(P('Cuando la bola acaba en el green del tapete, se pasa al fieltro en la misma casilla (los dos tienen una cuadrícula de A a E y de 1 a 5). '
        'En el green <b>no se mide nada antes de tirar</b>: el ángulo y la fuerza se calculan a ojo.'))
    E(numbered(['<b>Leer el green:</b> mirar las fichas de caída.',
                '<b>Apuntar a ojo:</b> colocar el marcador de apunte compensando la caída.',
                '<b>Elegir un dado</b> de cualquier color: es la fuerza.',
                '<b>Tirar</b> y colocar la regla de putt (o la plantilla) saliendo de la bola hacia el marcador. La bola avanza lo que marca el dado, a 3 cm por punto.',
                '<b>Comprobar si entra</b> según los puntos que le quedaban al pasar por el hoyo.']))
    A(P('Caídas', 'h2'))
    A(tabla([['Dirección del putt', 'Qué se usa', 'Efecto'],
             ['Cuesta abajo (±30° a favor de la flecha)', 'Regla recta', 'El dado suma la fuerza de la caída'],
             ['Cuesta arriba (±30° contra la flecha)', 'Regla recta', 'El dado resta la fuerza'],
             ['De lado (el resto)', 'Plantilla de esa fuerza (suave, media o fuerte)', 'El dado no cambia; la bola curva hacia abajo']],
            [56 * mm, 52 * mm, 62 * mm]))
    A(Spacer(1, 4))
    A(P('Si la bola cruza una loma, en el punto de cruce se cambia de regla o plantilla y se sigue con el recorrido que le queda.'))
    A(P('Embocar', 'h2'))
    A(tabla([['Puntos que le quedaban al pasar por el hoyo', 'Resultado'], ['0–2', '<b>Entra</b>'],
             ['3–4', 'Toca el borde y se queda 1 punto por detrás del hoyo'], ['5 o más', 'Pasa por encima y recorre la distancia completa']],
            [80 * mm, 90 * mm]))
    A(Spacer(1, 4))
    E(bullets(['<b>Putt dado:</b> si la bola acaba a 1 punto (3 cm) o menos del hoyo, se emboca con un golpe más, sin tirar.',
               '<b>Putt suave:</b> declarado antes de tirar, el dado cuenta la mitad, redondeando hacia arriba.',
               '<b>Salirse del fieltro:</b> la bola se coloca en el borde por donde salió, sin penalización.']))

    # ---------- 5. palos ----------
    A(PageBreak())
    A(P('5. Los palos', 'h1'))
    A(P('La bolsa', 'h2'))
    A(P('Cada jugador lleva <b>4 palos</b> y el putter: el <b>Drive</b> y el <b>Pitching wedge</b>, que lleva todo el mundo y no tienen rasgos, '
        'y <b>2 palos del draft</b>, elegidos entre maderas, híbridos y hierros. Solo se puede golpear con los palos de la bolsa.'))
    A(P('Draft de palos', 'h2'))
    nd = sum(p['bolsa'] == 'draft' for p in PALOS['palos'])
    E(numbered([f'Al empezar la partida se ponen boca arriba las {nd} fichas de draft (una de cada palo).',
                '<b>Primera ronda:</b> cada jugador elige 1 palo. El orden se sortea.',
                '<b>Segunda ronda:</b> en orden inverso; quien eligió el último elige ahora el primero.',
                '<b>En cada hoyo</b>, después de ver el viento, cada jugador puede cambiar 1 de sus 2 palos por uno de la mesa.']))
    A(P('Cómo se lee una ficha', 'h2'))
    A(P('La ficha indica los dados permitidos en cada tramo, la distancia media, el <b>fallo</b> (cara ✗) y el <b>golpe máximo</b> (cara ★), '
        'los <b>rasgos</b> del palo (ventajas, inconvenientes y restricciones) y el <b>golpe especial</b> que desbloquea.'))
    G = PALOS['golpes']
    R = PALOS['rasgos']
    FAM = {f['id']: f['nombre'] for f in PALOS['familias']}
    rows = [['Palo', 'Dados (golpe · vuelo · rebote)', 'Distancia', 'Rasgos', 'Golpe especial']]
    for p in PALOS['palos']:
        if p['bolsa'] == 'fuera':
            continue
        dd = ' · '.join(nombres_dados(t['dados']) for t in p['tramos'])
        d = p['distancia']['m']
        rs = ', '.join(R[k]['nombre'] for k in p['rasgos']) or '—'
        tag = ' <font color="#1d6a3d">(fijo)</font>' if p['bolsa'] == 'fijo' else ''
        rows.append([f"<b>{p['nombre']}</b>{tag}", dd, f'{d[0]}–{d[1]} m', rs, G[p['golpe']]['nombre'] if p['golpe'] else '—'])
    A(tabla(rows, [24 * mm, 50 * mm, 23 * mm, 45 * mm, 28 * mm]))
    fuera = [p['nombre'] for p in PALOS['palos'] if p['bolsa'] == 'fuera']
    if fuera:
        A(P(f"Fuera del draft de momento: {', '.join(fuera)}.", 'small'))
    FA, MX = PALOS['fallos'], PALOS['maximos']
    NP = lambda campo, k: ', '.join(p['nombre'] for p in PALOS['palos'] if p[campo] == k and p['bolsa'] != 'fuera')
    A(P('Fallos (cara ✗)', 'h2'))
    rows = [['Fallo', 'Efecto', 'Palos']] + [[f"<b>{f['nombre']}</b>", f['efecto'], NP('fallo', k)] for k, f in FA.items()]
    A(tabla(rows, [28 * mm, 92 * mm, 50 * mm]))
    A(P('Golpes máximos (cara ★)', 'h2'))
    rows = [['Golpe máximo', 'Efecto', 'Palos']] + [[f"<b>{f['nombre']}</b>", f['efecto'], NP('maximo', k)] for k, f in MX.items()]
    A(tabla(rows, [28 * mm, 92 * mm, 50 * mm]))
    A(P('Las fichas completas de cada palo están en el capítulo 8.', 'small'))
    A(P('Golpes especiales', 'h2'))
    A(P('Cada palo del draft <b>desbloquea un golpe especial</b>, que se declara antes de tirar sin gastar carta. La carta de habilidad del mismo nombre '
        'permite hacer ese golpe con cualquier palo. Como mucho se hace un golpe especial por tiro.'))
    rows = [['Golpe', 'Efecto', 'Lo desbloquean']]
    for k, g in G.items():
        rows.append([f"<b>{g['nombre']}</b>", g['efecto'], ', '.join(p['nombre'] for p in PALOS['palos'] if p['golpe'] == k)])
    A(tabla(rows, [28 * mm, 92 * mm, 50 * mm]))
    A(Spacer(1, 4))
    S.append(caja([P('El Stinger es el golpe raso llevado al extremo: con una Madera 3, en lugar de 266 m de media hace 238 m, pero con viento 3 de lado '
                     'el golpe normal se desvía entre 46 y 86 m y el Stinger no se desvía nada. Si la bola cae al agua, rebota: '
                     'con un dado de rebote de 7, rueda 3 puntos (6 cm) y puede salir a la orilla.', 'box')], 'Ejemplo: cuándo compensa el Stinger'))
    A(P('Rasgos', 'h2'))
    TIPO = {'ventaja': 'Ventaja', 'inconveniente': 'Inconveniente', 'restriccion': 'Restricción'}
    TR = {'golpe': 'Golpe', 'vuelo': 'Vuelo', 'rebote': 'Rebote', 'alto': 'Tramos altos', 'palo': 'Palo'}
    rows = [['Rasgo', 'Tramo', 'Tipo', 'Regla']]
    for k, r in R.items():
        rows.append([f"<b>{r['nombre']}</b>", TR[r['tramo']], TIPO[r['tipo']], r['efecto']])
    A(tabla(rows, [36 * mm, 22 * mm, 27 * mm, 85 * mm]))
    A(P('Si una carta y un rasgo cambian lo mismo, manda la carta.', 'small'))

    # ---------- 6. cartas ----------
    A(PageBreak())
    A(P('6. Cartas de habilidad', 'h1'))
    A(P(f"Cada jugador tiene <b>2 cartas por hoyo</b>. El mazo tiene {CARTAS.get('total_cartas', 30)} cartas. "
        'Se pueden jugar en el tiro que se quiera, incluidas las dos en el mismo tiro, pero nunca dos cartas iguales en el mismo tiro.'))
    A(P('Draft de cartas', 'h2'))
    E(numbered(['Se revelan en la mesa tantas cartas como jugadores más 2.',
                '<b>Primera ronda:</b> cada jugador elige 1 carta. Empieza quien hizo peor resultado en el hoyo anterior (en el primer hoyo, se sortea).',
                'Se repone la mesa hasta tener otra vez jugadores + 2 cartas.',
                '<b>Segunda ronda:</b> en orden inverso.',
                'Las cartas que quedan en la mesa se descartan.']))
    MOM = [('preparacion', 'Preparación (antes de tirar)'), ('reaccion', 'Reacción (después de tirar, antes de mover)'),
           ('aterrizaje', 'Aterrizaje (al caer o al acabar de rodar)'), ('green', 'Green (minijuego de putt)')]
    for mid, mnom in MOM:
        cs = [c for c in CARTAS['cartas'] if c['momento'] == mid]
        if not cs:
            continue
        A(P(mnom, 'h3'))
        rows = [['Carta', 'Efecto', 'Copias']]
        for c in cs:
            rows.append([f"<b>{c['nombre']}</b>" + (' <font color="#1d6a3d">(golpe especial)</font>' if c.get('golpe_especial') else ''),
                         c['efecto'], str(c['copias'])])
        A(tabla(rows, [40 * mm, 112 * mm, 18 * mm]))

    # ---------- 7. referencia rápida ----------
    A(PageBreak())
    A(P('7. Referencia rápida', 'h1'))
    A(tabla([['Concepto', 'Regla'],
             ['Escala', '1 punto = 2 cm (recorrido) · 3 cm (green) · 7 m reales'],
             ['Orden de un tramo', 'Regla (dado) → escuadra (curva, solo tramos altos) → flecha de viento'],
             ['Dirección', 'Cada tramo sale en la dirección en que acabó el anterior'],
             ['Viento por tramo', 'Fuerza 1: 1 cm · 2: 2 cm · 3: 4 cm. Afecta a golpe y vuelo, no al rebote'],
             ['Curva por tramo alto', 'Draw/fade 2 cm · hook/slice 4 cm'],
             ['Rebote', 'Calle y green ×1 · rough ×½ · búnker ×0 · backspin −3 · topspin +2'],
             ['Fallo / máximo', 'Cara ✗ o ★ del dado de golpe: se aplica el fallo o el golpe máximo del palo (1 de cada 6 cada uno)'],
             ['Rough', '−2 al dado de golpe'],
             ['Búnker', 'Calle: hierros 5–9, wedges y Sale de la arena · green: solo wedges · golpe −1 grado · caras 1–2: golpe pesado (½)'],
             ['Agua / fuera', '+1 golpe y se repite desde el mismo sitio'],
             ['Bolsa', 'Drive + Pitching wedge + 2 palos de draft + putter'],
             ['Golpe especial', 'Uno por tiro: gratis con su palo, con carta con cualquier palo'],
             ['Green', 'Un dado a ojo · entra con 0–2 puntos de sobra · putt dado a 1 punto o menos']],
            [40 * mm, 130 * mm]))
    A(P('Pendiente de decidir', 'h2'))
    E(bullets(['Orden de juego dentro del hoyo (propuesta: primero quien está más lejos).',
               'Juego corto: el Pitching wedge hace 79 m como mínimo y cuesta parar la bola en el green desde menos de 50 m. '
               'Propuesta: golpe de aproximación con cualquier palo, tirando solo el dado de rebote.',
               'Qué hacer con Gap wedge, Sand wedge y Lob wedge, que ahora quedan fuera del draft.',
               'Escala del green (3 o 4 cm por punto) y si se recoge la bola después del tercer putt.']))
    # ---------- 8. fichas ----------
    A(PageBreak())
    A(P('8. Fichas de los palos', 'h1'))
    A(P('Las mismas fichas que se imprimen para jugar: los dados de cada tramo, la distancia, el fallo (cara ✗), el golpe máximo (cara ★), '
        'los rasgos y el golpe especial. También se pueden imprimir a tamaño de juego desde fichas.html.'))
    for f in fichas():
        A(f)
    doc.build(S)


if __name__ == '__main__':
    out = ROOT / 'manual.pdf'
    construir(out)
    print(out)
