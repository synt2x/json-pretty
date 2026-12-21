"""Tests for json-pretty."""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "json_pretty.py"


def run(*args: str, stdin: bytes | str | None = None) -> subprocess.CompletedProcess:
    """Run the CLI in a subprocess and capture raw bytes."""
    if isinstance(stdin, str):
        stdin = stdin.encode("utf-8")
    return subprocess.run(
        [sys.executable, str(SCRIPT), *args],
        input=stdin,
        capture_output=True,
        check=False,
    )


def write_json(path: Path, text: str) -> Path:
    """Write a UTF-8 JSON fixture and return its path."""
    path.write_text(text, encoding="utf-8")
    return path


def test_object_default_indent() -> None:
    result = run(stdin='{"name":"slate","version":1}')
    assert result.returncode == 0
    assert result.stdout == b'{\n  "name": "slate",\n  "version": 1\n}\n'
    assert result.stderr == b""


def test_array() -> None:
    result = run(stdin='["a","b","c"]')
    assert result.returncode == 0
    assert result.stdout == b'[\n  "a",\n  "b",\n  "c"\n]\n'


def test_nested_structures() -> None:
    result = run(stdin='{"user":{"roles":["admin","dev"],"active":true}}')
    assert result.returncode == 0
    assert result.stdout == (
        b'{\n'
        b'  "user": {\n'
        b'    "roles": [\n'
        b'      "admin",\n'
        b'      "dev"\n'
        b'    ],\n'
        b'    "active": true\n'
        b'  }\n'
        b'}\n'
    )


def test_invalid_json_reports_line_and_column() -> None:
    # Missing comma: this position is stable across Python versions, while
    # trailing-comma errors point at a different line/column in 3.13+.
    result = run(stdin='{\n  "a": 1\n  "b": 2\n}')
    assert result.returncode == 2
    assert result.stdout == b""
    assert b"invalid JSON" in result.stderr
    assert b"line 3" in result.stderr
    assert b"column 3" in result.stderr


def test_empty_input_is_an_error() -> None:
    result = run(stdin=b"")
    assert result.returncode == 2
    assert result.stdout == b""
    assert b"empty" in result.stderr


def test_whitespace_only_input_is_an_error() -> None:
    result = run(stdin=" \n\t\n")
    assert result.returncode == 2
    assert result.stdout == b""
    assert b"empty" in result.stderr


def test_sort_keys_recursively() -> None:
    result = run("--sort", stdin='{"b":2,"a":{"d":4,"c":3}}')
    assert result.returncode == 0
    assert result.stdout == (
        b'{\n'
        b'  "a": {\n'
        b'    "c": 3,\n'
        b'    "d": 4\n'
        b'  },\n'
        b'  "b": 2\n'
        b'}\n'
    )


def test_compact_output() -> None:
    result = run("--compact", stdin='{"a": 1, "b": [1, 2]}')
    assert result.returncode == 0
    assert result.stdout == b'{"a":1,"b":[1,2]}\n'


def test_compact_with_sort() -> None:
    result = run("--compact", "--sort", stdin='{"b":2,"a":1}')
    assert result.returncode == 0
    assert result.stdout == b'{"a":1,"b":2}\n'


def test_custom_indent() -> None:
    result = run("--indent", "4", stdin='{"a":1}')
    assert result.returncode == 0
    assert result.stdout == b'{\n    "a": 1\n}\n'


def test_negative_indent_is_rejected() -> None:
    result = run("--indent", "-1", stdin="{}")
    assert result.returncode == 2
    assert result.stdout == b""
    assert result.stderr


def test_unicode_is_not_escaped() -> None:
    result = run(stdin='{"city":"Москва","emoji":"✨"}')
    assert result.returncode == 0
    assert "Москва".encode("utf-8") in result.stdout
    assert "✨".encode("utf-8") in result.stdout
    assert b"\\u" not in result.stdout


def test_file_argument(tmp_path: Path) -> None:
    source = write_json(tmp_path / "data.json", '{"ok":true}')
    result = run(str(source))
    assert result.returncode == 0
    assert result.stdout == b'{\n  "ok": true\n}\n'


def test_dash_reads_stdin() -> None:
    result = run("-", stdin="[1]")
    assert result.returncode == 0
    assert result.stdout == b"[\n  1\n]\n"


def test_utf8_bom_is_accepted(tmp_path: Path) -> None:
    source = tmp_path / "bom.json"
    source.write_bytes(b"\xef\xbb\xbf{\"a\":1}")
    result = run(str(source))
    assert result.returncode == 0
    assert result.stdout == b'{\n  "a": 1\n}\n'


def test_missing_file_returns_two(tmp_path: Path) -> None:
    result = run(str(tmp_path / "missing.json"))
    assert result.returncode == 2
    assert result.stdout == b""
    assert result.stderr


def test_non_utf8_file_returns_two(tmp_path: Path) -> None:
    source = tmp_path / "binary.json"
    source.write_bytes(b"\xff\xfe\x00\x00")
    result = run(str(source))
    assert result.returncode == 2
    assert result.stdout == b""
    assert b"UTF-8" in result.stderr


def test_version() -> None:
    result = run("--version")
    assert result.returncode == 0
    assert b"json-pretty" in result.stdout
    assert b"1.0.0" in result.stdout
