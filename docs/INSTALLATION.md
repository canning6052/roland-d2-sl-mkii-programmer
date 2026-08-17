# Installation — v1.1.0

## Important
The master bulk file writes **Templates 08–30**. Back up those slots first if needed.

## D2 settings
Recommended:
- RX SysEx: ON
- Device ID display: 17
- Soft Thru: OFF
- Auto Channel: normally OFF for programming
- Sync Mode: REMOTE if using SL MkII Play/Stop with D2 internal tempo

## Bulk install with Edisyn
1. Open Edisyn's **Novation ReMOTE SL** editor.
2. Set the MIDI output to the interface port feeding the SL MkII.
3. Load
   `templates/production/v1.1.0/bulk/D2_Programmer_v1.1.0_08-30_bulk.syx`.
4. In the Bulk SysEx window choose **Write All Patches to Synth...**
5. Wait for the complete transfer.
6. Verify Templates 08–30 on the SL MkII.

## Individual install/recovery
Each template is also included separately under
`templates/production/v1.1.0/individual/`.

## v1.1 Wave Number verification
Templates 11–14 use the SL MkII's 0-16K / Roland double-DV mode for D2 Wave Number.
This was hardware-tested successfully across the full D2 range 0–253.
