from lexer import tokenize
from parser import parse
from runtime import execute


def run_file(filename):

    with open(filename, "r") as file:
        source = file.read()

    print("\nSOURCE CODE:")
    print(source)

    tokens = tokenize(source)

    print("\nTOKENS:")
    print(tokens)

    ast = parse(tokens)

    print("\nAST:")
    print(ast)

    print("\nOUTPUT:")
    execute(ast)

run_file("examples/hello.v")