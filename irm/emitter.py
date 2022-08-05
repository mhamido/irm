from typing import Callable, Iterable, Iterator, List
from .instr import *


class Emitter(Iterable[str], Callable[[], str]):
    _indent: int
    _use_tabs: bool
    _instructions: List[Instr]

    def __init__(self, instr: Iterable[Instr], indent: int = 4, use_tabs: bool = False):
        self._indent = indent
        self._use_tabs = use_tabs
        self._instructions = instr

    def __iter__(self) -> Iterator[str]:
        spaces = (" " * self._indent) if not self._use_tabs else "\t"
        # TODO: Better formatting via newlines between `sectionns`.
        for instr in self._instructions:
            if (
                isinstance(instr, Label)
                or isinstance(instr, CommentDefinition)
                or isinstance(instr, SourceComment)
            ):
                yield str(instr)
                continue
            yield f"{spaces}{instr}"

    def __call__(self):
        return "\n".join(line for line in self)
