# =========================
# Base Node
# =========================

class Node:
    pass


# =========================
# Program
# =========================

class ProgramNode(Node):
    def __init__(self, statements):
        self.statements = statements

    def __repr__(self):
        return f"ProgramNode({self.statements})"


# =========================
# Statements
# =========================

class SayNode(Node):
    def __init__(self, expression):
        self.expression = expression

    def __repr__(self):
        return f"SayNode({self.expression})"


class AskNode(Node):
    def __init__(self, prompt):
        self.prompt = prompt

    def __repr__(self):
        return f"AskNode({self.prompt})"


class AssignNode(Node):
    def __init__(self, name, value):
        self.name = name
        self.value = value

    def __repr__(self):
        return f"AssignNode({self.name}, {self.value})"


class IfNode(Node):
    def __init__(self, condition, body, else_body=None):
        self.condition = condition
        self.body = body
        self.else_body = else_body

    def __repr__(self):
        return (
            f"IfNode("
            f"condition={self.condition}, "
            f"body={self.body}, "
            f"else_body={self.else_body})"
        )


class RepeatNode(Node):
    def __init__(self, count, body):
        self.count = count
        self.body = body

    def __repr__(self):
        return f"RepeatNode(count={self.count}, body={self.body})"

class ClassNode(Node):

    def __init__(self, name, body):
        self.name = name
        self.body = body

    def __repr__(self):
        return (
            f"ClassNode("
            f"{self.name}, "
            f"{self.body})"
        ) 


class FunctionNode(Node):
    def __init__(self, name, params, body):
        self.name = name
        self.params = params
        self.body = body

    def __repr__(self):
        return (
            f"FunctionNode("
            f"{self.name}, "
            f"{self.params}, "
            f"{self.body})"
        )


class ReturnNode(Node):
    def __init__(self, value):
        self.value = value

    def __repr__(self):
        return f"ReturnNode({self.value})"


class BreakNode(Node):

    def __repr__(self):
        return "BreakNode()"


class ContinueNode(Node):

    def __repr__(self):
        return "ContinueNode()"


class PassNode(Node):

    def __repr__(self):
        return "PassNode()"
# =========================
# Expressions
# =========================

class VariableNode(Node):
    def __init__(self, name):
        self.name = name

    def __repr__(self):
        return f"VariableNode({self.name})"


class NumberNode(Node):
    def __init__(self, value):
        self.value = value

    def __repr__(self):
        return f"NumberNode({self.value})"


class StringNode(Node):
    def __init__(self, value):
        self.value = value

    def __repr__(self):
        return f"StringNode({repr(self.value)})"


class BinaryOpNode(Node):
    def __init__(self, left, operator, right):
        self.left = left
        self.operator = operator
        self.right = right

    def __repr__(self):
        return (
            f"BinaryOpNode("
            f"{self.left}, "
            f"'{self.operator}', "
            f"{self.right})"
        )


class CallNode(Node):
    def __init__(self, name, arguments):
        self.name = name
        self.arguments = arguments

    def __repr__(self):
        return f"CallNode({self.name}, {self.arguments})"

class BlockNode(Node):
    def __init__(self, statements):
        self.statements = statements

    def __repr__(self):
        return f"BlockNode({self.statements})"

class ExpressionStatementNode(Node):
    def __init__(self, expression):
        self.expression = expression

    def __repr__(self):
        return f"ExpressionStatementNode({self.expression})"   

class ListNode(Node):
    def __init__(self, elements):
        self.elements = elements

    def __repr__(self):
        return f"ListNode({self.elements})"


class IndexNode(Node):
    def __init__(self, target, index):
        self.target = target
        self.index = index

    def __repr__(self):
        return f"IndexNode({self.target}, {self.index})"                     

class UntilNode(Node):

    def __init__(self, condition, body):
        self.condition = condition
        self.body = body

    def __repr__(self):
        return f"UntilNode({self.condition}, {self.body})"


class EachNode(Node):

    def __init__(self, variable, start, end, body):
        self.variable = variable
        self.start = start
        self.end = end
        self.body = body

    def __repr__(self):
        return (
            f"EachNode("
            f"{self.variable}, "
            f"{self.start}, "
            f"{self.end}, "
            f"{self.body})"
        )


class ObjectNode(Node):

    def __init__(self, pairs):
        self.pairs = pairs

    def __repr__(self):
        return f"ObjectNode({self.pairs})"

class PropertyAccessNode(Node):

    def __init__(self, target, property_name):
        self.target = target
        self.property_name = property_name

    def __repr__(self):
        return (
            f"PropertyAccessNode("
            f"{self.target}, "
            f"{self.property_name})"
        )        

class SelfNode(Node):

    def __repr__(self):
        return "SelfNode()"        

class PropertyAssignNode(Node):

    def __init__(
        self,
        target,
        property_name,
        value
    ):
        self.target = target
        self.property_name = property_name
        self.value = value

    def __repr__(self):
        return (
            f"PropertyAssignNode("
            f"{self.target}, "
            f"{self.property_name}, "
            f"{self.value})"
        )        