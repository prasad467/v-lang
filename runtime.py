import random
import math
import time
from datetime import datetime
import sys

from ast import (
    ProgramNode,
    BlockNode,
    SayNode,
    AssignNode,
    IfNode,
    RepeatNode,
    UntilNode,
    BreakNode,
    ContinueNode,
    PassNode,
    EachNode,

    VariableNode,
    NumberNode,
    StringNode,

    BinaryOpNode,
    CallNode,

    ListNode,
    IndexNode,


    ObjectNode,
    PropertyAccessNode,

    FunctionNode,
    ReturnNode,
    ClassNode,
    SelfNode,
    PropertyAssignNode,

    ExpressionStatementNode
)

classes = {}

functions = {}

variables = {}

current_instance = None

class ReturnException(Exception):

    def __init__(self,value):
        self.value = value

class BreakException(Exception):
    pass


class ContinueException(Exception):
    pass
# =====================================
# Expression Evaluation
# =====================================

def evaluate(node):

    global current_instance

    if isinstance(node, SelfNode):
        return current_instance 
    # Numbers
    if isinstance(node, NumberNode):
        return node.value

    # Strings
    if isinstance(node, StringNode):
        return node.value

    # Variables
    if isinstance(node, VariableNode):
        return variables.get(node.name)

    # Binary Operations
    if isinstance(node, BinaryOpNode):

        left = evaluate(node.left)
        right = evaluate(node.right)

        # Arithmetic
        # Logical


        if node.operator == "+":
            return left + right

        if node.operator == "-":
            return left - right

        if node.operator == "*":
            return left * right

        if node.operator == "/":
            return left / right

        # Comparisons

        if node.operator == "==":
            return left == right

        if node.operator == "!=":
            return left != right

        if node.operator == ">":
            return left > right

        if node.operator == "<":
            return left < right

        if node.operator == ">=":
            return left >= right

        if node.operator == "<=":
            return left <= right

        if node.operator == "&&":
            return left and right

        if node.operator == "||":
            return left or right  
   # =========================
# List
# =========================

    if isinstance(node, ListNode):

        return [
            evaluate(item)
            for item in node.elements
        ]


    # =========================
    # Indexing
    # =========================

    if isinstance(node, IndexNode):

        collection = evaluate(
            node.target
        )

        index = evaluate(
            node.index
        )

        return collection[index]

    # =========================
    # Object
    # =========================

    if isinstance(node, ObjectNode):

        result = {}

        for key, value in node.pairs.items():

            result[key] = evaluate(value)

        return result 

    # =========================
    # Property Access
    # =========================

    if isinstance(node, PropertyAccessNode):

        obj = evaluate(
            node.target
        )

        return obj[
            node.property_name
        ]       

   


    # Function Calls
    if isinstance(node, CallNode):

        
        if node.name in functions:

            func = functions[node.name]

            old_variables = variables.copy()

            for param,arg in zip(
                func.params,
                node.arguments
            ):

                variables[param] = evaluate(arg)

            try:

                execute(func.body)

            except ReturnException as ret:

                variables.clear()
                variables.update(
                    old_variables
                )

                return ret.value

            variables.clear()
            variables.update(
                old_variables
            )

            return None
    
        if node.name in classes:

            class_def = classes[node.name]

            instance = {}

            for statement in class_def.body.statements:

                if isinstance(
                    statement,
                    AssignNode
                ):

                    instance[
                        statement.name
                    ] = evaluate(
                        statement.value
                    )

            old_instance = current_instance

            current_instance = instance

            for statement in class_def.body.statements:

                if (
                    isinstance(
                        statement,
                        FunctionNode
                    )
                    and statement.name == "init"
                ):

                    old_variables = variables.copy()

                    for param, arg in zip(
                        statement.params,
                        node.arguments
                    ):

                        variables[param] = evaluate(arg)

                    execute(
                        statement.body
                    )

                    variables.clear()
                    variables.update(
                        old_variables
                    )

            current_instance = old_instance

            return instance

        args = [evaluate(arg) for arg in node.arguments]

        if node.name == "ask":
            prompt = args[0] if args else ""
            return input(prompt)

        if node.name == "int":
            return int(args[0])

        if node.name == "float":
            return float(args[0])

        if node.name == "str":
            return str(args[0])

        if node.name == "bool":
            return bool(args[0])

        if node.name == "len":
            return len(args[0])

        if node.name == "upper":
            return str(args[0]).upper()

        if node.name == "lower":
            return str(args[0]).lower()

        if node.name == "trim":
            return str(args[0]).strip()

        if node.name == "replace":
            return str(args[0]).replace(
                str(args[1]),
                str(args[2])
            )

        if node.name == "split":
            return str(args[0]).split(
                str(args[1])
            )

        if node.name == "startswith":
            return str(args[0]).startswith(
                str(args[1])
            )

        if node.name == "endswith":
            return str(args[0]).endswith(
                str(args[1])
            )

        if node.name == "random":

            if len(args) == 0:
                return random.random()

            return random.randint(
                int(args[0]),
                int(args[1])
            )

        if node.name == "now":
            return datetime.now().strftime(
                "%Y-%m-%d %H:%M:%S"
            )

        if node.name == "timestamp":
            return int(time.time())

        if node.name == "type":

            value = args[0]

            if isinstance(value, int):
                return "number"

            if isinstance(value, float):
                return "float"

            if isinstance(value, str):
                return "string"

            if isinstance(value, bool):
                return "bool"

            if isinstance(value, list):
                return "list"

            return "unknown"

        if node.name == "abs":
            return abs(args[0])

        if node.name == "max":
            return max(args)

        if node.name == "min":
            return min(args)

        if node.name == "round":
            return round(args[0])

        if node.name == "pow":
            return pow(args[0], args[1])

        if node.name == "sqrt":
            return math.sqrt(args[0])

        if node.name == "sleep":
            time.sleep(args[0] / 1000)

        if node.name == "exit":
            sys.exit()

        if node.name == "maybe":
            if len(node.arguments) == 0:
                return random.choice([True, False])

            chance = evaluate(node.arguments[0])

            return random.randint(1,100) <= chance

        if node.name == "between":

            value = evaluate(node.arguments[0])
            low = evaluate(node.arguments[1])
            high = evaluate(node.arguments[2])

            return low <= value <= high

        if node.name == "clamp":

            value = evaluate(node.arguments[0])
            low = evaluate(node.arguments[1])
            high = evaluate(node.arguments[2])

            return max(low,min(value,high))

        if node.name == "choose":

            values = [
                evaluate(arg)
                for arg in node.arguments
            ]

            return random.choice(values)

        if node.name == "watch":

            value = evaluate(
                node.arguments[0]
            )

            print("[WATCH]", value)

            return value

        if node.name == "append":

            lst = evaluate(
                node.arguments[0]
            )

            value = evaluate(
                node.arguments[1]
            )

            lst.append(value)

            return lst

        if node.name == "remove":

            lst = evaluate(
                node.arguments[0]
            )

            value = evaluate(
                node.arguments[1]
            )

            lst.remove(value)

            return lst

        return None


# =====================================
# Statement Execution
# =====================================

def execute(node):

    if isinstance(node, PropertyAssignNode):

        obj = evaluate(
            node.target
        )

        obj[
            node.property_name
        ] = evaluate(
            node.value
        )

        return

    if isinstance(node, ClassNode):

        classes[node.name] = node

        return

    if isinstance(node, FunctionNode):

        functions[node.name] = node

        return

    if isinstance(node, ReturnNode):

        value = evaluate(
            node.value
        )

        raise ReturnException(
            value
        )    

    # Program
    if isinstance(node, ProgramNode):

        for statement in node.statements:
            execute(statement)

        return

    # Block
    if isinstance(node, BlockNode):

        for statement in node.statements:
            execute(statement)

        return

    if isinstance(node, BreakNode):
        raise BreakException()

    if isinstance(node, ContinueNode):
        raise ContinueException()

    if isinstance(node, PassNode):
        return    

    # Assignment
    if isinstance(node, AssignNode):

        variables[node.name] = evaluate(node.value)

        return

    # say(...)
    if isinstance(node, SayNode):

        print(evaluate(node.expression))

        return

    # if(...)
    if isinstance(node, IfNode):

        condition = evaluate(node.condition)

        if condition:

            execute(node.body)

        elif node.else_body:

            execute(node.else_body)

        return

    # repeat(...)
    if isinstance(node, RepeatNode):

        count = evaluate(node.count)

        for _ in range(count):

            try:
                execute(node.body)

            except ContinueException:
                continue

            except BreakException:
                break

        return

    # until(condition)

    if isinstance(node, UntilNode):
        while not evaluate(node.condition):

            try:
                execute(node.body)

            except ContinueException:
                continue

            except BreakException:
                break

        return


    # each(i in 1..10)

    if isinstance(node, EachNode):

        start = evaluate(
            node.start
        )

        end = evaluate(
            node.end
        )

        for value in range(start,end+1):

            variables[node.variable] = value

            try:
                execute(node.body)

            except ContinueException:
                continue

            except BreakException:
                break

        return

    # Expression statement
    if isinstance(node, ExpressionStatementNode):

        evaluate(node.expression)

        return