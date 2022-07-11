from instr import *
from scanner import Scanner

def run(path: str):
  with open(path) as file:
    text = file.read()
    scanner = Scanner(text)
    for token in scanner:
      print(token)

if __name__ == "__main__":
  run("tests/scrambler_handler.hrm")