class OpCode:

    # Constants
    PUSH_NUMBER = "PUSH_NUMBER"
    PUSH_STRING = "PUSH_STRING"

    # Variables
    LOAD_VAR = "LOAD_VAR"
    STORE_VAR = "STORE_VAR"

    # Arithmetic
    ADD = "ADD"
    SUB = "SUB"
    MUL = "MUL"
    DIV = "DIV"

    # Comparisons
    EQ = "EQ"
    NE = "NE"

    GT = "GT"
    LT = "LT"

    GTE = "GTE"
    LTE = "LTE"

    # Logic
    AND = "AND"
    OR = "OR"

    # Flow Control
    JUMP = "JUMP"
    JUMP_IF_FALSE = "JUMP_IF_FALSE"

    # Output
    PRINT = "PRINT"

    # Stop VM
    HALT = "HALT"