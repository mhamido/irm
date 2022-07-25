from typing import Callable, Iterable, Iterator, List
from instr import *
# TODO: Maybe support tabs?

class Emitter(
  Iterable[str],
  Callable[[], str]
):
  _indent: int
  _instructions: List[Instr]
  
  def __init__(self, instr: Iterable[Instr], indent: int = 4) -> None:
    self._instructions = instr
    self._indent = indent

  def __iter__(self) -> Iterator[str]:
    spaces = ' ' * self._indent
    for instr in self._instructions:
      match instr:
        case Label(_):
          yield str(instr)
        case _:
          yield f'{spaces}{instr}'

  def __call__(self):
    return '\n'.join(line for line in self)