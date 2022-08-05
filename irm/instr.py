from abc import ABC
from dataclasses import dataclass
from textwrap import wrap
from typing import List, Union

from .tokens import TokenKind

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

    def __str__(self) -> str:
        if self.direct:
            return str(self.address)
        return f'[{self.address}]'

class Instr(Node, ABC):
    def _fmt(self, name: str, operand) -> str:
        return f"{name:8} {operand}"

## I/O Instructions ##
@dataclass(frozen=True)
class Inbox(Instr):
    def __str__(self) -> str:
        return 'INBOX'

@dataclass(frozen=True)
class Outbox(Instr):
    def __str__(self) -> str:
        return 'OUTBOX'

## Arithmetic ##
@dataclass(frozen=True)
class Add(Instr):
    operand: Operand

    def __str__(self) -> str:
        return self._fmt('ADD', self.operand)

@dataclass(frozen=True)
class Sub(Instr):
    operand: Operand

    def __str__(self) -> str:
        return self._fmt('SUB', self.operand)


@dataclass(frozen=True)
class BumpUp(Instr):
    operand: Operand

    def __str__(self) -> str:
        return self._fmt('BUMPUP', self.operand)

@dataclass(frozen=True)
class BumpDown(Instr):
    operand: Operand

    def __str__(self) -> str:
        return self._fmt('BUMPDN', self.operand)


@dataclass(frozen=True)
class CopyFrom(Instr):
    operand: Operand

    def __str__(self) -> str:
        return self._fmt('COPYFROM', self.operand)


@dataclass(frozen=True)
class CopyTo(Instr):
    operand: Operand

    def __str__(self) -> str:
        return self._fmt('COPYTO', self.operand)

## Branch Instructions ##
@dataclass(frozen=True)
class Label(Instr):
    target: str

    def __str__(self) -> str:
        return f'{self.target}:'

@dataclass(frozen=True)
class Jump(Instr):
    target: str

    def __str__(self) -> str:
        return self._fmt('JUMP', self.target)

@dataclass(frozen=True)
class JumpIfNeg(Instr):
    target: str

    def __str__(self) -> str:
        return self._fmt('JUMPN', self.target)

@dataclass(frozen=True)
class JumpIfZero(Instr):
    target: str

    def __str__(self) -> str:
        return self._fmt('JUMPZ', self.target)

class Trivia(Instr):
    pass

@dataclass(frozen=True)
class SourceComment(Trivia):
    comment: str

    def __str__(self) -> str:
        return self.comment

@dataclass(frozen=True)
class CommentDefinition(Trivia):
    kind: TokenKind
    label: Union[int, str]
    contents: str 
    
    def __str__(self) -> str:
        kind = "LABEL" if self.kind is TokenKind.LABEL else "COMMENT"
        contents = '\n'.join(wrap(self.contents, 80))
        return f"DEFINE {kind} {self.label}\n{contents};"

@dataclass(frozen=True)
class Comment(Trivia):
    label: Union[int, str]

    def __str__(self) -> str:
        return self._fmt("COMMENT", str(self.label))
