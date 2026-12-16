# Metcha Forma: Manual

[English](MANUAL.md) · [Volver al README](../README.md)

Metcha Forma es un oscilador digital doble de wavetables para VCV Rack 2 (26 HP). El
oscilador 1 y el oscilador 2 leen bancos de wavetables, y un **modo combo** los une en
OUT 1. El oscilador 2 sale también por OUT 2. Alrededor hay FM, inclinación (tilt),
acordes, percusión, eco, vocoder, plegador, una salida de pulsos lógicos y 64 presets.

## 1. Primeros pasos

1. Conecta un CV de 1 V/oct a **PITCH 1** y **OUT 1** a tu mezclador.
2. Gira **SHAPE 1** para recorrer las 8 ondas del banco.
3. Pulsa **WAVE BANK** y gira el encoder para elegir otro banco.
4. Pulsa **COMBO MODE** y gira el encoder para oír cómo el oscilador 2 cambia OUT 1.
   Mueve **RATIO** para cambiar la afinación del oscilador 2.

Abre `patches/Forma Basic.vcv` para tener un ejemplo listo.

## 2. Pantalla y encoder

La pantalla tiene dos líneas de 8 caracteres:

- **Línea 1**: el último ajuste elegido con un botón de la **izquierda** (banco, MULTI,
  tipo de acorde, sync, fuente de pulso, MOD A).
- **Línea 2**: el último ajuste elegido con un botón de la **derecha** (combo, tilt o
  drive, eco, detune o decay).

Un bloque parpadeante marca la línea que cambia el encoder. Gira el encoder para cambiar
el valor y púlsalo para entrar o salir del **modo preset** (luz roja encima).

## 3. Botones de la izquierda

| Botón | Pulsación | Ajuste |
|---|---|---|
| WAVE BANK | 1ª / 2ª | Banco del oscilador 1 (`1:Basic1`) / del oscilador 2 (`2:FM1`) |
| SYNC + PULSE | 1ª / 2ª | Modo de sync / fuente de la salida PULSE |
| MOD A | 1 | Qué hace la entrada MOD A |
| MULTI | 1ª / 2ª / 3ª | MULTI del osc 1 / MULTI del osc 2 / tipo de acorde |

**Bancos** (18 familias × 4 variantes, todas hechas por este plugin): Basic, Harm,
Formt, PWM, FM, Sync, Fold, Grain, Bits, Chip, Organ, Metal, Reso, Noise, Phase, Vox,
Strng (cuerda frotada), LFO (formas para modulación).

**MULTI** (1, 2, 4, 8): el oscilador encadena 1, 2, 4 u 8 ondas en un ciclo, así que el
tono baja ese número de veces y el timbre se vuelve una secuencia de ondas.

**Modos de sync**: HardSync (reinicia los dos), SoftSync (divide las fases a la mitad),
Rev Sync (invierte el sentido), HoldSync (toca un ciclo y espera), BumpSync (empuja las
fases), 2=1 Sync (el osc 1 reinicia al osc 2), 1=2 Sync (el osc 2 reinicia al osc 1),
Sync Off. La fuente es el jack SYNC, o el oscilador 1 si **INT. SYNC** está encendido.

**Fuentes de PULSE**: +o1 (osc 1 positivo), EOC (fin de ciclo del osc 1, por defecto),
+o2, -o2, OR, AND, XOR, gLcH (bit de glitch).

**MOD A**: Phasemod (modulación de fase del osc 2), Combo in (MOD A sustituye al osc 2 en
el combo), Shape in (MOD A recorre la wavetable del osc 2), Vocoder (MOD A modula, OUT 1
es la portadora).

## 4. Botones de la derecha y MOD B

| Botón | Ajuste | Rango |
|---|---|---|
| COMBO MODE | Cómo se unen los osciladores | osc1, ring, min, pong, inlv, and, xor, gLcH |
| TILT (CHORD DRIVE con acordes) | Realimentación de fase del osc 1 / saturación del acorde | 0–99 |
| DELAY DEPTH | Cantidad de eco (99 = repetición infinita) | 0–99 |
| CHORD DETUNE / PERC. DECAY | Desafinación de las voces / caída de la percusión | 0–99 |

Pulsa un botón de la derecha una vez para ver su ajuste; púlsalo **otra vez** para
activar o quitar **MOD B** en él. Con MOD B activo la pantalla muestra el valor base y el
desplazamiento de MOD B, por ejemplo `ti:03-00`, y el knob y el CV de MOD B lo suben y bajan.

**Modos combo**: *osc1* (solo el osc 1), *ring* (multiplicación), *min* (el menor de los
dos), *pong* (mitad positiva del osc 1, negativa del osc 2), *inlv* (bits intercalados),
*and*, *xor* (operaciones de bits en 16 bits), *gLcH* (un patrón de bits que además empuja
las fases).

**Eco**: el tiempo es el periodo del oscilador 2 (lo fijan RATIO / TIME y PITCH 2), desde
un comb corto hasta 8 segundos en modo LFO, con deslizamiento al cambiar.

## 5. Botones de conmutación

| Botón | Luz | Función |
|---|---|---|
| INT. SYNC | verde | El osc 1 sincroniza al osc 2 con el modo de sync elegido |
| CHORD MODE | cian | El osc 1 pasa a 8 voces con el tipo de acorde; TILT pasa a DRIVE |
| QUANT. | verde | RATIO salta entre 16 razones: 1/8, 3/16, 1/4, 5/16, 3/8, 1/2, 5/8, 3/4, 1, 5/4, 3/2, 2, 3, 4, 6, 8 |
| LFO | 1 / 2 | Va pasando: LFO en osc 2 → en osc 1 → en los dos → apagado (128 veces más lento) |
| PERC. MODE | verde | OUT 1 pasa por una envolvente de caída disparada por SYNC / TRIG |

## 6. Modo preset

Pulsa el encoder: se enciende la luz roja y la pantalla muestra la posición del preset.
Gira el encoder para elegir una de las 64.

- **SAVE**: pulsa, gira el encoder a la derecha hasta `Save?` sí y pulsa otra vez para guardar.
- **LOAD**: carga la posición.
- **MORPH**: MOD B pasa del panel (`PnL`) al preset elegido (`PsT`).
- **STEP**: pulsa varias veces para modo (apagado, adelante, atrás, ida y vuelta,
  aleatorio, MOD B), primera posición, última y divisor. Cada disparo en SYNC avanza preset.

Pulsa el encoder otra vez para volver. Los presets se guardan en el patch. Clic derecho →
*Reset presets to factory* recupera los 19 presets de fábrica (Init, GlassFM, RingBell,
PongBass, XorGrit, Chord7, MinPad, PercKick, SyncLead, Glitch, EchoComb, FoldSaw, TiltFb,
VoxTalk, ChipArp, LFOwob, Cello, StrChord, LFOramp).

## 7. Entradas y salidas

- Entradas de CV (RATIO, INT. FM, FOLD CV, SHAPE 1, SHAPE 2): 10 V = recorrido completo
  del knob, escalado por el atenuador de encima de cada jack. MOD B: ±5 V = recorrido completo.
- FM 1 y MOD A: entradas de audio de ±5 V. La luz PEAK avisa cuando pasan de 5 V.
- PITCH 1 / PITCH 2: 1 V/oct; PITCH 2 sigue a PITCH 1 si no está conectada.
- SYNC / TRIG: flanco de subida por encima de unos 0,3 V.
- Entrada FOLD: fuente del plegador, normalizada a OUT 1.
- Salidas: OUT 1, OUT 2 y FOLD son audio de ±6 V; PULSE es 0 / 5 V.

## 8. Luces

- Luz roja sobre el encoder: modo preset.
- PEAK / LFO 1 y PULSE / LFO 2: pico de entrada y salida de pulsos; en modo LFO siguen a los LFO.
- Luces de los botones de conmutación, como arriba.

## 9. Panel

Clic derecho → **Panel**: **White** (blanco, por defecto) o **Dark** (negro).
