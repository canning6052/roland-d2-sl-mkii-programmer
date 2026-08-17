# Roland D2 / Novation SL MkII Programmer

An open, hardware-tested programmer and workstation front panel for the
Roland D2 Groovebox using a Novation ReMOTE SL MkII.

The project keeps the Roland D2 as the sound engine, pattern sequencer and
performance box. The SL MkII provides a keyboard, deep synthesis controls,
mixer and effects controls, plus transport functions. No custom firmware is
required.

> [!IMPORTANT]
> This is an unofficial community project. It is not affiliated with or
> endorsed by Roland, Novation, Focusrite or Edisyn.

## Project status

| Area | Status |
| --- | --- |
| Templates 08-30, release v1.1.0 | Hardware-tested stable baseline |
| Native Wave Number 0-253 | Hardware-tested |
| Play and Stop transport | Hardware-tested |
| Template 31 Continue experiment | Binary-validated; awaiting hardware test |

The production baseline is never silently regenerated or overwritten. New
ideas are prototyped in Template 31, tested on the physical hardware, and only
then considered for a release.

## What is included

- 23 production templates covering Templates 08-30
- deep Patch Common, mixer, effects, WG/Pitch, TVF, TVA, LFO and modulation pages
- native Roland double-DV Wave Number selection over the full 0-253 range
- individual recovery files and a bulk installer
- readable mapping manifests
- reproducible build and validation tools
- an isolated Template 31 sequencer/transport experiment

See [the complete template map](docs/TEMPLATE_MAP.md).

## Quick installation

1. Back up SL MkII Templates 08-30 if they contain anything important.
2. Open Edisyn's **Novation ReMOTE SL** editor.
3. Load
   `templates/production/v1.1.0/bulk/D2_Programmer_v1.1.0_08-30_bulk.syx`.
4. Choose **Write All Patches to Synth...** and allow the full transfer to
   complete.
5. Verify Templates 08-30 on the hardware.

Full instructions: [Installation](docs/INSTALLATION.md).

## Required D2 settings

- RX SysEx: ON
- Device ID display: 17 (Roland SysEx device byte `10H`)
- Soft Thru: OFF
- Sync Mode: REMOTE for SL transport control
- Auto Channel: OFF for deep SysEx programming; ON when recording the SL
  keyboard into the currently selected D2 part

## Repository layout

```text
templates/production/   Hardware-tested release templates
templates/experiments/  Isolated, explicitly unverified tests
mappings/               Human-readable release manifests
tools/                  Builders and binary validators
tests/                  Automated regression tests
docs/                   Setup, format and testing documentation
```

## Validate everything

Only Python 3 is required:

```bash
python tools/validate_repository.py
python -m unittest discover -s tests -v
```

The same checks run automatically for every push and pull request.

## Development rules

1. Verify every D2 SysEx address, range and encoding against the official D2
   MIDI implementation.
2. Do not infer a range from a neighboring address.
3. Build from a hardware-proven SL MkII template.
4. Prototype in Template 31; keep Template 32 as reserve.
5. Add binary assertions before producing a `.syx` file.
6. Test one logical batch at a time on real hardware.
7. Promote only after a successful hardware report.

See [Contributing](CONTRIBUTING.md) and [Hardware testing](docs/TESTING.md).

## Primary references

- [Roland D2 Owner's Manual and MIDI implementation](https://cdn.roland.com/assets/media/pdf/D2_OM.pdf)
- [Edisyn](https://github.com/eclab/edisyn)
- [Edisyn Novation SL editor source](https://github.com/eclab/edisyn/blob/master/edisyn/synth/novationsl/NovationSL.java)

The Roland manuals are linked rather than redistributed.

## License

Project-authored code, documentation and template data are released under the
[MIT License](LICENSE). Product names and trademarks belong to their respective
owners.
