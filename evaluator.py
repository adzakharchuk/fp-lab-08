from __future__ import annotations

from collections import Counter
from collections.abc import Sequence

from model import (
    Alive,
    Command,
    Delete,
    Flat,
    Group,
    HasKind,
    Move,
    Removed,
    Rotate,
    Scale,
    State,
)


class CommandError(ValueError):
    pass


def apply(state: State, cmd: Command) -> State:
    match (state, cmd):
        case (Removed(), _):
            raise CommandError("об'єкт уже видалено")
        case (Alive(x=x, y=y, angle=a, size=s), Move(dx=dx, dy=dy)):
            return Alive(x + dx, y + dy, a, s)
        case (Alive(x=x, y=y, angle=a, size=s), Rotate(degrees=d)):
            return Alive(x, y, (a + d) % 360, s)
        case (Alive(x=x, y=y, angle=a, size=s), Scale(factor=f)):
            if f <= 0:
                raise CommandError(f"коефіцієнт масштабу має бути > 0: {f}")
            return Alive(x, y, a, s * f)
        case (Alive(), Delete()):
            return Removed()
        case (Alive(), Group(commands=cs)):
            return execute(cs, state)


def execute(commands: Sequence[Command], state: State) -> State:
    for c in commands:
        state = apply(state, c)
    return state


def flatten(cmd: Command) -> tuple[Flat, ...]:
    match cmd:
        case Group(commands=cs):
            return tuple(f for c in cs for f in flatten(c))
        case _:
            return (cmd,)


def statistics(commands: Sequence[HasKind]) -> dict[str, int]:
    return dict(Counter(c.kind for c in commands))
