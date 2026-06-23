from lexer import tokenize
from parser import parse

from compiler import Compiler
from vm import VM


def run_file(filename):

    with open(filename) as f:
        source = f.read()

    tokens = tokenize(source)

    ast = parse(tokens)

    compiler = Compiler()

    bytecode = compiler.compile(ast)

    print("\nBYTECODE:\n")

    for i, instruction in enumerate(bytecode):

        print(
            i,
            instruction
        )

    print("\nOUTPUT:\n")

    vm = VM()

    vm.run(bytecode)


run_file(
    "examples/hello.v"
)