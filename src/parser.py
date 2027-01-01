"""
Plik z parserem i pokrewnymi metodami
"""
from grammar import *
from typing import NamedTuple, List
from lexer import token_type

from itertools import groupby

class Parser:
    """Klasa obsługująca tworzenie drzewa AST z klas pliku grammar.py"""
    def __init__(self, tokens):
        self.tokens = tokens
        self.current = 0

    def parse(self) -> List[Node]:
        """Wywołanie procesu parsowania - zmodyfikowana wersja napisana przez SI"""
        nodes = []
        while self.current < len(self.tokens):
            if self.tokens[self.current][0] == "SEMICOLON":
                self.advance()
                continue
            nodes.append(self.statement())
        return nodes

    def advance(self):
        """Przesunięcie sę o jeden token dalej"""
        if self.current < len(self.tokens):
            self.current += 1

    def lookAhead(self):
        """sprawdzenie zawartości kolejnego tokenu bez przesuwania self.current"""
        if self.current + 1 < len(self.tokens):
            return self.tokens[self.current + 1][0]
        return None # SI zproponowało jawne dodanie tej części

    def parse_binary(self, fun, operators):
        """Szablon metody parsującej wyrażenia binarne"""
        expr = fun()
        while self.tokens[self.current][0] in operators:
            oper = self.tokens[self.current]
            self.advance()
            expr = Binary(expr, oper, fun())

        return expr

    def statement(self) -> Node:
        """metoda obsługująca stwierdzenia typu deklaracja, przypisanie itd."""
        type = self.tokens[self.current][0]
        if type in ["VAR", "LOGIC"]:
            self.advance()
            return self.declarationStatement(type)
        if type == "IDENTIFIER" and self.lookAhead() == "EQUAL":
            return self.assignmentStatement()
        if type == "IF":
            return self.ifStatement()
        if type == "WHILE":
            return self.whileStatement()
        else:
            return self.logic()

    def declarationStatement(self, type) -> Node:
        """obsługa deklaracji"""
        if self.tokens[self.current][0] == "IDENTIFIER":
            name = self.tokens[self.current][1]
            self.advance()
            if self.tokens[self.current][0] == "EQUAL":
                self.advance()
                value = self.logic()
                return DeclarationStatement(type, name, value)
            else:
                # tutaj coś o błędach
                pass
        return Node()

    def assignmentStatement(self):
        """obsługa przypisania"""
        name = self.tokens[self.current]
        self.advance()
        self.advance()
        value = self.logic()
        return AssignmentStatement(name, value)

    def printStatement(self):
        pass

    def ifStatement(self) -> Node:
        self.advance()
        condition = self.logic()
        body = []
        while self.tokens[self.current][0] != 'END':
            if self.tokens[self.current][0] == "SEMICOLON":
                self.advance()
                continue
            body.append(self.statement())
        self.advance()
        return IfStatement(condition, body)

    def whileStatement(self) -> Node:
        self.advance()
        condition = self.logic()
        body = []
        while self.tokens[self.current][0] != 'END':
            if self.tokens[self.current][0] == "SEMICOLON":
                self.advance()
                continue
            body.append(self.statement())
        self.advance()
        return WhileStatement(condition, body)

        return Node()

    def logic(self) -> Node:
        """wyrażenia logiczne"""
        return self.parse_binary(self.comparison, ["OR", "AND"])

    def comparison(self):
        """wyrażenia porównań"""
        return self.parse_binary(self.arithm, ["DEQUAL", "NEQUAL", "LEQUAL", "GEQUAL", "LESS", "GREATER"])

    def arithm(self):
        """wyrażeia sumy i różnicy"""
        return self.parse_binary(self.term, ["PLUS", "MINUS"])

    def term(self):
        """wyrażenia dzielenia i mnożenia"""
        return self.parse_binary(self.unary, ["STAR", "SLASH"])

    def unary(self):
        """wyrażeniania negacji i przeciwności"""
        if self.tokens[self.current][0] in ["NOT", "MINUS"]:
            oper = self.tokens[self.current]
            self.advance()
            return Unary(oper, self.unary())

        return self.literal()

    def literal(self) -> Node:
        """wyrażenia terminalne"""
        token = self.tokens[self.current]
        if token[0] in ["NUMBER", "IDENTIFIER", "BOOLEAN"]:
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
            return Node()

        self.advance()
        print(f"błąd drzewa; token: {token}")
        return Node()

    def evaluate_tree(self, top_nodes: List[Node]):
        """metoda inicjująca rozwiązywanie drzewa składniowego"""
        eval = Node()
        for top_node in top_nodes:
            eval = top_node.evaluate()
        return eval
