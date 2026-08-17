# Notes

This is an unofficial custom Roland D2 programmer template set for the Novation ReMOTE SL MkII.

## Hardware-proven status
All functional template sections from 08–30 were tested against the real hardware.
For v1.1 specifically, native Roland double-DV Wave Number control was confirmed to work through value 253.

## Remaining limitations
- MFX CTRL 1–11 remain raw controls because meanings/ranges depend on the selected MFX algorithm.
- Mixer Delay Send uses Step buttons because the SL MkII has only 24 main continuous controls.
- Rhythm MFX special RHY routing mode is not exposed by the binary ON/OFF toggle.

## Architecture
No custom firmware is involved.
The package consists entirely of Novation SL MkII template WRITE SysEx messages.
