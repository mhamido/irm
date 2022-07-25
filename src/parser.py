import instr
from parse_error import ParseError
from typing import Callable, Iterator, List, Optional
from tokens import Token, TokenKind

class Parser:
  path: str
  current: int
  tokens: List[Token]

  def __init__(
    self, 
    tokens: Iterator[Token], 
    path: Optional[str] = None
  ) -> None:
    self.current = 0
    self.had_error = False
    
    self.path = path
    self.tokens = list(tokens)
  
  def advance(self) -> Token:
    token = self.tokens[self.current]
    self.current += 1
    return token

  def peek(self) -> Token:
    return self.tokens[self.current]

  def matches(self, kind: TokenKind) -> bool:
    return self.peek().kind == kind

  def error(self, got: Token, expecting: List[TokenKind]):
    self.had_error = True
    # TODO: Better error messages

    raise ParseError(self.path, got, expecting)

  def expect(self, kind: TokenKind) -> Token:
    token = self.peek()
    if self.matches(kind):
      return self.advance()
    return self.error(token, [kind])

  def parse(self) -> instr.Instr:
    while self.peek().kind != TokenKind.EOF:
      yield self.instr()
    self.expect(TokenKind.EOF)

  def operand(self) -> instr.Operand:
    token = self.advance()
    match token.kind:
      case TokenKind.INTEGER:
        addr = int(token.value)
        return instr.Operand(addr)

      case TokenKind.OPEN_BRACKET:
        addr = self.expect(TokenKind.INTEGER)
        addr = int(addr.value)
        self.expect(TokenKind.CLOSE_BRACKET)
        return instr.Operand(addr, direct=False)

      case unknown:
        return self.error(
          got=token,
          expecting=[TokenKind.INTEGER, TokenKind.OPEN_BRACKET]
        )
  
  def with_operand(self, op: Callable[[instr.Operand], instr.Instr]) -> instr.Instr:
    operand = self.operand()
    return op(operand)

  def with_label(self, op: Callable[[str], instr.Instr]) -> instr.Instr:
    label = self.expect(TokenKind.STRING)
    return op(label.value)

  def instr(self):
    token = self.advance()
    match token.kind:
      case TokenKind.COMMENT:
        return self.instr()
      
      case TokenKind.INBOX:
        return instr.Inbox()
      
      case TokenKind.OUTBOX:
        return instr.Outbox()

      case TokenKind.ADD:
        return self.with_operand(instr.Add)
      
      case TokenKind.SUB:
        return self.with_operand(instr.Sub)

      case TokenKind.BUMP_UP: 
        return self.with_operand(instr.BumpUp)

      case TokenKind.BUMP_DOWN:
        return self.with_operand(instr.BumpDown)

      case TokenKind.COPY_TO:
        return self.with_operand(instr.CopyTo)

      case TokenKind.COPY_FROM:
        return self.with_operand(instr.CopyFrom)

      case TokenKind.JUMP:
        return self.with_label(instr.Jump)

      case TokenKind.JUMP_IF_NEG: 
        return self.with_label(instr.JumpIfNeg)

      case TokenKind.JUMP_IF_ZERO: 
        return self.with_label(instr.JumpIfZero)

      case TokenKind.STRING:
        self.expect(TokenKind.COLON)
        return instr.Label(token.value)

      case TokenKind.DEFINE:
        label = self.expect(TokenKind.LABEL)
        comment = self.expect(TokenKind.STRING)
        return instr.Comment(label.value, comment.value)

      case _:
          return self.error(
            got=token,
            expecting=[
              TokenKind.ADD,
              TokenKind.SUB,
              TokenKind.BUMP_UP,
              TokenKind.BUMP_DOWN,
              TokenKind.COPY_TO,
              TokenKind.COPY_FROM,
              TokenKind.JUMP,
              TokenKind.JUMP_IF_NEG,
              TokenKind.JUMP_IF_ZERO,
              TokenKind.STRING
            ]
          )

