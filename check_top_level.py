"""Check top-level JSON keys against required and optional YAML fields."""

import argparse
import json
from pathlib import Path

import yaml


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("-f", "--fields", type=Path, required=True)
    parser.add_argument("-j", "--json-file", type=Path, required=True)
    args = parser.parse_args()

    try:
        field_spec = yaml.safe_load(args.fields.read_text(encoding="utf-8"))
        data = json.loads(args.json_file.read_text(encoding="utf-8"))
    except (OSError, ValueError, yaml.YAMLError) as error:
        print(f"ERROR: {error}")
        return 2

    if not isinstance(field_spec, dict) or not isinstance(data, dict):
        print("ERROR: the YAML specification and JSON input must be objects")
        return 2

    fields = field_spec.get("fields", [])
    required = [field["name"] for field in fields if field.get("required", False)]
    names = [field["name"] for field in fields]

    missing_required = [name for name in required if name not in data]
    if missing_required:
        print(f"FAIL: missing required fields: {', '.join(missing_required)}")
        return 1

    missing_optional = [name for name in names if name not in data and name not in required]
    if missing_optional:
        print(f"WARN: missing optional fields: {', '.join(missing_optional)}")

    present_count = sum(name in data for name in names)
    print(f"PASS: all {len(required)} required fields present ({present_count}/{len(names)} overall)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
