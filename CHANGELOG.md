# Changelog

## Unreleased

### Experimental
- Added a binary-validated Template 31 prototype mapping Fast-forward to MIDI
  Continue (`FB`). This is not part of the production bulk installer and is
  awaiting physical hardware confirmation.

## v1.1.0 — 2026-08-15

### Added
- Native Roland **Wave Number** control to WG Templates 11–14.
- Wave Number now uses the SL MkII's **0-16K encoder mode with Roland double-DV SysEx**.
- Hardware verification confirmed Wave Number works across the full D2 range **0–253**.

### WG layout changes
- Encoder 1: `WaveNum` (0–253)
- Pot 1: `Coarse` (moved from Encoder 1)
- Button 3: `WaveGrp` (Step mode 1→2→3)
- Button 1 remains `ToneOn`
- Button 2 remains `FXMOn`
- All other WG/Pitch controls remain unchanged.

### Unchanged
- Templates 08–10 and 15–30 are identical to v1.0.0.
- Templates 01–07 and 31–32 are not touched by the bulk installer.
