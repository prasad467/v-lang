from ast import (
    ProgramNode,
    AssignNode,
    SayNode,
    NumberNode,
    StringNode,
    VariableNode,
    BinaryOpNode,
    IfNode,
    BlockNode
)

from bytecode import OpCode


class Compiler:

    def __init__(self):

        self.code = []

    def emit(self, opcode, operand=None):

        self.code.append(
            (opcode, operand)
        )

    def compile(self, node):

        # ==================
        # Program
        # ==================

        if isinstance(node, ProgramNode):

            for stmt in node.statements:
                self.compile(stmt)

            self.emit(
                OpCode.HALT
            )

            return self.code

        # ==================
        # Block
        # ==================

        if isinstance(node, BlockNode):

            for stmt in node.statements:
                self.compile(stmt)

            return

        # ==================
        # Assignment
        # ==================

        if isinstance(node, AssignNode):

            self.compile(
                node.value
            )

            self.emit(
                OpCode.STORE_VAR,
                node.name
            )

            return

        # ==================
        # Say
        # ==================

        if isinstance(node, SayNode):

            self.compile(
                node.expression
            )

            self.emit(
                OpCode.PRINT
            )

            return

        # ==================
        # Number
        # ==================

        if isinstance(node, NumberNode):

            self.emit(
                OpCode.PUSH_NUMBER,
                node.value
            )

            return

        # ==================
        # String
        # ==================

        if isinstance(node, StringNode):

            self.emit(
                OpCode.PUSH_STRING,
                node.value
            )

            return

        # ==================
        # Variable
        # ==================

        if isinstance(node, VariableNode):

            self.emit(
                OpCode.LOAD_VAR,
                node.name
            )

            return

        # ==================
        # Binary Operations
        # ==================

        if isinstance(node, BinaryOpNode):

            self.compile(node.left)
            self.compile(node.right)

            if node.operator == "+":
                self.emit(OpCode.ADD)

            elif node.operator == "-":
                self.emit(OpCode.SUB)

            elif node.operator == "*":
                self.emit(OpCode.MUL)

            elif node.operator == "/":
                self.emit(OpCode.DIV)

            elif node.operator == "==":
                self.emit(OpCode.EQ)

            elif node.operator == "!=":
                self.emit(OpCode.NE)

            elif node.operator == ">":
                self.emit(OpCode.GT)

            elif node.operator == "<":
                self.emit(OpCode.LT)

            elif node.operator == ">=":
                self.emit(OpCode.GTE)

            elif node.operator == "<=":
                self.emit(OpCode.LTE)

            return

        # ==================
        # IF
        # ==================

        if isinstance(node, IfNode):

            self.compile(
                node.condition
            )

            jump_false_pos = len(
                self.code
            )

            self.emit(
                OpCode.JUMP_IF_FALSE,
                None
            )

            self.compile(
                node.body
            )

            if node.else_body:

                jump_end_pos = len(
                    self.code
                )

                self.emit(
                    OpCode.JUMP,
                    None
                )

                self.code[
                    jump_false_pos
                ] = (
                    OpCode.JUMP_IF_FALSE,
                    len(self.code)
                )

                self.compile(
                    node.else_body
                )

                self.code[
                    jump_end_pos
                ] = (
                    OpCode.JUMP,
                    len(self.code)
                )

            else:

                self.code[
                    jump_false_pos
                ] = (
                    OpCode.JUMP_IF_FALSE,
                    len(self.code)
                )

            return