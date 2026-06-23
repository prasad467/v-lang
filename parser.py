from lexer import *

from ast import (
    ProgramNode,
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
    BlockNode,
    ExpressionStatementNode,

    ListNode,
    IndexNode,

    SelfNode,
    PropertyAssignNode,
    ClassNode,
    ObjectNode,
    PropertyAccessNode,

    FunctionNode,
    ReturnNode
)


class Parser:

    def __init__(self, tokens):
        self.tokens = tokens
        self.position = 0

    # =========================
    # Helpers
    # =========================

    def current(self):
        return self.tokens[self.position]

    def advance(self):
        self.position += 1

    def match(self, token_type):

        if self.current().type == token_type:
            self.advance()
            return True

        return False

    def expect(self, token_type):

        token = self.current()

        if token.type != token_type:
            raise Exception(
                f"Expected {token_type}, got {token.type}"
            )

        self.advance()
        return token

    # =========================
    # Program
    # =========================

    def parse(self):

        statements = []

        while self.current().type != "EOF":

            statement = self.parse_statement()

            if statement:
                statements.append(statement)

        return ProgramNode(statements)

    # =========================
    # Statements
    # =========================

    def parse_statement(self):

        token = self.current()

        if self.match(TOKEN_BREAK):
            return BreakNode()

        if self.match(TOKEN_CONTINUE):
            return ContinueNode()

        if self.match(TOKEN_PASS):
            return PassNode()

        if token.type == "CLASS":
            return self.parse_class()

        

        if token.type == "SELF":

            target = self.parse_expression()

            if self.match("ASSIGN"):

                value = self.parse_expression()

                return PropertyAssignNode(
                    target.target,
                    target.property_name,
                    value
                )

        if token.type == "IDENTIFIER":

            if (
                self.position + 1 < len(self.tokens)
                and self.tokens[self.position + 1].type == "ASSIGN"
            ):
                return self.parse_assignment()

        if token.type == "SAY":
            return self.parse_say()

        if token.type == "IF":
            return self.parse_if()

        if token.type == "REPEAT":
            return self.parse_repeat()

        if token.type == "UNTIL":
            return self.parse_until()

        if token.type == "EACH":
            return self.parse_each()

        if token.type == "FUNC":
            return self.parse_function()

        if token.type == "RETURN":
            return self.parse_return()    

        expression = self.parse_expression()

        return ExpressionStatementNode(expression)

    # =========================
    # Assignment
    # =========================

    def parse_assignment(self):

        name = self.expect(
            "IDENTIFIER"
        ).value

        self.expect("ASSIGN")

        value = self.parse_expression()

        return AssignNode(
            name,
            value
        )

    # =========================
    # say(...)
    # =========================

    def parse_say(self):

        self.expect("SAY")
        self.expect("LPAREN")

        expression = self.parse_expression()

        self.expect("RPAREN")

        return SayNode(
            expression
        )

    # =========================
    # if (...) { }
    # =========================
    def parse_body(self):

        # Block style
        if self.current().type == "LBRACE":
            return self.parse_block()

        # Single statement style
        statement = self.parse_statement()

        return BlockNode([statement])


    def parse_if(self):

        self.expect("IF")

        self.expect("LPAREN")

        condition = self.parse_expression()

        self.expect("RPAREN")

        body = self.parse_body()

        else_body = None

        if self.match("ELSE"):
            else_body = self.parse_body()

        return IfNode(
            condition,
            body,
            else_body
        )


    def parse_repeat(self):

        self.expect("REPEAT")

        self.expect("LPAREN")

        count = self.parse_expression()

        self.expect("RPAREN")

        body = self.parse_body()

        return RepeatNode(
            count,
            body
        )

    def parse_until(self):

        self.expect("UNTIL")

        self.expect("LPAREN")

        condition = self.parse_expression()

        self.expect("RPAREN")

        body = self.parse_body()

        return UntilNode(
            condition,
            body
        )    

    def parse_each(self):

        self.expect("EACH")

        self.expect("LPAREN")

        variable = self.expect(
            "IDENTIFIER"
        ).value

        self.expect("IN")

        start = self.parse_expression()

        self.expect("DOTDOT")

        end = self.parse_expression()

        self.expect("RPAREN")

        body = self.parse_body()

        return EachNode(
            variable,
            start,
            end,
            body
        )

    def parse_function(self):

        self.expect("FUNC")

        name = self.expect(
            "IDENTIFIER"
        ).value

        self.expect("LPAREN")

        params = []

        if self.current().type != "RPAREN":

            params.append(
                self.expect(
                    "IDENTIFIER"
                ).value
            )

            while self.match("COMMA"):

                params.append(
                    self.expect(
                        "IDENTIFIER"
                    ).value
                )

        self.expect("RPAREN")

        body = self.parse_body()

        return FunctionNode(
            name,
            params,
            body
        ) 

    def parse_class(self):

        self.expect("CLASS")

        name = self.expect(
            "IDENTIFIER"
        ).value

        body = self.parse_block()

        return ClassNode(
            name,
            body
        )       

    def parse_return(self):

        self.expect("RETURN")

        value = self.parse_expression()

        return ReturnNode(value)    
    # =========================
    # Block
    # =========================

    def parse_block(self):

        self.expect("LBRACE")

        statements = []

        while (
            self.current().type != "RBRACE"
            and self.current().type != "EOF"
        ):

            statement = self.parse_statement()

            if statement:
                statements.append(statement)

        self.expect("RBRACE")

        return BlockNode(
            statements
        )

    # =========================
    # Expressions
    # =========================
   # =========================
# Expressions
# =========================

    def parse_expression(self):
        return self.parse_logical()


    # =========================
    # && ||
    # =========================

    def parse_logical(self):

        left = self.parse_comparison()

        while self.current().type in (
            "AND",
            "OR"
        ):

            operator = self.current().value

            self.advance()

            right = self.parse_comparison()

            left = BinaryOpNode(
                left,
                operator,
                right
            )

        return left
    # =========================
    # Comparisons
    # =========================

    def parse_comparison(self):

        left = self.parse_term()

        while self.current().type in (
            "EQUAL",
            "NOT_EQUAL",
            "GREATER",
            "LESS",
            "GREATER_EQUAL",
            "LESS_EQUAL"
        ):

            operator_token = self.current()

            self.advance()

            right = self.parse_term()

            left = BinaryOpNode(
                left,
                operator_token.value,
                right
            )

        return left

    # =========================
    # + -
    # =========================

    def parse_term(self):

        left = self.parse_factor()

        while self.current().type in (
            "PLUS",
            "MINUS"
        ):

            operator_token = self.current()

            self.advance()

            right = self.parse_factor()

            left = BinaryOpNode(
                left,
                operator_token.value,
                right
            )

        return left

    # =========================
    # * /
    # =========================
    def parse_factor(self):

        if self.match("MINUS"):

            value = self.parse_factor()

            return BinaryOpNode(
                NumberNode(0),
                "-",
                value
            )

        left = self.parse_primary()

        while self.current().type in (
            "STAR",
            "SLASH"
        ):

            operator_token = self.current()

            self.advance()

            right = self.parse_primary()

            left = BinaryOpNode(
                left,
                operator_token.value,
                right
            )

        return left

    # =========================
    # Primary
    # =========================

    def parse_primary(self):

        token = self.current()

        # =========================
        # Object
        # =========================

        if token.type == "LBRACE":

            self.advance()

            pairs = {}

            if self.current().type != "RBRACE":

                key = self.expect(
                    "STRING"
                ).value

                self.expect("COLON")

                value = self.parse_expression()

                pairs[key] = value

                while self.match("COMMA"):

                    key = self.expect(
                        "STRING"
                    ).value

                    self.expect("COLON")

                    value = self.parse_expression()

                    pairs[key] = value

            self.expect("RBRACE")

            return ObjectNode(pairs)

        if token.type == "LBRACKET":

            self.advance()

            items = []

            if self.current().type != "RBRACKET":

                items.append(
                    self.parse_expression()
                )

                while self.match("COMMA"):

                    items.append(
                        self.parse_expression()
                    )

            self.expect("RBRACKET")

            return ListNode(items)

        # Number

        if token.type == "NUMBER":

            self.advance()

            return NumberNode(
                token.value
            )

        # String

        if token.type == "STRING":

            self.advance()

            return StringNode(
                token.value
            )


        # self

        if token.type == "SELF":

            self.advance()

            node = SelfNode()

            while self.match("DOT"):

                property_name = self.expect(
                    "IDENTIFIER"
                ).value

                node = PropertyAccessNode(
                    node,
                    property_name
                )

            return node
        # Identifier / Function Call

        if token.type == "IDENTIFIER":

            name = token.value

            self.advance()

            if self.match("LPAREN"):

                arguments = []

                if self.current().type != "RPAREN":

                    arguments.append(
                        self.parse_expression()
                    )

                    while self.match("COMMA"):

                        arguments.append(
                            self.parse_expression()
                        )

                self.expect("RPAREN")

                return CallNode(
                    name,
                    arguments
                )

            # node = VariableNode(name)

            # while self.match("LBRACKET"):

            #     index = self.parse_expression()

            #     self.expect("RBRACKET")

            #     node = IndexNode(
            #         node,
            #         index
            #     )

            # return node
            node = VariableNode(name)

            while True:

                if self.match("LBRACKET"):

                    index = self.parse_expression()

                    self.expect("RBRACKET")

                    node = IndexNode(
                        node,
                        index
                    )

                elif self.match("DOT"):

                    property_name = self.expect(
                        "IDENTIFIER"
                    ).value

                    node = PropertyAccessNode(
                        node,
                        property_name
                    )

                else:
                    break

            return node

        # ask(...)

        if token.type == "ASK":

            self.advance()

            self.expect("LPAREN")

            arguments = []

            if self.current().type != "RPAREN":

                arguments.append(
                    self.parse_expression()
                )

            self.expect("RPAREN")

            return CallNode(
                "ask",
                arguments
            )

        # (expression)

        if token.type == "LPAREN":

            self.advance()

            expression = self.parse_expression()

            self.expect("RPAREN")

            return expression

        raise Exception(
            f"Unexpected token: {token}"
        )


def parse(tokens):

    parser = Parser(tokens)

    return parser.parse()


