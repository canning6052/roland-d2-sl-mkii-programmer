#!/usr/bin/env python3
"""Rebuild the isolated Template 31 MIDI Continue experiment."""

from __future__ import annotations

from pathlib import Path

from sl_template import (
    CONTROL_SIZE,
    clone_control,
    control_offset,
    control_record,
    set_destination,
    set_name,
    set_realtime_control,
    validate_template,
)


ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "templates/production/v1.1.0/individual/08_D2common.syx"
OUTPUT = ROOT / "templates/experiments/slot31/D2seq_Continue_slot31_test.syx"

FF_INDEX = 73
STOP_INDEX = 74
PLAY_INDEX = 75


def build_bytes(source: bytes) -> bytes:
    validate_template(source, expected_slot=8, expected_name="D2common")
    if control_record(source, STOP_INDEX)[8] != 0x0D:
        raise ValueError("source Stop record is not realtime")
    if control_record(source, STOP_INDEX)[14] != 0x53:
        raise ValueError("source Stop record is not Stop Clock")
    if control_record(source, PLAY_INDEX)[14] != 0x51:
        raise ValueError("source Play record is not Start Clock")

    data = bytearray(source)
    set_destination(data, 31)
    set_name(data, "D2seq")
    clone_control(data, STOP_INDEX, FF_INDEX)
    set_realtime_control(data, FF_INDEX, "Continue", 0x52)
    result = bytes(data)

    validate_template(result, expected_slot=31, expected_name="D2seq")
    if control_record(result, FF_INDEX)[14] != 0x52:
        raise AssertionError("Continue realtime byte was not written")
    if control_record(result, STOP_INDEX) != control_record(source, STOP_INDEX):
        raise AssertionError("proven Stop record changed")
    if control_record(result, PLAY_INDEX) != control_record(source, PLAY_INDEX):
        raise AssertionError("proven Play record changed")

    allowed = {
        12,
        *range(13, 47),
        *range(control_offset(FF_INDEX), control_offset(FF_INDEX) + CONTROL_SIZE),
    }
    changed = {
        index
        for index, (before, after) in enumerate(zip(source, result))
        if before != after
    }
    if not changed <= allowed:
        raise AssertionError("unexpected bytes changed outside destination, name or FF record")

    return result


def main() -> None:
    result = build_bytes(SOURCE.read_bytes())
    OUTPUT.write_bytes(result)
    print(f"Wrote {OUTPUT.relative_to(ROOT)} ({len(result)} bytes)")


if __name__ == "__main__":
    main()
