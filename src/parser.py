"""
Plik z parserem i pokrewnymi metodami
"""
from grammar import *
from typing import NamedTuple, List
from interpreter import token_type

class Parser:
    def __init__(self, tokens):
        self.tokens = tokens
        self.current = 0

    def parse(self) -> Expression:
        return self.logic()

    def advance(self):
        if self.current < len(self.tokens) - 1:
            self.current += 1

    def parse_binary(self, fun, operators):
        expr = fun()
        while self.tokens[self.current][0] in operators:
            oper = self.tokens[self.current]
            self.advance()
            expr = Binary(expr, oper, fun())

        return expr

    def logic(self):
        return self.parse_binary(self.comparison, ["OR", "AND"])

    def comparison(self):
        return self.parse_binary(self.arithm, ["DEQUAL", "NEQUAL", "LEQUAL", "GEQUAL", "LESS", "GREATER"])

    def arithm(self):
        return self.parse_binary(self.term, ["PLUS", "MINUS"])

    def term(self):
        return self.parse_binary(self.unary, ["STAR", "SLASH"])

    def unary(self):
        if self.tokens[self.current][0] in ["NOT", "MINUS"]:
            oper = self.tokens[self.current]
            self.advance()
            return Unary(oper, self.unary())

        return self.literal()

    def literal(self) -> Expression:
        """Element związany z grupowaniem wykonany przez SI"""
        token = self.tokens[self.current]
        if token[0] in["NUMBER", "IDENTIFIER"]:
            self.advance()
            return Literal(token)
        if token[0] == "LPAREN":
            self.advance()
            expr = self.logic()
            token = self.tokens[self.current]
            if token[0] == "RPAREN":
                self.advance()
                return Group(expr)
            print("błąd: oczekiwano ')'")
            return Expression()
        else:
            print(f"błąd drzewa; token: {token}")
            return Expression()


    def print_ast(self, node: Expression, indent: str = "") -> None:
        """Napisane przez SI - na potrzeby testów"""
        if isinstance(node, Literal):
            print(f"{indent}Literal({node.value!r})")
        elif isinstance(node, Group):
            print(f"{indent}Group")
            self.print_ast(node.expr, indent + "  ")
        elif isinstance(node, Unary):
            op_type, op_lexeme = node.operator
            print(f"{indent}Unary({op_type}: {op_lexeme!r})")
            self.print_ast(node.expr, indent + "  ")
        elif isinstance(node, Binary):
            op_type, op_lexeme = node.operator
            print(f"{indent}Binary({op_type}: {op_lexeme!r})")
            self.print_ast(node.left_expr, indent + "  ")
            self.print_ast(node.rigth_expr, indent + "  ")