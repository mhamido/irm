from dataclasses import dataclass
from enum import Enum, auto

class TokenKind(Enum):
  STRING = auto()
  INTEGER = auto()
  
  INBOX = auto()
  OUTBOX = auto()
  
  ADD = auto()
  SUB = auto()

  OPEN_BRACKET = auto()
  CLOSE_BRACKET = auto()

  BUMP_UP = auto()
  BUMP_DOWN = auto()

  COPY_FROM = auto()
  COPY_TO = auto()

  JUMP = auto()
  JUMP_IF_NEG = auto()
  JUMP_IF_ZERO = auto()

  LABEL = auto()
  DEFINE = auto()
  COLON = auto()
  
  UNKNOWN = auto()
  EOF = auto()

  COMMENT = auto()
  SOURCE_COMMENT = auto()
  SEMICOLON = auto()

  def __str__(self) -> str:
    return self.__repr__()

  def __repr__(self) -> str:
    return f"TokenKind.{self.name}"

@dataclass(frozen=True)
class Token:
  line: int
  column: int
  value: str
  kind: TokenKind

