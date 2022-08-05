from typing import Callable

from .tokens import Token, TokenKind

class Scanner():
    source: str
    _current: int = 0
    
    _line = 1
    _column = 1

    KEYWORDS = {
        "INBOX": TokenKind.INBOX,
        "OUTBOX": TokenKind.OUTBOX,

        "ADD": TokenKind.ADD,
        "SUB": TokenKind.SUB,

        "JUMP": TokenKind.JUMP,
        "JUMPN": TokenKind.JUMP_IF_NEG,
        "JUMPZ": TokenKind.JUMP_IF_ZERO,

        "COPYTO": TokenKind.COPY_TO,
        "COPYFROM": TokenKind.COPY_FROM,

        "BUMPUP": TokenKind.BUMP_UP,
        "BUMPDN": TokenKind.BUMP_DOWN,

        "DEFINE": TokenKind.DEFINE,
        "LABEL": TokenKind.LABEL,
        "COMMENT": TokenKind.COMMENT,
    }

    def __init__(self, source: str):
        self.source = source

    def advance(self, include_space: bool = False) -> str:
        if self._current >= len(self.source):
            return '\0'
        
        char = self.source[self._current]
        self._current += 1
        self._column += 1

        if char == '\n':
            self._line += 1
            self._column = 1

        if char.isspace() and not include_space:
            return self.advance()

        return char

    def peek(self) -> str:
        if self._current >= len(self.source):
            return '\0'
        return self.source[self._current]
    
    def make_token(self, value: str, kind: TokenKind) -> Token:
        return Token(self._line, self._column - len(value), value, kind)

    def __iter__(self) -> Token:        
        while True:
            match self.advance():
                case '\0':
                    yield self.make_token('\0', TokenKind.EOF)
                    return

                case '[':
                    yield self.make_token('[', TokenKind.OPEN_BRACKET)
                
                case ']':
                    yield self.make_token(']', TokenKind.CLOSE_BRACKET)

                case ':':
                    yield self.make_token(':', TokenKind.COLON)
                
                case ';':
                    yield self.make_token(';', TokenKind.SEMICOLON)

                case '-' if self.peek() == '-':
                    self.advance()
                    yield self.__finish(
                        start='--',
                        cond=lambda c: c != '\n',
                        kind=lambda _: TokenKind.SOURCE_COMMENT,
                        include_space=True
                    )
        
                case char if char.isdigit():
                    yield self.__finish(
                        start=char,
                        cond=lambda c: c.isdigit(),
                        kind=lambda _: TokenKind.INTEGER
                    )

                case char if char.isalpha():
                    yield self.__finish(
                        start=char,
                        cond=lambda c: c.isalnum(),
                        kind=lambda value: self.KEYWORDS.get(value.upper(), TokenKind.STRING)
                    )

                case char:
                    yield self.make_token(char, TokenKind.UNKNOWN)

    def __finish(
        self, 
        start: str, 
        cond: Callable[[str], bool], 
        kind: Callable[[str], TokenKind], 
        include_space=False
    ):
        buffer = [start]

        while cond(self.peek()):
            buffer.append(self.advance(include_space))

        value = ''.join(buffer)
        actual_kind = kind(value)

        return self.make_token(value, actual_kind)
