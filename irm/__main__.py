import sys
import click
from typing import Optional, TextIO

from .scanner import Scanner
from .emitter import Emitter
from .parser import ParseError, Parser

@click.command()
@click.argument("input_file_path", type=click.Path(exists=True), required=True)
@click.option("-o", "--output", type=click.File('w', encoding='utf-8', lazy=True), default="-", help="Path to the output HRM file")
@click.option("-O", "--optimize", is_flag=True, default=True, help="Turn on optimizations")
@click.option("--emit", type=click.Choice(["tokens", "instr-repr", "hrm"], case_sensitive=False), default="hrm", help="Print out a representation of HRM for interal use")
def run(input_file_path: str, output: TextIO, optimize: bool, emit: str):  
  with open(input_file_path) as file:
    text = file.read()
    scanner = Scanner(text)
    
    if emit == "tokens":
      for token in scanner:
        print(token, file=output)
      return
    
    try:
      parser = Parser(scanner, input_file_path)
      program = list(parser.parse())
    except ParseError as err:
      print(err.message, file=sys.stderr)
      return

    if emit == "instr-repr":
      for instr in program:
        print(repr(instr), file=output)
      return

    if optimize:
      # TODO: add optimization pipeline here
      pass

    emitter = Emitter(program)
    print(emitter(), file=output)



if __name__ == "__main__":
  run()
