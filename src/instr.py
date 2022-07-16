from abc import ABC, abstractproperty
from dataclasses import dataclass
from typing import List, Set


class Node(ABC):
    preds: List["Node"] = []

    def __getitem__(self, index):
        return self.preds[index]

    def __setitem__(self, index, value):
        if index > len(self.preds):
            self.preds.append(value)
            return
        self.preds[index] = value

@dataclass(frozen=True)
class Operand(Node):
    address: int
    direct: bool = True

class Instr(Node, ABC):
    pass

## I/O Instructions ##
@dataclass(frozen=True)
class Inbox(Instr):
    pass


@dataclass(frozen=True)
class Outbox(Instr):
    pass


## Arithmetic ##
@dataclass(frozen=True)
class Add(Instr):
    operand: Operand


@dataclass(frozen=True)
class Sub(Instr):
    operand: Operand


@dataclass(frozen=True)
class BumpUp(Instr):
    operand: Operand


@dataclass(frozen=True)
class BumpDown(Instr):
    operand: Operand


@dataclass(frozen=True)
class CopyFrom(Instr):
    operand: Operand


@dataclass(frozen=True)
class CopyTo(Instr):
    operand: Operand


## Branch Instructions ##
@dataclass(frozen=True)
class Label(Instr):
    target: str

@dataclass(frozen=True)
class Jump(Instr):
    target: str

@dataclass(frozen=True)
class JumpIfNeg(Instr):
    target: str

@dataclass(frozen=True)
class JumpIfZero(Instr):
    target: str

## Comment Labels, Technically not an instruction ##
@dataclass(frozen=True)
class Comment(Instr):
    name: int
    comment: str
