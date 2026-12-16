from __future__ import annotations

from model import Alive, Command, Delete, Group, Move, Removed, Rotate, Scale, State


def render(cmd: Command) -> str:
    match cmd:
        case Move(dx=dx, dy=dy):
            return f"move({dx}, {dy})"
        case Rotate(degrees=d):
            return f"rotate({d}°)"
        case Scale(factor=f):
            return f"scale(x{f})"
        case Delete():
            return "delete"
        case Group(commands=cs):
            return "[" + "; ".join(render(c) for c in cs) + "]"


def render_state(state: State) -> str:
    match state:
        case Alive(x=x, y=y, angle=a, size=s):
            return f"Об'єкт: позиція=({x}, {y}), кут={a}°, розмір={s}"
        case Removed():
            return "Об'єкт видалено"
