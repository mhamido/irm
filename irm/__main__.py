from typing import Optional
import click
from traitlets import default
from .emitter import Emitter
from .parser import ParseError, Parser
from .scanner import Scanner

@click.command()
@click.argument("input_file_path", type=str, required=True)
@click.option("-o", "--output", type=str, default=None, help="Path to the output file")
@click.option("-O", "--optimize", is_flag=True, default=True, help="Turn on optimizations")
@click.option("--emit", type=click.Choice(["tokens", "instr-repr", "hrm"]), default="hrm")
def run(input_file_path: str, output: Optional[str], optimize: bool, emit: str):
  output = output or input_file_path

  with open(input_file_path) as file:
    text = file.read()
    scanner = Scanner(text)
    parser = Parser(scanner, input_file_path)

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
  run()
