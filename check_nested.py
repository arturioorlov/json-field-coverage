"""Check JSON key coverage across nested objects and arrays."""

import argparse
import json
from pathlib import Path
import re


def read_field_names(path: Path) -> list[str]:
    text = path.read_text(encoding="utf-8")
    return re.findall(r"^\s*-\s*name:\s*(\S+)\s*$", text, flags=re.MULTILINE)


def collect_keys(value: object, keys: set[str]) -> None:
    if isinstance(value, dict):
        for key, child in value.items():
            keys.add(key)
            collect_keys(child, keys)
    elif isinstance(value, list):
        for child in value:
            collect_keys(child, keys)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("-f", "--fields", type=Path, required=True)
    parser.add_argument("-j", "--json-file", type=Path, required=True)
    args = parser.parse_args()

    try:
        field_names = read_field_names(args.fields)
        data = json.loads(args.json_file.read_text(encoding="utf-8"))
    except (OSError, ValueError) as error:
        print(f"ERROR: {error}")
        return 2

    if not field_names:
        print("ERROR: no field names found")
        return 2

    present: set[str] = set()
    collect_keys(data, present)
    missing = [name for name in field_names if name not in present]
    if missing:
        print(f"FAIL: missing fields ({len(missing)}): {', '.join(missing)}")
        return 1

    notes = data.get("notes") if isinstance(data, dict) else None
    if not isinstance(notes, list):
        print("FAIL: expected a top-level 'notes' array")
        return 1

    print(f"PASS: all {len(field_names)} fields present; notes: {len(notes)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
