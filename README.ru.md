# json-pretty

[![CI](https://github.com/synt2x/json-pretty/actions/workflows/ci.yml/badge.svg)](https://github.com/synt2x/json-pretty/actions/workflows/ci.yml)

[English](README.md) · **Русский** · [Wiki](https://github.com/synt2x/json-pretty/tree/main/wiki)

🧩 Маленькая CLI-утилита для форматирования JSON из файла или stdin. По умолчанию отступ в два пробела, есть сортировка ключей, свой отступ и однострочный компактный вывод. Без зависимостей — только стандартная библиотека.

## 🚀 Установка

Нужны Python 3.10+ и ничего больше.

```bash
pipx install git+https://github.com/synt2x/json-pretty.git
json-pretty --help
```

Или запустить один файл напрямую:

```bash
chmod +x json_pretty.py
./json_pretty.py --help
```

## 🧪 Примеры

```bash
# Отформатировать файл с отступом в два пробела
json-pretty package.json

# Прочитать из stdin
cat config.json | json-pretty

# Отсортировать ключи всех объектов
json-pretty data.json --sort

# Четыре пробела на уровень
json-pretty data.json --indent 4

# Одна строка без пробелов вокруг разделителей
json-pretty data.json --compact
```

Вход:

```json
{"b":2,"a":{"d":4,"c":3}}
```

`json-pretty --sort` печатает:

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

| Код | Значение |
| --- | --- |
| `0` | JSON отформатирован и напечатан |
| `2` | пустой ввод, невалидный JSON, нечитаемый файл или ошибка вызова |

Невалидный JSON выводится в stderr с номером строки и колонки из парсера Python:

```text
json-pretty: invalid JSON at line 3 column 1: Expecting property name enclosed in double quotes
```

При ошибке в stdout ничего не пишется. Пустой файл или пустой stdin тоже дают exit `2`.

## ⚙️ Поведение

- Читает `FILE` или stdin, если `FILE` не задан или равен `-`.
- Отступ по умолчанию — 2 пробела. `--indent N` принимает любое неотрицательное число.
- `--sort` рекурсивно сортирует ключи объектов.
- `--compact` печатает одну строку с `separators=(",", ":")` и отменяет `--indent`.
- Юникод выводится как есть (`ensure_ascii=False`), без `\uXXXX`.
- UTF-8 BOM принимается и игнорируется.
- Вход должен быть корректным UTF-8; иначе exit `2`.
- Вывод всегда в UTF-8 с завершающим переводом строки.

## 📚 Wiki

- 🇬🇧 [English](https://github.com/synt2x/json-pretty/blob/main/wiki/Home.md)
- 🇷🇺 [Русский](https://github.com/synt2x/json-pretty/blob/main/wiki/Russian.md)

## 🧰 Разработка

```bash
python -m pytest -q
make test
```

Тесты покрывают объекты, массивы, вложенность, невалидный JSON, пустой ввод, сортировку, компактный вывод, свой отступ, юникод, BOM, чтение из файла и stdin, а также exit codes.

## 📄 Лицензия

MIT
