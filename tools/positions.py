# Posiciones medidas en la foto (860x839 px). Panel 26HP: 132.08 x 128.5 mm
SX, SY = 860 / 132.08, 839 / 128.5
def mm(x, y): return (round(x / SX, 2), round(y / SY, 2))
COLX = [109.5 + 91.7 * i for i in range(8)]
PX = {
  # knobs grandes (blancos con faldón negro)
  "INTFM_PARAM": (212.9, 323), "COARSE_PARAM": (430.0, 336), "SHAPE2_PARAM": (645.3, 323),
  "RATIO_PARAM": (119.8, 442.5), "FINE_PARAM": (306.8, 442.5), "SHAPE1_PARAM": (548.3, 442.5), "FOLD_PARAM": (736.9, 442.5),
  "ENC_PARAM": (195.0, 175.0), "MODB_PARAM": (664.0, 182.0),
  # botones
  "WAVEBANK_PARAM": (117, 86), "SYNCPULSE_PARAM": (103, 146), "MODA_PARAM": (102.5, 205), "MULTI_PARAM": (116, 264),
  "COMBO_PARAM": (744, 86), "TILT_PARAM": (759, 146), "DELAY_PARAM": (759, 204), "PERCDECAY_PARAM": (746, 264),
  "INTSYNC_PARAM": (306.1, 332.3), "CHORD_PARAM": (554, 332), "QUANT_PARAM": (214.3, 456.9),
  "LFO_PARAM": (396.3, 456.5), "PERC_PARAM": (645.2, 457.0),
  # luces
  "RED_LIGHT": (196, 104), "INTSYNC_LIGHT": (306, 292), "CHORD_LIGHT": (554, 292), "QUANT_LIGHT": (214.2, 416.4),
  "LFO1_LIGHT": (435.9, 455.7), "LFO2_LIGHT": (468.8, 455.7), "PERC_LIGHT": (644.4, 416.5),
  "PEAK_LIGHT": (39, 742), "PULSE_LIGHT": (820.5, 743),
}
for i, n in enumerate(["RATIO", "INTFM", "FM1", "FOLDCV", "MODA", "SHAPE1", "SHAPE2", "MODB"]):
    PX[n + "_ATT_PARAM"] = (COLX[i], 547)
    PX[n + "_INPUT"] = (COLX[i], 659)
for i, n in enumerate(["PITCH1_INPUT", "PITCH2_INPUT", "SYNC_INPUT", "FOLD_INPUT", "OUT1_OUTPUT", "OUT2_OUTPUT", "PULSE_OUTPUT", "FOLD_OUTPUT"]):
    PX[n] = (COLX[i], 744)
P = {k: mm(*v) for k, v in PX.items()}
KNOB_R, BIGKNOB_R, ENC_R, TRIM_R, JACK_R, BTN_R, LED_R = 46, 46, 43, 20, 22, 18, 9.5
