from sys import argv
from emitter import Emitter
from parser import ParseError, Parser
from scanner import Scanner

def run(path: str):
  with open(path) as file:
    text = file.read()
    scanner = Scanner(text)
    parser = Parser(scanner, path, without_comments=True)

    try:
      instrs = list(parser.parse())
      for instr in instrs:
        print(repr(instr))
      input()
      print(Emitter(instrs, 4)())
    except ParseError as err:
      print(err.message)
      return

if __name__ == "__main__":
  file = "tests/scrambler_handler.hrm"
  if len(argv) > 1:
    file = argv[1]
  run(file)