from evaluator import CommandError, execute, flatten, statistics
from model import Alive, Delete, Group, Move, Rotate, Scale
from pretty import render, render_state


def main() -> None:
    start = Alive()
    prog = (Move(10, 5), Group((Rotate(90), Scale(2))), Move(-3, 0))
    print("Початок:", render_state(start))
    print("Програма:", "; ".join(render(c) for c in prog))
    result = execute(prog, start)
    print("Результат:", render_state(result))
    flat = [f for c in prog for f in flatten(c)]
    print("Статистика команд:", statistics(flat))
    print("Початковий стан не змінено:", start)

    for name, p in (
        ("видалення", (Move(1, 1), Delete())),
        ("команда після видалення", (Delete(), Move(1, 1))),
        ("масштаб 0", (Scale(0),)),
    ):
        try:
            print(f"Тест '{name}':", render_state(execute(p, start)))
        except CommandError as e:
            print(f"Тест '{name}': помилка -", e)


if __name__ == "__main__":
    main()
