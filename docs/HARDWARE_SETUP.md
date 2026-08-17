# Hardware setup

## Devices

- Roland D2 Groovebox
- Novation ReMOTE SL MkII 49
- Nektar MIDIFLEX 4
- Linux computer for routing and Edisyn

## Proven physical wiring

- SL MkII MIDI OUT 1 -> MIDIFLEX port 1 input
- D2 MIDI OUT -> MIDIFLEX port 2 input
- MIDIFLEX port 3 output -> SL MkII MIDI IN
- MIDIFLEX port 4 output -> D2 MIDI IN

There is no direct SL-to-D2 MIDI cable in this layout.

## Linux MIDI route

Discover the current ALSA client number after every reboot:

```bash
aconnect -l
aseqdump -l
amidi -l
```

One known enumeration was:

- `16:0` SL -> computer
- `16:1` D2 -> computer
- `16:2` computer -> SL
- `16:3` computer -> D2

The corresponding SL-to-D2 route was:

```bash
aconnect 16:0 16:3
```

Do not hard-code client 16; ALSA client numbers can change.

## RawMIDI exclusivity

Linux RawMIDI devices are exclusive. Edisyn can conflict with an active ALSA
sequencer connection when both try to open the same physical input. Close or
reroute unnecessary MIDI clients while transferring templates.

## D2 settings

- RX SysEx: ON
- Device ID display: 17
- Soft Thru: OFF
- Sync Mode: REMOTE
- Auto Channel: normally OFF for programming

Turn Auto Channel ON when recording the SL keyboard into the D2. In this mode,
the currently selected D2 part becomes the recording part regardless of the
SL's transmit channel. Return it to OFF for the production SysEx programmer.

## SL MkII settings

- Advanced Mode
- Automap off
- Memory Protect off while writing
- Common MIDI1 / channel 1
- Program and keyboard MIDI1 / channel 1
- Keyboard zones off
- Transport mode: TEMPLATE
