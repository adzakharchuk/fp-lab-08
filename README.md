# Лабораторна робота №8, варіант 5: команди графічного редактора

ADT: `Move | Rotate | Scale | Delete` (+ рекурсивний `Group`), стан `Alive | Removed`.
`Literal` — `CmdName`, `Protocol` — `HasKind`, обробка — `match/case`, вузли — `frozen` dataclass.

Файли: `model.py`, `evaluator.py`, `pretty.py`, `main.py`, `tests/`, `mypy.ini`.

    python main.py
    pytest -q          # pyproject.toml задає pythonpath
    mypy --strict .

Додатково: `python -m black --check .`, `python -m ruff check .`
