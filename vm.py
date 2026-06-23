from bytecode import OpCode


class VM:

    def __init__(self):

        self.stack = []

        self.variables = {}

    def run(self, code):

        ip = 0

        while ip < len(code):

            opcode, operand = code[ip]

            # =================
            # PUSH
            # =================

            if opcode == OpCode.PUSH_NUMBER:

                self.stack.append(
                    operand
                )

            elif opcode == OpCode.PUSH_STRING:

                self.stack.append(
                    operand
                )

            # =================
            # Variables
            # =================

            elif opcode == OpCode.STORE_VAR:

                value = self.stack.pop()

                self.variables[
                    operand
                ] = value

            elif opcode == OpCode.LOAD_VAR:

                self.stack.append(
                    self.variables.get(
                        operand
                    )
                )

            # =================
            # Arithmetic
            # =================

            elif opcode == OpCode.ADD:

                b = self.stack.pop()
                a = self.stack.pop()

                self.stack.append(a + b)

            elif opcode == OpCode.SUB:

                b = self.stack.pop()
                a = self.stack.pop()

                self.stack.append(a - b)

            elif opcode == OpCode.MUL:

                b = self.stack.pop()
                a = self.stack.pop()

                self.stack.append(a * b)

            elif opcode == OpCode.DIV:

                b = self.stack.pop()
                a = self.stack.pop()

                self.stack.append(a / b)

            # =================
            # Comparisons
            # =================

            elif opcode == OpCode.EQ:

                b = self.stack.pop()
                a = self.stack.pop()

                self.stack.append(
                    a == b
                )

            elif opcode == OpCode.NE:

                b = self.stack.pop()
                a = self.stack.pop()

                self.stack.append(
                    a != b
                )

            elif opcode == OpCode.GT:

                b = self.stack.pop()
                a = self.stack.pop()

                self.stack.append(
                    a > b
                )

            elif opcode == OpCode.LT:

                b = self.stack.pop()
                a = self.stack.pop()

                self.stack.append(
                    a < b
                )

            elif opcode == OpCode.GTE:

                b = self.stack.pop()
                a = self.stack.pop()

                self.stack.append(
                    a >= b
                )

            elif opcode == OpCode.LTE:

                b = self.stack.pop()
                a = self.stack.pop()

                self.stack.append(
                    a <= b
                )

            # =================
            # Jumps
            # =================

            elif opcode == OpCode.JUMP:

                ip = operand
                continue

            elif opcode == OpCode.JUMP_IF_FALSE:

                value = self.stack.pop()

                if not value:

                    ip = operand
                    continue

            # =================
            # Print
            # =================

            elif opcode == OpCode.PRINT:

                print(
                    self.stack.pop()
                )

            # =================
            # Halt
            # =================

            elif opcode == OpCode.HALT:

                break

            ip += 1