# ======================================
# V Language Lexer
# ======================================

# Keywords
TOKEN_SAY = "SAY"
TOKEN_ASK = "ASK"

TOKEN_IF = "IF"
TOKEN_ELSE = "ELSE"

TOKEN_REPEAT = "REPEAT"
TOKEN_SELF = "SELF"


TOKEN_UNTIL = "UNTIL"
TOKEN_EACH = "EACH"
TOKEN_IN = "IN"
TOKEN_DOTDOT = "DOTDOT"

TOKEN_COLON = "COLON"
TOKEN_DOT = "DOT"

TOKEN_BREAK = "BREAK"
TOKEN_CONTINUE = "CONTINUE"
TOKEN_PASS = "PASS"

TOKEN_CLASS = "CLASS"
TOKEN_FUNC = "FUNC"
TOKEN_RETURN = "RETURN"

TOKEN_MAIN = "MAIN"

# Data
TOKEN_IDENTIFIER = "IDENTIFIER"
TOKEN_NUMBER = "NUMBER"
TOKEN_STRING = "STRING"

# Operators
TOKEN_ASSIGN = "ASSIGN"

TOKEN_PLUS = "PLUS"
TOKEN_MINUS = "MINUS"
TOKEN_STAR = "STAR"
TOKEN_SLASH = "SLASH"

# Comparisons
TOKEN_EQUAL = "EQUAL"
TOKEN_NOT_EQUAL = "NOT_EQUAL"

TOKEN_GREATER = "GREATER"
TOKEN_LESS = "LESS"


TOKEN_GREATER_EQUAL = "GREATER_EQUAL"
TOKEN_LESS_EQUAL = "LESS_EQUAL"
TOKEN_AND = "AND"
TOKEN_OR = "OR"
TOKEN_NOT = "NOT"

# Symbols
TOKEN_LPAREN = "LPAREN"
TOKEN_RPAREN = "RPAREN"

TOKEN_LBRACE = "LBRACE"
TOKEN_RBRACE = "RBRACE"

TOKEN_LBRACKET = "LBRACKET"
TOKEN_RBRACKET = "RBRACKET"

TOKEN_COMMA = "COMMA"
TOKEN_SEMICOLON = "SEMICOLON"

TOKEN_EOF = "EOF"


class Token:
    def __init__(self, token_type, value):
        self.type = token_type
        self.value = value

    def __repr__(self):
        return f"{self.type}:{self.value}"


KEYWORDS = {
    "say": TOKEN_SAY,
    "ask": TOKEN_ASK,
    "self": TOKEN_SELF,

    "if": TOKEN_IF,
    "else": TOKEN_ELSE,

    "repeat": TOKEN_REPEAT,
    "until": TOKEN_UNTIL,

    "break": TOKEN_BREAK,
    "continue": TOKEN_CONTINUE,
    "pass": TOKEN_PASS,

    "each": TOKEN_EACH,
    "in": TOKEN_IN,
    "class": TOKEN_CLASS,
    "func": TOKEN_FUNC,
    "return": TOKEN_RETURN,

    "main": TOKEN_MAIN,
}


def tokenize(source):

    tokens = []
    i = 0

    while i < len(source):

        char = source[i]

        # Skip whitespace
        if char.isspace():
            i += 1
            continue

        # =====================
        # Strings
        # =====================
        if char == '"':
            i += 1
            start = i

            while i < len(source) and source[i] != '"':
                i += 1

            value = source[start:i]

            tokens.append(Token(TOKEN_STRING, value))

            i += 1
            continue

        # =====================
        # Numbers
        # =====================
        if char.isdigit():

            start = i

            while i < len(source) and source[i].isdigit():
                i += 1

            value = int(source[start:i])

            tokens.append(Token(TOKEN_NUMBER, value))

            continue

        # =====================
        # Identifiers / Keywords
        # =====================
        if char.isalpha() or char == "_":

            start = i

            while (
                i < len(source)
                and (
                    source[i].isalnum()
                    or source[i] == "_"
                )
            ):
                i += 1

            value = source[start:i]

            token_type = KEYWORDS.get(
                value,
                TOKEN_IDENTIFIER
            )

            tokens.append(Token(token_type, value))

            continue

        # =====================
        # :=
        # =====================
        if source[i:i+2] == ":=":
            tokens.append(Token(TOKEN_ASSIGN, ":="))
            i += 2
            continue

        # =====================
        # ==
        # =====================
        if source[i:i+2] == "==":
            tokens.append(Token(TOKEN_EQUAL, "=="))
            i += 2
            continue

        # =====================
        # !=
        # =====================
        if source[i:i+2] == "!=":
            tokens.append(Token(TOKEN_NOT_EQUAL, "!="))
            i += 2
            continue

        # =====================
        # >=
        # =====================
        if source[i:i+2] == ">=":
            tokens.append(Token(TOKEN_GREATER_EQUAL, ">="))
            i += 2
            continue

        # =====================
        # <=
        # =====================
        if source[i:i+2] == "<=":
            tokens.append(Token(TOKEN_LESS_EQUAL, "<="))
            i += 2
            continue

        # &&
        if source[i:i+2] == "&&":
            tokens.append(Token(TOKEN_AND, "&&"))
            i += 2
            continue

        # ||
        if source[i:i+2] == "||":
            tokens.append(Token(TOKEN_OR, "||"))
            i += 2
            continue    

        # =====================
        # ..
        # =====================

        if source[i:i+2] == "..":
            tokens.append(Token(TOKEN_DOTDOT, ".."))
            i += 2
            continue

        if char == ":":
            tokens.append(
                Token(TOKEN_COLON, ":")
            )
            i += 1
            continue

        if char == ".":
            tokens.append(
                Token(TOKEN_DOT, ".")
            )
            i += 1
            continue   
                # =====================
        # Single-char tokens
        # =====================

        if char == "+":
            tokens.append(Token(TOKEN_PLUS, "+"))

        elif char == "-":
            tokens.append(Token(TOKEN_MINUS, "-"))

        elif char == "*":
            tokens.append(Token(TOKEN_STAR, "*"))

        elif char == "/":
            tokens.append(Token(TOKEN_SLASH, "/"))

        elif char == ">":
            tokens.append(Token(TOKEN_GREATER, ">"))

        elif char == "<":
            tokens.append(Token(TOKEN_LESS, "<"))

        elif char == "!":
            tokens.append(Token(TOKEN_NOT, "!"))    

        elif char == "(":
            tokens.append(Token(TOKEN_LPAREN, "("))

        elif char == ")":
            tokens.append(Token(TOKEN_RPAREN, ")"))

        elif char == "{":
            tokens.append(Token(TOKEN_LBRACE, "{"))

        elif char == "}":
            tokens.append(Token(TOKEN_RBRACE, "}"))

        elif char == "[":
            tokens.append(
                Token(
                    TOKEN_LBRACKET,
                    "["
                )
            )

        elif char == "]":
            tokens.append(
                Token(
                    TOKEN_RBRACKET,
                    "]"
                )
            )    

        elif char == ",":
            tokens.append(Token(TOKEN_COMMA, ","))

        elif char == ";":
            tokens.append(Token(TOKEN_SEMICOLON, ";"))

        else:
            raise Exception(
                f"Unknown character: {char}"
            )

        i += 1

    tokens.append(Token(TOKEN_EOF, "EOF"))

    return tokens