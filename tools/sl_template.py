"""Small, dependency-free helpers for Novation SL MkII WRITE templates."""

from __future__ import annotations

from pathlib import Path


MESSAGE_SIZE = 4112
HEADER_PREFIX = bytes.fromhex("F0 00 20 29 02 03 7F 01 00 09 06 00")
FOOTER = bytes.fromhex("12 34 F7")
NAME_OFFSET = 13
NAME_SIZE = 34
MANUFACTURER_OFFSET = 48
MANUFACTURER_SIZE = 13
CONTROL_BASE = 0x1A3
CONTROL_SIZE = 41


class ValidationError(ValueError):
    """Raised when a template violates a known structural invariant."""


def padded_ascii(text: str, width: int) -> bytes:
    encoded = text.encode("ascii")
    if len(encoded) > width:
        raise ValueError(f"{text!r} exceeds {width} ASCII bytes")
    return encoded.ljust(width, b" ")


def control_offset(index: int) -> int:
    if not 0 <= index <= 89:
        raise ValueError(f"control index out of range: {index}")
    return CONTROL_BASE + index * CONTROL_SIZE


def read_name(data: bytes) -> str:
    return data[NAME_OFFSET : NAME_OFFSET + NAME_SIZE].decode("ascii").rstrip()


def destination_slot(data: bytes) -> int:
    return data[12] + 1


def control_record(data: bytes, index: int) -> bytes:
    offset = control_offset(index)
    return data[offset : offset + CONTROL_SIZE]


def validate_template(
    data: bytes,
    *,
    expected_slot: int | None = None,
    expected_name: str | None = None,
) -> None:
    errors: list[str] = []

    if len(data) != MESSAGE_SIZE:
        errors.append(f"size is {len(data)}, expected {MESSAGE_SIZE}")
    if len(data) >= len(HEADER_PREFIX) and data[:12] != HEADER_PREFIX:
        errors.append("WRITE header prefix does not match")
    if len(data) >= 13 and not 0 <= data[12] <= 31:
        errors.append(f"destination byte is outside 0..31: {data[12]}")
    if len(data) >= 3 and data[-3:] != FOOTER:
        errors.append("footer is not 12 34 F7")

    if len(data) == MESSAGE_SIZE:
        payload = data[1:-1]
        if any(value > 0x7F for value in payload):
            errors.append("payload contains a non-7-bit MIDI data byte")
        try:
            name = read_name(data)
            data[MANUFACTURER_OFFSET : MANUFACTURER_OFFSET + MANUFACTURER_SIZE].decode("ascii")
        except UnicodeDecodeError:
            errors.append("name or manufacturer is not ASCII")
            name = ""

        if expected_slot is not None and destination_slot(data) != expected_slot:
            errors.append(
                f"destination is Template {destination_slot(data)}, expected {expected_slot}"
            )
        if expected_name is not None and name != expected_name:
            errors.append(f"name is {name!r}, expected {expected_name!r}")

    if errors:
        raise ValidationError("; ".join(errors))


def validate_file(
    path: Path,
    *,
    expected_slot: int | None = None,
    expected_name: str | None = None,
) -> bytes:
    data = path.read_bytes()
    validate_template(data, expected_slot=expected_slot, expected_name=expected_name)
    return data


def set_destination(data: bytearray, slot: int) -> None:
    if not 1 <= slot <= 32:
        raise ValueError("slot must be in 1..32")
    data[12] = slot - 1


def set_name(data: bytearray, name: str) -> None:
    data[NAME_OFFSET : NAME_OFFSET + NAME_SIZE] = padded_ascii(name, NAME_SIZE)


def clone_control(data: bytearray, source_index: int, destination_index: int) -> None:
    source = control_offset(source_index)
    destination = control_offset(destination_index)
    data[destination : destination + CONTROL_SIZE] = data[source : source + CONTROL_SIZE]


def set_realtime_control(data: bytearray, index: int, name: str, value: int) -> None:
    if value not in (0x51, 0x52, 0x53, 0x54, 0x55):
        raise ValueError(f"unsupported Novation realtime value: 0x{value:02X}")
    offset = control_offset(index)
    data[offset : offset + 8] = padded_ascii(name, 8)
    data[offset + 8] = 0x0D
    data[offset + 14] = value
