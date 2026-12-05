"""
Plik z parserem i pokrewnymi metodami
"""
from src.grammar import *
from typing import NamedTuple, List
from src.lexer import token_type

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
        """Element związany z grupowaniem wykonany przez SI - jest tutaj gdzieś błąd"""
        token = self.tokens[self.current]
        if token[0] in["NUMBER", "IDENTIFIER", "BOOLEAN"]:
            self.advance()
            return Literal(token)
        if token[0] == "LPAREN":
            self.advance()
            expr = self.logic()
            token = self.tokens[self.current]
            if token[0] == "RPAREN":
                self.advance()
                return expr
            print("błąd: oczekiwano ')'")
            return Expression()
        else:
            print(f"błąd drzewa; token: {token}")
            return Expression()

    def evaluate_tree(self, top_node: Expression):
        return top_node.evaluate()
