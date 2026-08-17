# Template map — v1.1.0

The package occupies **Novation SL MkII Templates 08–30**. Templates 01–07 and 31–32 are not touched.

## 08 — D2common
Patch Common controls: Bend Up/Down, Portamento, Stretch Tune, Structure/Boost, Solo, Legato, Velocity Range and related common parameters.

## 09 — D2mix
Eight-part mixer for Parts 1–7 plus Rhythm:
- Encoders: Reverb Send
- Pots: Pan
- Faders: Level
- Buttons 1–8: MFX ON/OFF
- Buttons 9–16: Delay Send in Step mode

## 10 — D2fx
MFX / Delay / Reverb control:
- Encoders: MFX Type + CTRL 1–7
- Pots: CTRL 8–11, MFX sends, Delay Type, Reverb Type
- Faders: Delay and Reverb parameters
- Buttons 1–3: global MFX / Delay / Reverb ON/OFF

## 11–14 — WG / Pitch, v1.1

| Slot | Template | Tone |
|---:|---|---:|
| 11 | D2t1wg | 1 |
| 12 | D2t2wg | 2 |
| 13 | D2t3wg | 3 |
| 14 | D2t4wg | 4 |

### Encoders
1. **WaveNum** — 0–253, native Roland double-DV
2. Fine
3. RndPitch
4. PitchKF
5. EnvDepth
6. EnvVSens
7. EnvVT1
8. EnvVT4

### Pots
1. **Coarse** — moved here in v1.1
2. WaveGain
3. FXMColor
4. FXMDepth
5. EnvTimeK
6. PitchL1
7. PitchL2
8. VelXFade

### Faders
Pitch Envelope T1–T4 and L1–L4.

### Buttons
1. ToneOn
2. FXMOn
3. **WaveGrp** — Step mode 1→2→3

The Wave Number control is now fully native on the SL MkII; no Helix/Python translation is required.

## 15–18 — TVF
Four tone-specific TVF pages with cutoff, resonance, filter type, keyboard follow, filter envelope, velocity response and LFO filter depths.

## 19–22 — TVA
Four tone-specific TVA pages with level, bias, amp envelope, pan and LFO amp/pan depths.

## 23–26 — LFO
Four tone-specific LFO pages:
- Encoders: LFO1
- Pots: LFO2
- Faders: LFO1/LFO2 destination depths for Pitch, Filter, Amp and Pan

## 27–30 — MOD
Four tone-specific controller-matrix pages:
- Encoders: Modulation destination/depth pairs
- Pots: Pitch Bend destination/depth pairs
- Faders: Aftertouch destination/depth pairs

## Transport
Working Play and Stop controls are retained throughout the set.
