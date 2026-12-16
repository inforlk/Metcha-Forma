#!/usr/bin/env python3
"""Panel de Metcha FORMA (provisional): calco en capas + título con las letras Metcha
+ componentes. Genera out/MetchaForma.svg, out/components/*.svg y out/preview.svg"""
import json, math, os, sys
import metcha_letters as ML
from positions import SX
from layout import P, LCD, SCREEN
import layout

NAME = sys.argv[1] if len(sys.argv) > 1 else "FORMA"
W, H = 132.08, 128.5
LIGHT = os.environ.get("THEME") == "white"
if LIGHT:
    BG, WHITE = "#e9eaea", "#1a1b1e"      # WHITE = color de la serigrafía
    COL = {"redtext": "#ffffff", "white": WHITE, "outbox": WHITE, "red": "#8e1440", "blue": "#14699e", "gray": "#a2a6ab"}
    VC = {"ink": WHITE, "inkinv": BG, "red": "#8e1440", "boxtext": "#ffffff", "blue": "#14699e", "gray": "#a2a6ab",
          "outbox": "#1a1b1e", "outtext": "#ffffff", "line": "#8d9196"}
else:
    BG, WHITE = "#1d1f23", "#e8ecee"
    COL = {"redtext": WHITE, "white": WHITE, "outbox": WHITE, "red": "#a3173f", "blue": "#3d9fde", "gray": "#8b9096"}
    VC = {"ink": WHITE, "inkinv": BG, "red": "#a3173f", "boxtext": "#ffffff", "blue": "#3d9fde", "gray": "#8b9096",
          "outbox": "#e8ecee", "outtext": BG, "line": "#8b9096"}
OUT = os.environ.get("OUT", "out-white" if LIGHT else "out")
os.makedirs(OUT + "/components", exist_ok=True)
doc = ML.svg_doc
px = lambda v: v / SX

def panel():
    o = [f'<rect width="{W}" height="{H}" fill="{BG}"/>']
    o += layout.art(VC)
    # pantalla: marco negro con bisel
    x0, y0, x1, y1 = LCD
    o.append(f'<rect x="{x0:.2f}" y="{y0:.2f}" width="{x1-x0:.2f}" height="{y1-y0:.2f}" rx="0.6" fill="#08090a" stroke="#3a3d42" stroke-width="0.35"/>')
    # aros de los LEDs (la luz la pone Rack encima)
    for k, (x, y) in P.items():
        if "LIGHT" in k:
            o.append(f'<circle cx="{x:.3f}" cy="{y:.3f}" r="1.45" fill="#2a2c30" stroke="#55585d" stroke-width="0.2"/>')
    ML.out.clear()
    ML.text(NAME, W / 2, 7.6, 6.0, track=0.95, weight=1.4, fill=WHITE)
    return "".join(o + ML.out)

# ------------------------------------------------------------- componentes
def knob(gid, R, cap, capcol, skirt="#121315", ptr="#111", ring="#4a4d52"):
    c = R
    s = [f'<circle cx="{c}" cy="{c}" r="{R-0.1:.3f}" fill="{skirt}" stroke="{ring}" stroke-width="0.2"/>']
    for i in range(36):
        a = math.radians(i * 10)
        s.append(f'<line x1="{c+math.cos(a)*(cap+0.4):.3f}" y1="{c+math.sin(a)*(cap+0.4):.3f}" x2="{c+math.cos(a)*(R-0.35):.3f}" '
                 f'y2="{c+math.sin(a)*(R-0.35):.3f}" stroke="#26282c" stroke-width="0.3"/>')
    s.append(f'<defs><radialGradient id="{gid}" cx="0.42" cy="0.38" r="0.7"><stop offset="0" stop-color="{capcol}"/>'
             f'<stop offset="1" stop-color="{"#c9cdd0" if capcol=="#ffffff" else "#050506"}"/></radialGradient></defs>')
    s.append(f'<circle cx="{c}" cy="{c}" r="{cap:.3f}" fill="url(#{gid})"/>')
    s.append(f'<line x1="{c}" y1="{c-cap*0.15:.3f}" x2="{c}" y2="{c-cap*0.92:.3f}" stroke="{ptr}" stroke-width="{max(0.45,cap*0.13):.3f}" stroke-linecap="round"/>')
    return doc("".join(s), 2 * R, 2 * R)
def encoder(R):
    c = R; s = [f'<circle cx="{c}" cy="{c}" r="{R-0.1}" fill="#0e0f11" stroke="#4a4d52" stroke-width="0.2"/>']
    for i in range(60):
        a = math.radians(i * 6)
        s.append(f'<line x1="{c+math.cos(a)*(R-1.1):.3f}" y1="{c+math.sin(a)*(R-1.1):.3f}" x2="{c+math.cos(a)*(R-0.3):.3f}" y2="{c+math.sin(a)*(R-0.3):.3f}" stroke="#2c2e33" stroke-width="0.25"/>')
    s.append(f'<circle cx="{c}" cy="{c}" r="{R-1.3:.3f}" fill="#17181b"/>')
    s.append(f'<circle cx="{c}" cy="{c-(R-2.4):.3f}" r="0.55" fill="#f2f2f2"/>')   # punto indicador (gira)
    return doc("".join(s), 2 * R, 2 * R)
def jack(R=3.8):
    c = R
    hexp = " ".join(f"{c+R*math.cos(math.radians(30+60*i)):.3f},{c+R*math.sin(math.radians(30+60*i)):.3f}" for i in range(6))
    s = (f'<polygon points="{hexp}" fill="#b9bcbf"/>'
         f'<circle cx="{c}" cy="{c}" r="{R*0.82:.3f}" fill="#d9dcdf" stroke="#8d9094" stroke-width="0.25"/>'
         f'<circle cx="{c}" cy="{c}" r="{R*0.58:.3f}" fill="#6f6a60"/>'
         f'<circle cx="{c}" cy="{c}" r="{R*0.47:.3f}" fill="#050505"/>')
    return doc(s, 2 * R, 2 * R)
def button(R, col, pressed=False):
    c = R
    s = (f'<circle cx="{c}" cy="{c}" r="{R-0.05}" fill="#9a9ea3"/>'
         f'<circle cx="{c}" cy="{c}" r="{R*0.84:.3f}" fill="{col}" stroke="{"#c8cbce" if col=="#f4f5f6" else "#0d5e8f"}" stroke-width="0.25"/>')
    if pressed: s += f'<circle cx="{c}" cy="{c}" r="{R*0.84:.3f}" fill="#000" fill-opacity="0.25"/>'
    return doc(s, 2 * R, 2 * R)
DIM = {"knob": 6.7, "coarse": 9.3, "enc": 6.7, "modb": 7.1, "trim": 3.2, "jack": 3.8, "btn": 2.85}
comp = {
    "Knob.svg": knob("kw", DIM["knob"], 4.75, "#ffffff"),
    "KnobCoarse.svg": knob("kc", DIM["coarse"], 6.9, "#ffffff"),
    "KnobModB.svg": knob("km", DIM["modb"], 4.75, "#1a1b1e", ptr="#f2f2f2"),
    "Encoder.svg": encoder(DIM["enc"]),
    "Trim.svg": knob("kt", DIM["trim"], 2.75, "#1a1b1e", skirt="#0e0f11", ptr="#f2f2f2", ring="#5a5d62"),
    "Jack.svg": jack(DIM["jack"]),
    "Button_0.svg": button(DIM["btn"], "#f4f5f6"), "Button_1.svg": button(DIM["btn"], "#f4f5f6", True),
    "ButtonBlue_0.svg": button(DIM["btn"], "#1683c4"), "ButtonBlue_1.svg": button(DIM["btn"], "#1683c4", True),
}
for k, v in comp.items(): open(f"{OUT}/components/{k}", "w").write(v)
pan = panel()
open(f"{OUT}/MetchaForma.svg", "w").write(doc(pan, W, H))

# ------------------------------------------------------------- vista previa
def inner(s): return s.split(">", 2)[2].rsplit("</svg>", 1)[0]
def place(name, x, y, D, rot=0):
    return f'<g transform="translate({x-D/2:.3f},{y-D/2:.3f}) rotate({rot},{D/2},{D/2})">{inner(comp[name])}</g>'
LEDC = {"RED": "#ff2a2a", "INTSYNC": "#5dff8a", "CHORD": "#38c8ff", "QUANT": "#5dff8a", "LFO1": "#5dff8a", "LFO2": "#5dff8a",
        "PERC": "#5dff8a", "PEAK": "#ffe94a", "PULSE": "#ffe94a"}
# mandos, luces y pantalla como en patches/Forma Demo.vcv (valor, mínimo, máximo)
KNOBS = {"COARSE_PARAM": (-2, -4, 4), "FINE_PARAM": (0, -1, 1), "INTFM_PARAM": (0, 0, 1), "RATIO_PARAM": (0.5, 0, 1),
         "SHAPE1_PARAM": (1, 0, 1), "SHAPE2_PARAM": (0.5, 0, 1), "FOLD_PARAM": (0.383, 0, 1), "MODB_PARAM": (0, -1, 1)}
ATTS = {"SHAPE1": 0, "SHAPE2": 0, "MODB": 0}
LIT = {"QUANT", "PEAK", "PULSE"}
LCD_TEXT = ("1:Basic3", "cmb:pong")
ang = lambda v, lo, hi: -135 + 270 * (v - lo) / (hi - lo)
import font5x7
pv = [pan]
# pantalla LCD: azul claro con puntos blancos, como el módulo
sx0, sy0, sx1, sy1 = SCREEN
sw, sh = sx1 - sx0, sy1 - sy0
pv.append(f'<defs><radialGradient id="lcdg" cx="50%" cy="50%" r="65%"><stop offset="0.2" stop-color="#8ab6f8"/>'
          f'<stop offset="1" stop-color="#6692ea"/></radialGradient></defs>'
          f'<rect x="{sx0:.2f}" y="{sy0:.2f}" width="{sw:.2f}" height="{sh:.2f}" fill="url(#lcdg)"/>')
pitch = min(sw * 0.92 / 47, sh * 0.86 / 16); dot = pitch * 0.84
x0, y0 = sx0 + (sw - 47 * pitch) / 2, sy0 + (sh - 15.5 * pitch) / 2
for r, line in enumerate(LCD_TEXT):
    for ci, ch in enumerate(line.ljust(8)[:8]):
        rows = font5x7.G[ch]
        for y in range(7):
            for x in range(5):
                on = rows[y][x] == "#"
                pv.append(f'<rect x="{x0+(ci*6+x)*pitch:.3f}" y="{y0+(r*8.5+y)*pitch:.3f}" width="{dot:.3f}" height="{dot:.3f}" '
                          f'fill="#ffffff" fill-opacity="{1 if on else 0.11}"/>')
for k, (x, y) in P.items():
    n = k.split("_")[0]
    if "LIGHT" in k:
        on = n in LIT
        pv.append(f'<circle cx="{x}" cy="{y}" r="1.45" fill="#2a2c30" stroke="#55585d" stroke-width="0.2"/>'
                  f'<circle cx="{x}" cy="{y}" r="1.15" fill="{LEDC[n]}" fill-opacity="{1 if on else 0.18}"/>')
    elif k.endswith(("_INPUT", "_OUTPUT")): pv.append(place("Jack.svg", x, y, 2 * DIM["jack"]))
    elif "ATT" in k: pv.append(place("Trim.svg", x, y, 2 * DIM["trim"], ang(ATTS.get(n, 1), 0, 1)))
    elif k == "COARSE_PARAM": pv.append(place("KnobCoarse.svg", x, y, 2 * DIM["coarse"], ang(*KNOBS[k])))
    elif k == "ENC_PARAM": pv.append(place("Encoder.svg", x, y, 2 * DIM["enc"]))
    elif k == "MODB_PARAM": pv.append(place("KnobModB.svg", x, y, 2 * DIM["modb"], ang(*KNOBS[k])))
    elif k in KNOBS: pv.append(place("Knob.svg", x, y, 2 * DIM["knob"], ang(*KNOBS[k])))
    else: pv.append(place("ButtonBlue_0.svg" if n == "CHORD" else "Button_0.svg", x, y, 2 * DIM["btn"]))
open(f"{OUT}/preview.svg", "w").write(doc("".join(pv), W, H))
print("ok")
