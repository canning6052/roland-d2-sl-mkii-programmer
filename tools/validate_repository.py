#!/usr/bin/env python3
"""Validate the protected production release and current experiments."""

from __future__ import annotations

import csv
import hashlib
from pathlib import Path

from build_continue_test import build_bytes
from sl_template import control_record, validate_template


ROOT = Path(__file__).resolve().parents[1]
PRODUCTION = ROOT / "templates/production/v1.1.0"
MANIFEST = ROOT / "mappings/v1.1.0-template-manifest.csv"
EXPERIMENT = ROOT / "templates/experiments/slot31/D2seq_Continue_slot31_test.syx"


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def read_release_hashes(production: Path = PRODUCTION) -> dict[str, str]:
    result: dict[str, str] = {}
    for line in (production / "SHA256SUMS.txt").read_text(encoding="ascii").splitlines():
        if not line.strip():
            continue
        digest, relative = line.split(maxsplit=1)
        result[relative.strip()] = digest
    return result


def validate_repository(root: Path = ROOT) -> dict[str, int]:
    production = root / PRODUCTION.relative_to(ROOT)
    manifest = root / MANIFEST.relative_to(ROOT)
    with manifest.open(encoding="utf-8", newline="") as stream:
        rows = list(csv.DictReader(stream))
    release_hashes = read_release_hashes(production)
    individual_messages: list[bytes] = []

    if len(rows) != 23:
        raise AssertionError(f"manifest contains {len(rows)} rows, expected 23")

    for slot, row in enumerate(rows, start=8):
        if int(row["slot"]) != slot:
            raise AssertionError(f"expected slot {slot} in release order, found {row['slot']}")
        path = production / "individual" / row["filename"]
        data = path.read_bytes()
        validate_template(data, expected_slot=slot, expected_name=row["name"])
        if len(data) != int(row["bytes"]):
            raise AssertionError(f"manifest size mismatch: {path}")
        if sha256(data) != row["sha256"]:
            raise AssertionError(f"manifest hash mismatch: {path}")
        release_key = f"individual/{row['filename']}"
        if release_hashes.get(release_key) != sha256(data):
            raise AssertionError(f"release hash mismatch: {release_key}")
        individual_messages.append(data)

    bulk_path = production / "bulk/D2_Programmer_v1.1.0_08-30_bulk.syx"
    bulk = bulk_path.read_bytes()
    expected_bulk = b"".join(individual_messages)
    if bulk != expected_bulk:
        raise AssertionError("bulk installer is not the ordered concatenation of slots 08-30")
    if release_hashes.get("bulk/D2_Programmer_v1.1.0_08-30_bulk.syx") != sha256(bulk):
        raise AssertionError("bulk installer hash mismatch")

    experiment = (root / EXPERIMENT.relative_to(ROOT)).read_bytes()
    validate_template(experiment, expected_slot=31, expected_name="D2seq")
    if control_record(experiment, 73)[:8] != b"Continue":
        raise AssertionError("Template 31 FF label is not Continue")
    if control_record(experiment, 73)[8] != 0x0D:
        raise AssertionError("Template 31 FF control is not realtime")
    if control_record(experiment, 73)[14] != 0x52:
        raise AssertionError("Template 31 FF control is not Continue Clock")
    if control_record(experiment, 74) != control_record(individual_messages[0], 74):
        raise AssertionError("Template 31 Stop differs from the proven seed")
    if control_record(experiment, 75) != control_record(individual_messages[0], 75):
        raise AssertionError("Template 31 Play differs from the proven seed")
    if experiment != build_bytes(individual_messages[0]):
        raise AssertionError("Template 31 differs from the experiment rebuilt from slot 08")

    return {
        "production_templates": len(individual_messages),
        "bulk_bytes": len(bulk),
        "experiments": 1,
    }


def main() -> None:
    result = validate_repository()
    print(
        "Validated "
        f"{result['production_templates']} production templates, "
        f"{result['bulk_bytes']} bulk bytes and "
        f"{result['experiments']} experiment."
    )


if __name__ == "__main__":
    main()
