# json-pretty 🧩

**Красивый JSON одной командой. Без зависимостей.**

json-pretty форматирует JSON из файла или stdin: по умолчанию отступ в два пробела, есть рекурсивная сортировка ключей, свой отступ и однострочный компактный вывод. Юникод не экранируется, сеть не используется.

[[Home|English]] · [[Russian|Русский]]

## 🚀 Установка

Нужны Python 3.10+ и только стандартная библиотека.

```bash
pipx install git+https://github.com/synt2x/json-pretty.git
json-pretty --help
```

Или запустить один файл:

```bash
chmod +x json_pretty.py
./json_pretty.py --help
```

## 🧪 Примеры

```bash
json-pretty package.json                 # отступ в два пробела
cat config.json | json-pretty            # чтение из stdin
json-pretty data.json --sort             # сортировка ключей рекурсивно
json-pretty data.json --indent 4         # четыре пробела на уровень
json-pretty data.json --compact          # одна строка: {"a":1,"b":2}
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

Невалидный JSON выводится в stderr с номером строки и колонки:

```text
json-pretty: invalid JSON at line 3 column 1: Expecting property name enclosed in double quotes
```

## ⚙️ Поведение

- 📥 Читает `FILE` или stdin, если `FILE` не задан или равен `-`.
- 📐 Отступ по умолчанию — 2 пробела; `--indent N` принимает любое неотрицательное число.
- 🔤 `--sort` сортирует ключи всех объектов рекурсивно.
- 📏 `--compact` печатает одну строку с `separators=(",", ":")` и отменяет `--indent`.
- 🌍 Юникод выводится как есть — `Москва` и `✨`, без `\uXXXX`.
- 🧼 UTF-8 BOM принимается и игнорируется.
- ❌ Невалидный UTF-8, пустой ввод или нечитаемый файл дают exit `2`.
- 💾 Вывод всегда в UTF-8 с завершающим переводом строки.

## 🧰 Разработка

```bash
python -m pytest -q
make test
```

18 тестов покрывают объекты, массивы, вложенность, невалидный JSON, пустой ввод, сортировку, компактный вывод, свой отступ, юникод, BOM, чтение из файла и stdin, а также exit codes.

## Ссылки

[Репозиторий](https://github.com/synt2x/json-pretty) · [Changelog](https://github.com/synt2x/json-pretty/blob/main/CHANGELOG.md) · [Релизы](https://github.com/synt2x/json-pretty/releases)
