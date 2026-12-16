# Metcha Forma: Manual

[Español](MANUAL.es.md) · [Back to README](../README.md)

Metcha Forma is a dual digital wavetable oscillator for VCV Rack 2 (26 HP). Oscillator 1
and oscillator 2 read from wavetable banks, and a **combo mode** joins them into OUT 1.
Oscillator 2 is also on OUT 2. Around them are FM, tilt, chords, percussion, an echo, a
vocoder, a wavefolder, a logic pulse output and 64 presets.

## 1. Quick start

1. Patch a 1 V/oct CV into **PITCH 1** and **OUT 1** to your mixer.
2. Turn **SHAPE 1** to move through the 8 waves of the bank.
3. Press **WAVE BANK** and turn the encoder to choose another bank.
4. Press **COMBO MODE** and turn the encoder to hear how oscillator 2 changes OUT 1.
   Move **RATIO** to change oscillator 2's pitch.

Open `patches/Forma Basic.vcv` for a ready-made example.

## 2. The display and the encoder

The display has two lines of 8 characters:

- **Line 1** shows the last setting chosen with a **left** button (bank, MULTI, chord
  type, sync, pulse source, MOD A).
- **Line 2** shows the last setting chosen with a **right** button (combo, tilt or
  drive, echo, detune or decay).

A blinking block marks the line that the encoder changes. Turn the encoder to change
the value, and click it to enter or leave **preset mode** (red light above it).

## 3. Left buttons

| Button | Presses | Setting |
|---|---|---|
| WAVE BANK | 1st / 2nd | Bank of oscillator 1 (`1:Basic1`) / oscillator 2 (`2:FM1`) |
| SYNC + PULSE | 1st / 2nd | Sync mode / PULSE output source |
| MOD A | 1 | What the MOD A input does |
| MULTI | 1st / 2nd / 3rd | MULTI of osc 1 / MULTI of osc 2 / chord type |

**Banks** (18 families × 4 variants, all made by this plugin): Basic, Harm, Formt, PWM,
FM, Sync, Fold, Grain, Bits, Chip, Organ, Metal, Reso, Noise, Phase, Vox, Strng (bowed
string), LFO (shapes for modulation).

**MULTI** (1, 2, 4, 8): the oscillator plays 1, 2, 4 or 8 waves in a row in one cycle, so
the pitch drops by that factor and the timbre becomes a sequence of waves.

**Sync modes**: HardSync (reset both), SoftSync (halve the phases), Rev Sync (reverse
direction), HoldSync (play one cycle and wait), BumpSync (push the phases), 2=1 Sync (osc 1
resets osc 2), 1=2 Sync (osc 2 resets osc 1), Sync Off. The sync source is the SYNC jack,
or oscillator 1 when **INT. SYNC** is on.

**PULSE sources**: +o1 (osc 1 positive), EOC (end of cycle of osc 1, default), +o2, -o2,
OR, AND, XOR, gLcH (glitch bit).

**MOD A**: Phasemod (phase modulation of osc 2), Combo in (MOD A replaces osc 2 in the
combo), Shape in (MOD A scans the wavetable of osc 2), Vocoder (MOD A is the modulator,
OUT 1 the carrier).

## 4. Right buttons and MOD B

| Button | Setting | Range |
|---|---|---|
| COMBO MODE | How the oscillators are joined | osc1, ring, min, pong, inlv, and, xor, gLcH |
| TILT (CHORD DRIVE in chord mode) | Phase feedback of osc 1 / chord saturation | 0–99 |
| DELAY DEPTH | Echo amount (99 = infinite repeat) | 0–99 |
| CHORD DETUNE / PERC. DECAY | Detune of the chord voices / percussion decay | 0–99 |

Press a right button once to show its setting; press it **again** to switch **MOD B** on
or off for it. With MOD B on, the display shows the base value and the MOD B offset, for
example `ti:03-00`, and the MOD B knob and CV move the value up and down.

**Combo modes**: *osc1* (osc 1 alone), *ring* (multiply), *min* (the lower of the two),
*pong* (positive half of osc 1, negative half of osc 2), *inlv* (interleaved bits), *and*,
*xor* (bitwise on 16-bit values), *gLcH* (a latching bit pattern that also bumps the phases).

**Echo**: the delay time is the period of oscillator 2 (RATIO / TIME and PITCH 2 set it),
from a short comb up to 8 seconds in LFO mode, with a glide when it changes.

## 5. Toggle buttons

| Button | Light | Function |
|---|---|---|
| INT. SYNC | green | Oscillator 1 syncs oscillator 2 with the selected sync mode |
| CHORD MODE | cyan | Osc 1 becomes 8 voices playing the chord type; TILT becomes DRIVE |
| QUANT. | green | RATIO snaps to 16 ratios: 1/8, 3/16, 1/4, 5/16, 3/8, 1/2, 5/8, 3/4, 1, 5/4, 3/2, 2, 3, 4, 6, 8 |
| LFO | 1 / 2 | Steps through osc 2 LFO → osc 1 LFO → both → off (128 times lower) |
| PERC. MODE | green | OUT 1 goes through a decay envelope fired by SYNC / TRIG |

## 6. Preset mode

Click the encoder: the red light turns on and the display shows the preset slot. Turn
the encoder to choose one of 64 slots.

- **SAVE**: press, turn the encoder right to `Save?` yes, press again to store.
- **LOAD**: loads the slot.
- **MORPH**: MOD B fades from the panel (`PnL`) to the chosen preset (`PsT`).
- **STEP**: press repeatedly for mode (off, forward, reverse, forward/reverse, random,
  MOD B), first slot, last slot and clock divider. Each SYNC trigger then steps the presets.

Click the encoder again to go back. Presets are stored in the patch. Right-click →
*Reset presets to factory* restores the 19 factory presets (Init, GlassFM, RingBell,
PongBass, XorGrit, Chord7, MinPad, PercKick, SyncLead, Glitch, EchoComb, FoldSaw, TiltFb,
VoxTalk, ChipArp, LFOwob, Cello, StrChord, LFOramp).

## 7. Inputs and outputs

- CV inputs (RATIO, INT. FM, FOLD CV, SHAPE 1, SHAPE 2): 10 V = full knob range, scaled by
  the attenuator above each jack. MOD B CV: ±5 V = full range.
- FM 1 and MOD A: audio inputs, ±5 V. The PEAK light shows when they go over 5 V.
- PITCH 1 / PITCH 2: 1 V/oct; PITCH 2 follows PITCH 1 when nothing is patched.
- SYNC / TRIG: rising edge over about 0.3 V.
- FOLD input: wavefolder source, normalled to OUT 1.
- Outputs: OUT 1, OUT 2 and FOLD are ±6 V audio; PULSE is 0 / 5 V.

## 8. Lights

- Red light above the encoder: preset mode.
- PEAK / LFO 1 and PULSE / LFO 2: input peak and pulse output; in LFO mode they follow
  the LFOs.
- Toggle lights as listed above.

## 9. Panel

Right-click → **Panel**: **White** (default) or **Dark**.
