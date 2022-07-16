from sys import argv
from instr import *
from parser import Parser
from scanner import Scanner

def run(path: str):
  with open(path) as file:
    text = file.read()
    scanner = Scanner(text)
    parser = Parser(scanner)

    try:
      for instr in parser.parse():
        print(instr)
    except SyntaxError as err:
      print(err.msg)
      print(f'In file: {path}')
      return
    # for token in scanner:
    #   print(token)

if __name__ == "__main__":
  file = "tests/scrambler_handler.hrm"
  if len(argv) > 1:
    file = argv[1]
  run(file)