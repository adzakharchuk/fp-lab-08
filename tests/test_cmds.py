import dataclasses

import pytest

from evaluator import CommandError, apply, execute, flatten, statistics
from model import Alive, Delete, Group, Move, Removed, Rotate, Scale
from pretty import render, render_state


def test_move() -> None:
    assert apply(Alive(), Move(2, 3)) == Alive(2, 3)


def test_rotate_wraps() -> None:
    assert apply(Alive(angle=350), Rotate(20)) == Alive(angle=10)


def test_scale() -> None:
    assert apply(Alive(size=2), Scale(1.5)) == Alive(size=3.0)


def test_delete() -> None:
    assert apply(Alive(), Delete()) == Removed()


def test_sequence() -> None:
    r = execute([Move(1, 1), Rotate(90), Scale(2)], Alive())
    assert r == Alive(1, 1, 90, 2)


def test_nested_group() -> None:
    g = Group((Move(1, 0), Group((Move(0, 2), Rotate(45)))))
    assert execute([g, Move(1, 1)], Alive()) == Alive(2, 3, 45, 1)
    assert len(flatten(g)) == 3


def test_empty_sequence() -> None:
    assert execute([], Alive()) == Alive()


def test_after_delete_error() -> None:
    with pytest.raises(CommandError):
        execute([Delete(), Move(1, 1)], Alive())


def test_bad_scale() -> None:
    for f in (0, -2):
        with pytest.raises(CommandError):
            apply(Alive(), Scale(f))


def test_immutability() -> None:
    s = Alive()
    execute([Move(5, 5)], s)
    assert s == Alive()
    with pytest.raises(dataclasses.FrozenInstanceError):
        s.x = 1  # type: ignore[misc]


def test_statistics() -> None:
    assert statistics([Move(1, 1), Move(2, 2), Delete()]) == {"move": 2, "delete": 1}


def test_render() -> None:
    assert render(Group((Move(1, 2), Delete()))) == "[move(1, 2); delete]"
    assert render_state(Removed()) == "Об'єкт видалено"
