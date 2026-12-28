# JSON Field Coverage

Two Python CLIs check whether incoming JSON contains the keys listed in a field specification. Run the examples from this folder with Python 3.9 or newer. The top-level checker requires PyYAML from `requirements.txt`.

```sh
python check_nested.py -f examples/fields.yaml -j examples/nested.json
python check_top_level.py -f examples/fields.yaml -j examples/top-level.json
```

- `check_nested.py` uses the standard library. It reads plain `- name: field_name` lines, searches objects and arrays recursively, and requires a top-level `notes` array. Every listed field must appear somewhere. Fields can appear at different depths or in different records.
- `check_top_level.py` reads the YAML `fields` list. It checks required keys at the JSON root, warns when optional keys are missing, and reports overall coverage. It expects each field entry to contain a `name` and allows an optional `required` flag.

Both checkers allow extra keys and accept empty or null field values as present. They return 0 on success, 1 for a failed coverage check, and 2 for handled input errors. The nested example contains both keys and an empty notes array. The top-level example passes with a warning about the missing optional label.
