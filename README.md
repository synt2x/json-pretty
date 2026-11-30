# json-pretty

[![CI](https://github.com/synt2x/json-pretty/actions/workflows/ci.yml/badge.svg)](https://github.com/synt2x/json-pretty/actions/workflows/ci.yml)

**English** · [Русский](README.ru.md) · [Wiki](https://github.com/synt2x/json-pretty/tree/main/wiki)

🧩 A tiny CLI that formats JSON from a file or stdin. Two-space indentation by default, optional key sorting, custom indentation and one-line compact output. Zero dependencies, standard library only.

## 🚀 Install

Python 3.10+, no dependencies.

```bash
pipx install git+https://github.com/synt2x/json-pretty.git
json-pretty --help
```

Or run the single script directly:

```bash
chmod +x json_pretty.py
./json_pretty.py --help
```

## 🧪 Examples

```bash
# Format a file with the default two-space indent
json-pretty package.json

# Read from stdin
cat config.json | json-pretty

# Sort every object key alphabetically
json-pretty data.json --sort

# Use four spaces per level
json-pretty data.json --indent 4

# One line, no spaces around separators
json-pretty data.json --compact
```

Input:

```json
{"b":2,"a":{"d":4,"c":3}}
```

`json-pretty --sort` prints:

```json
{
  "a": {
    "c": 3,
    "d": 4
  },
  "b": 2
}
```

### Exit codes

| Code | Meaning |
| --- | --- |
| `0` | JSON was formatted and printed |
| `2` | empty input, invalid JSON, unreadable file or bad usage |

Invalid JSON is reported on stderr with the line and column from Python's parser:

```text
json-pretty: invalid JSON at line 3 column 1: Expecting property name enclosed in double quotes
```

Nothing is written to stdout when the command fails. An empty file or empty stdin also exits `2`.

## ⚙️ Behaviour

- Reads `FILE`, or stdin when `FILE` is omitted or `-`.
- Default indent is 2 spaces. `--indent N` accepts any non-negative integer.
- `--sort` sorts object keys recursively.
- `--compact` prints a single line with `separators=(",", ":")` and overrides `--indent`.
- Unicode is printed as-is (`ensure_ascii=False`), never as `\uXXXX`.
- A UTF-8 BOM is accepted and ignored.
- Input must be valid UTF-8; invalid bytes exit `2`.
- Output is always UTF-8 with a trailing newline.

## 📚 Wiki

- 🇬🇧 [English](https://github.com/synt2x/json-pretty/blob/main/wiki/Home.md)
- 🇷🇺 [Русский](https://github.com/synt2x/json-pretty/blob/main/wiki/Russian.md)

## 🧰 Development

```bash
python -m pytest -q
make test
```

The suite covers objects, arrays, nesting, invalid JSON, empty input, sorting, compact output, custom indentation, Unicode, BOM handling, file and stdin input, and exit codes.

## 📄 License

MIT
