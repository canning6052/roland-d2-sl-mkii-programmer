# Novation SL MkII template binary format

This document records the subset of the format used and tested by this
project. Unknown bytes are preserved by cloning a real hardware template.

## Permanent WRITE message

A complete permanent template WRITE message is 4112 bytes.

```text
F0 00 20 29 02 03 7F 01 00 09 06 00 PATCHNUM
```

`PATCHNUM` is zero-based. Template data begins at offset `0x0D`, and the file
ends with:

```text
12 34 F7
```

Important full-file offsets:

| Offset | Meaning |
| ---: | --- |
| 12 | zero-based destination template |
| 13-46 | 34-byte ASCII template name |
| 48-60 | 13-byte ASCII manufacturer |
| 65 | template group size |
| 66 | template group position |

## Control records

Control records are 41 bytes, starting at `0x1A3`:

```python
record = 0x1A3 + control_index * 41
```

Main control indices:

| Indices | Hardware controls |
| --- | --- |
| 0-7 | encoders |
| 8-15 | pots |
| 16-23 | faders |
| 24-55 | buttons |
| 56-63 | drum pads |
| 72 | rewind |
| 73 | fast-forward |
| 74 | stop |
| 75 | play |
| 76 | record |
| 77 | loop |

Important record offsets:

| Offset | Meaning |
| ---: | --- |
| +0..+7 | control name |
| +8 | control type |
| +9..+12 | low/high values |
| +13 | button behavior |
| +14 | realtime command or pickup attribute |
| +15 | display format |
| +16..+17 | parameter MSB/LSB |
| +18 | ports |
| +19 | channel/device |
| +26 | SysEx DV type |
| +27 | embedded SysEx length |
| +28 | DV position |
| +29..+40 | embedded SysEx definition |

## Realtime transport

For a realtime transport button, type `0x0D` is used with these values at
record offset `+14`:

| Value | Command |
| ---: | --- |
| `0x51` | Start Clock (`FA`) |
| `0x52` | Continue Clock (`FB`) |
| `0x53` | Stop Clock (`FC`) |

## Roland one-byte control

Typical embedded definition:

```text
41 10 00 0B 12 02 00 TT AA 00
```

The SL generates the Roland checksum. `TT` selects Tone 1-4 (`10`, `12`,
`14`, `16`) and `AA` is the parameter address.

## Native double-DV Wave Number

The hardware-proven D2 Wave Number control uses:

- address `03`
- range 0-253
- SL display mode `0x09` (0-16K)
- Roland DV type `0x04`
- length 12
- DV position 11

Embedded definition:

```text
41 10 00 0B 12 02 00 TT 03 7F 7F
```

This works natively on the SL MkII and does not require a software translator.
