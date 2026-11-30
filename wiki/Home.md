# json-pretty 🧩

**Pretty JSON in one command. No dependencies.**

json-pretty formats JSON from a file or stdin: two-space indentation by default, recursive key sorting, custom indentation and one-line compact output. It never escapes Unicode and never touches the network.

[[Home|English]] · [[Russian|Русский]]

## 🚀 Install

Python 3.10+, standard library only.

```bash
pipx install git+https://github.com/synt2x/json-pretty.git
json-pretty --help
```

Or run the single script:

```bash
chmod +x json_pretty.py
./json_pretty.py --help
```

## 🧪 Examples

```bash
json-pretty package.json                 # default two-space indent
cat config.json | json-pretty            # read from stdin
json-pretty data.json --sort             # sort keys recursively
json-pretty data.json --indent 4         # four spaces per level
json-pretty data.json --compact          # one line: {"a":1,"b":2}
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

Invalid JSON goes to stderr with the parser's line and column:

```text
json-pretty: invalid JSON at line 3 column 1: Expecting property name enclosed in double quotes
```

## ⚙️ Behaviour

- 📥 Reads `FILE`, or stdin when `FILE` is omitted or `-`.
- 📐 Default indent is 2 spaces; `--indent N` accepts any non-negative integer.
- 🔤 `--sort` sorts every object key recursively.
- 📏 `--compact` prints one line with `separators=(",", ":")` and overrides `--indent`.
- 🌍 Unicode is printed as-is — `Москва` and `✨`, never `\uXXXX`.
- 🧼 A UTF-8 BOM is accepted and ignored.
- ❌ Invalid UTF-8, empty input or unreadable files exit `2`.
- 💾 Output is always UTF-8 with a trailing newline.

## 🧰 Development

```bash
python -m pytest -q
make test
```

18 tests cover objects, arrays, nesting, invalid JSON, empty input, sorting, compact output, custom indentation, Unicode, BOM handling, file and stdin input, and exit codes.

## Links

[Repository](https://github.com/synt2x/json-pretty) · [Changelog](https://github.com/synt2x/json-pretty/blob/main/CHANGELOG.md) · [Releases](https://github.com/synt2x/json-pretty/releases)
