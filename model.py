from __future__ import annotations

from dataclasses import dataclass, field
from typing import Literal, Protocol, TypeAlias

CmdName: TypeAlias = Literal["move", "rotate", "scale", "delete"]


@dataclass(frozen=True)
class Move:
    dx: float
    dy: float
    kind: Literal["move"] = field(default="move", init=False)


@dataclass(frozen=True)
class Rotate:
    degrees: float
    kind: Literal["rotate"] = field(default="rotate", init=False)


@dataclass(frozen=True)
class Scale:
    factor: float
    kind: Literal["scale"] = field(default="scale", init=False)


@dataclass(frozen=True)
class Delete:
    kind: Literal["delete"] = field(default="delete", init=False)


@dataclass(frozen=True)
class Group:
    commands: tuple[Command, ...]


Flat: TypeAlias = Move | Rotate | Scale | Delete
Command: TypeAlias = Flat | Group


@dataclass(frozen=True)
class Alive:
    x: float = 0.0
    y: float = 0.0
    angle: float = 0.0
    size: float = 1.0


@dataclass(frozen=True)
class Removed:
    pass


State: TypeAlias = Alive | Removed


class HasKind(Protocol):
    @property
    def kind(self) -> CmdName: ...
