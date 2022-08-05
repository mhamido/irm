from typing import Iterable

from .tokens import Token, TokenKind


class ParseError(Exception):
    path: str
    got: Token
    expecting: Iterable[TokenKind]

    def __init__(self, path: str, got: Token, expected: Iterable[TokenKind]) -> None:
        self.path = path
        self.got = got
        self.expected = expected

        super().__init__(self.message)

    @property
    def line(self) -> int:
        return self.got.line

    @property
    def column(self) -> int:
        return self.got.column

    @property
    def message(self):
        rest = f"Got: {self.got.kind} but expected one of {self.expected}"
        return f"{self.path}:{self.line}:{self.column}: {rest}"
