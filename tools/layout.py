"""Metcha (Shapeshifter) — panel vectorial sobre rejilla en mm, simétrico respecto
al centro. La foto solo sirvió de guía. Todas las medidas en mm."""
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

W, H = 132.08, 128.5
CX = W / 2
FONT = TTFont("/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf")
GS = FONT.getGlyphSet(); CMAP = FONT.getBestCmap(); HMTX = FONT["hmtx"]
CAPU = FONT["OS/2"].sCapHeight
CAP, CAP_S = 1.85, 1.3          # altura de mayúsculas: normal y pequeña
COND = 0.92                     # condensado horizontal único para todo el panel
TRACK = 0.04                    # espaciado extra entre letras (en alturas de mayúscula)
LINE = 2.45                     # distancia entre líneas de texto
BOX_H, BOX_PAD = 2.85, 0.55     # cajas de texto (rojas): alto y margen lateral

def sym(dx): return (CX - dx, CX + dx)

# ------------------------------------------------------------------ posiciones
COLS = [CX + 14.08 * (i - 3.5) for i in range(8)]
Y_TRIM, Y_J1, Y_J2 = 84.0, 101.0, 114.0
P = {}
P["INTFM_PARAM"], P["SHAPE2_PARAM"] = [(x, 49.5) for x in sym(33.2)]
P["COARSE_PARAM"] = (CX, 51.5)
(P["RATIO_PARAM"], P["FOLD_PARAM"]) = [(x, 67.8) for x in sym(47.4)]
(P["FINE_PARAM"], P["SHAPE1_PARAM"]) = [(x, 67.8) for x in sym(18.55)]
P["ENC_PARAM"], P["MODB_PARAM"] = [(x, 27.3) for x in sym(36.0)]
BY = [13.2, 22.3, 31.4, 40.5]
BX = [48.0, 50.2, 50.2, 48.0]
for i, (l, r) in enumerate(zip(["WAVEBANK", "SYNCPULSE", "MODA", "MULTI"], ["COMBO", "TILT", "DELAY", "PERCDECAY"])):
    P[l + "_PARAM"] = (CX - BX[i], BY[i]); P[r + "_PARAM"] = (CX + BX[i], BY[i])
P["INTSYNC_PARAM"], P["CHORD_PARAM"] = [(x, 50.9) for x in sym(19.05)]
P["INTSYNC_LIGHT"], P["CHORD_LIGHT"] = [(x, 44.7) for x in sym(19.05)]
P["QUANT_PARAM"], P["PERC_PARAM"] = [(x, 70.0) for x in sym(33.2)]
P["QUANT_LIGHT"], P["PERC_LIGHT"] = [(x, 63.8) for x in sym(33.2)]
P["LFO_PARAM"] = (CX - 5.2, 70.0)
P["LFO1_LIGHT"], P["LFO2_LIGHT"] = (CX + 1.0, 70.0), (CX + 5.6, 70.0)
P["RED_LIGHT"] = (P["ENC_PARAM"][0], 16.0)
P["PEAK_LIGHT"], P["PULSE_LIGHT"] = [(x, Y_J2) for x in sym(60.0)]
for i, n in enumerate(["RATIO", "INTFM", "FM1", "FOLDCV", "MODA", "SHAPE1", "SHAPE2", "MODB"]):
    P[n + "_ATT_PARAM"] = (COLS[i], Y_TRIM); P[n + "_INPUT"] = (COLS[i], Y_J1)
for i, n in enumerate(["PITCH1_INPUT", "PITCH2_INPUT", "SYNC_INPUT", "FOLD_INPUT", "OUT1_OUTPUT", "OUT2_OUTPUT", "PULSE_OUTPUT", "FOLD_OUTPUT"]):
    P[n] = (COLS[i], Y_J2)
LCD = (CX - 22.45, 13.8, CX + 22.45, 39.5)          # marco de la pantalla
SCREEN = (CX - 19.4, 17.8, CX + 19.4, 34.3)
R_KNOB, R_COARSE, R_BTN, R_JACK, R_TRIM, R_LED = 6.7, 9.3, 2.85, 3.8, 3.2, 1.45

# ------------------------------------------------------------------ texto
def width(s, cap=CAP):
    sc = cap / CAPU
    adv = sum(HMTX[CMAP[ord(c)]][0] for c in s)
    return (adv + TRACK * CAPU * (len(s) - 1)) * sc * COND

def text(s, x, top, col, anchor="middle", cap=CAP):
    sc = cap / CAPU; w = width(s, cap)
    x0 = {"middle": x - w / 2, "start": x, "end": x - w}[anchor]
    base = top + cap
    pen = SVGPathPen(GS); gx = 0
    for c in s:
        g = CMAP[ord(c)]
        GS[g].draw(TransformPen(pen, (sc * COND, 0, 0, -sc, x0 + gx * sc * COND, base)))
        gx += HMTX[g][0] + TRACK * CAPU
    sw = 0.09 if cap >= CAP else 0.06          # un poco de peso, igual en todo el panel
    return f'<path fill="{col}" stroke="{col}" stroke-width="{sw}" stroke-linejoin="round" d="{pen.getCommands()}"/>', (x0, x0 + w)

def stack(items, x, ycenter, anchor, C):
    """Bloque de líneas (texto o caja) centrado en vertical en ycenter."""
    hs = [BOX_H if k == "box" else CAP for k, _, _ in items]
    gaps = [LINE - CAP if (a != "box" and b != "box") else 0.5 for (a, _, _), (b, _, _) in zip(items, items[1:])]
    total = sum(hs) + sum(gaps); y = ycenter - total / 2; o = []
    for (kind, s, col), h, g in zip(items, hs, gaps + [0]):
        if kind == "box":
            w = width(s) + 2 * BOX_PAD
            bx = {"middle": x - w / 2, "start": x, "end": x - w}[anchor]
            o.append(f'<rect x="{bx:.3f}" y="{y:.3f}" width="{w:.3f}" height="{BOX_H}" rx="0.3" fill="{C["red"]}"/>')
            o.append(text(s, bx + w / 2, y + (BOX_H - CAP) / 2, C["boxtext"])[0])
        else:
            o.append(text(s, x, y, C[col], anchor)[0])
        y += h + g
    return o

# ------------------------------------------------------------------ serigrafía
def art(C):
    o = []
    T = lambda *a, **k: o.append(text(*a, **k)[0])
    ln = lambda x1, y1, x2, y2, w=0.45, col=None: o.append(
        f'<line x1="{x1:.3f}" y1="{y1:.3f}" x2="{x2:.3f}" y2="{y2:.3f}" stroke="{col or C["ink"]}" stroke-width="{w}"/>')
    def head(x, y, dx, dy, s=1.0, col=None):
        L_, W_ = 1.05 * s, 0.5 * s
        o.append(f'<path d="M{x:.3f},{y:.3f} L{x-dx*L_-dy*W_:.3f},{y-dy*L_+dx*W_:.3f} L{x-dx*L_+dy*W_:.3f},{y-dy*L_-dx*W_:.3f} Z" fill="{col or C["ink"]}"/>')
    def path(pts, w=0.28, col=None):
        o.append('<path d="M' + " L".join(f"{x:.3f},{y:.3f}" for x, y in pts) +
                 f'" fill="none" stroke="{col or C["ink"]}" stroke-width="{w}" stroke-linejoin="round"/>')

    # columnas de botones: corchetes y textos (espejo exacto)
    GAP = R_BTN + 1.05
    LEFT = [[("t", "WAVE", "ink"), ("t", "BANK", "ink"), ("box", "SAVE", "")],
            [("t", "SYNC", "ink"), ("t", "PULSE", "ink"), ("box", "STEP", "")],
            [("t", "MOD A", "ink"), ("box", "MORPH", "")],
            [("t", "MULTI", "ink"), ("box", "LOAD", "")]]
    RIGHT = [[("t", "COMBO", "ink"), ("t", "MODE", "ink")],
             [("t", "TILT", "ink"), ("t", "CHORD", "blue"), ("t", "DRIVE", "blue")],
             [("t", "DELAY", "gray"), ("t", "DEPTH", "gray")],
             [("t", "CHORD", "blue"), ("t", "DETUNE", "blue"), ("t", "PERC.", "ink"), ("t", "DECAY", "ink")]]
    for i in range(4):
        xl, y = P[["WAVEBANK", "SYNCPULSE", "MODA", "MULTI"][i] + "_PARAM"]
        xr, _ = P[["COMBO", "TILT", "DELAY", "PERCDECAY"][i] + "_PARAM"]
        o += stack(LEFT[i], xl - GAP, y, "end", C)
        o += stack(RIGHT[i], xr + GAP, y, "start", C)
    # CHORD TYPE bajo MULTI/LOAD, alineado igual
    xl, y = P["MULTI_PARAM"]
    T("CHORD", xl - GAP, y + 3.35, C["blue"], "end"); T("TYPE", xl - GAP, y + 3.35 + LINE, C["blue"], "end")
    # "+" de +PULSE
    xl, y = P["SYNCPULSE_PARAM"]
    pw = width("PULSE"); px_ = xl - GAP - pw - 1.0; py = y - (2 * CAP + (LINE - CAP) + 0.5 + BOX_H) / 2 + LINE + CAP / 2
    o.append(f'<path d="M{px_-0.55:.3f},{py:.3f} h1.1 M{px_:.3f},{py-0.55:.3f} v1.1" stroke="{C["gray"]}" stroke-width="0.26"/>')
    for side in (-1, 1):
        keys = ["WAVEBANK", "SYNCPULSE", "MODA", "MULTI"] if side < 0 else ["COMBO", "TILT", "DELAY", "PERCDECAY"]
        for a, b in zip(keys, keys[1:]):
            (x1, y1), (x2, y2) = P[a + "_PARAM"], P[b + "_PARAM"]
            L_ = ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** 0.5; ux, uy = (x2 - x1) / L_, (y2 - y1) / L_
            tr = R_BTN + 0.45
            ln(x1 + ux * tr, y1 + uy * tr, x2 - ux * tr, y2 - uy * tr)

    # PRESET MODE (sobre el encoder) -> MORPH (sobre MOD B)
    ex, _ = P["ENC_PARAM"]; mx, my = P["MODB_PARAM"]
    w = width("PRESET") + 2 * BOX_PAD; bh = 2 * CAP + 0.6 + 2 * 0.5
    by0 = 6.4
    o.append(f'<rect x="{ex-w/2:.3f}" y="{by0}" width="{w:.3f}" height="{bh:.3f}" rx="0.3" fill="{C["red"]}"/>')
    T("PRESET", ex, by0 + 0.5, C["boxtext"]); T("MODE", ex, by0 + 0.5 + CAP + 0.6, C["boxtext"])
    wm = width("MORPH") + 2 * BOX_PAD; mby = 13.8
    o.append(f'<rect x="{mx-wm/2:.3f}" y="{mby}" width="{wm:.3f}" height="{BOX_H}" rx="0.3" fill="{C["red"]}"/>')
    T("MORPH", mx, mby + (BOX_H - CAP) / 2, C["boxtext"])
    yl = by0 + bh / 2
    path([(ex + w / 2, yl), (mx, yl), (mx, mby - 1.0)], 0.22, C["line"]); head(mx, mby - 0.25, 0, 1, 0.7, C["line"])
    # PANEL <-> PRESET
    ya = 18.6
    T("PANEL", mx - 5.0, ya - CAP_S / 2, C["red"], "end", CAP_S); T("PRESET", mx + 5.0, ya - CAP_S / 2, C["red"], "start", CAP_S)
    o.append(f'<path d="M{mx-3.6:.3f},{ya+0.35:.3f} Q{mx:.3f},{ya-1.5:.3f} {mx+3.6:.3f},{ya+0.35:.3f}" fill="none" stroke="{C["ink"]}" stroke-width="0.28"/>')
    head(mx - 4.2, ya + 0.75, -0.85, 0.53, 0.7); head(mx + 4.2, ya + 0.75, 0.85, 0.53, 0.7)
    o.append(f'<path d="M{mx-0.45:.3f},{ya-0.7:.3f} h0.9 l-0.45,0.65 Z" fill="{C["ink"]}"/>')
    # MOD B: etiqueta y círculos - / +
    T("MOD B", mx, my + 8.4, C["ink"])
    for dx, plus in ((-6.5, False), (6.5, True)):
        cx, cy = mx + dx, my + 8.4 + CAP / 2 - 0.3
        o.append(f'<circle cx="{cx:.3f}" cy="{cy:.3f}" r="1.15" fill="{C["ink"]}"/>')
        o.append(f'<path d="M{cx-0.6:.3f},{cy:.3f} h1.2' + (f' M{cx:.3f},{cy-0.6:.3f} v1.2' if plus else '') +
                 f'" stroke="{C["inkinv"]}" stroke-width="0.3"/>')

    # knobs grandes
    for k, s in (("INTFM", "INT. FM"), ("SHAPE2", "SHAPE 2"), ("FINE", "FINE"), ("SHAPE1", "SHAPE 1"), ("FOLD", "FOLD")):
        x, y = P[k + "_PARAM"]; T(s, x, y + 7.3, C["ink"])
    x, y = P["RATIO_PARAM"]
    w1, w2, w3 = width("RATIO"), width(" / "), width("TIME"); x0 = x - (w1 + w2 + w3) / 2
    T("RATIO", x0, y + 7.3, C["ink"], "start"); T("/", x0 + w1 + w2 / 2, y + 7.3, C["ink"]); T("TIME", x0 + w1 + w2, y + 7.3, C["gray"], "start")
    x, y = P["COARSE_PARAM"]; T("COARSE", x, y + R_COARSE + 1.6, C["ink"])
    for a, b in (("INTFM", "RATIO"), ("COARSE", "FINE")):
        (x1, y1), (x2, y2) = P[a + "_PARAM"], P[b + "_PARAM"]; ln(x1, y1, x2, y2, 0.6)
    # botones pequeños
    for k, lines in (("INTSYNC", [("INT.", "ink"), ("SYNC", "ink")]), ("CHORD", [("CHORD", "blue"), ("MODE", "blue")]),
                     ("QUANT", [("QUANT.", "ink")]), ("PERC", [("PERC.", "ink"), ("MODE", "ink")]), ("LFO", [("LFO", "ink")])):
        x, y = P[k + "_PARAM"]
        for j, (s, col) in enumerate(lines): T(s, x, y + R_BTN + 0.75 + j * LINE, C[col])
    for k, s in (("LFO1", "1"), ("LFO2", "2")):
        x, y = P[k + "_LIGHT"]; T(s, x, y + R_LED + 0.9, C["ink"])
    # punteado RATIO -> QUANT
    xq, yq = P["QUANT_PARAM"]
    o.append(f'<line x1="{P["RATIO_PARAM"][0]+R_KNOB+0.9:.3f}" y1="{yq}" x2="{xq-R_BTN-0.6:.3f}" y2="{yq}" stroke="{C["ink"]}" stroke-width="0.45" stroke-dasharray="0.35 0.3"/>')

    # trimpots -> jacks
    for x in COLS: ln(x, Y_TRIM + R_TRIM + 0.4, x, Y_J1 - R_JACK - 0.4, 0.75)
    # etiquetas de jacks
    for x, s in zip(COLS, ["RATIO", "INT. FM", "FM 1", "FOLD CV", "MOD A", "SHAPE 1", "SHAPE 2", "MOD B"]):
        T(s, x, Y_J1 + 4.75, C["ink"])
    for x, s in zip(COLS[:4], ["PITCH 1", "PITCH 2", "SYNC/", "FOLD"]):
        T(s, x, Y_J2 + 4.75, C["ink"])
    T("TRIG", COLS[2], Y_J2 + 4.75 + LINE, C["ink"])
    # cajas de salida
    bw, by0, by1 = 10.4, Y_J2 - 4.75, Y_J2 + 7.55
    for i, s in zip(range(4, 8), ["OUT 1", "OUT 2", "PULSE", "FOLD"]):
        x = COLS[i]; red = i == 4
        o.append(f'<rect x="{x-bw/2:.3f}" y="{by0:.3f}" width="{bw}" height="{by1-by0:.3f}" rx="0.5" fill="{C["red"] if red else C["outbox"]}"/>')
        T(s, x, Y_J2 + 4.75, C["boxtext"] if red else C["outtext"])
    # LEDs PEAK / PULSE
    for k, a, b in (("PEAK", "PEAK", "LFO 1"), ("PULSE", "PULSE", "LFO 2")):
        x, y = P[k + "_LIGHT"]
        T(a, x, y + R_LED + 0.9, C["ink"], cap=CAP_S)
        wb = width(b, CAP_S); ws = width("/ ", CAP_S); x0 = x - (wb + ws) / 2
        T("/", x0 + ws / 2 - 0.15, y + R_LED + 0.9 + 1.95, C["gray"], cap=CAP_S); T(b, x0 + ws, y + R_LED + 0.9 + 1.95, C["ink"], "start", CAP_S)
    # flechas abajo
    jr = R_JACK + 0.55
    path([(COLS[0] + jr, Y_J2), (COLS[1] - jr - 0.9, Y_J2)]); head(COLS[1] - jr, Y_J2, 1, 0)
    bl = COLS[4] - bw / 2
    path([(bl, Y_J2), (COLS[3] + jr + 0.9, Y_J2)]); head(COLS[3] + jr, Y_J2, -1, 0)
    xm = (COLS[3] + COLS[4]) / 2 + 0.6; yb = Y_J2 - 1.6
    path([(bl, yb), (xm, yb), (xm, Y_J1), (COLS[4] - jr - 0.9, Y_J1)]); head(COLS[4] - jr, Y_J1, 1, 0)
    return o
