"""
Ten plik zawiera szkice klas wyrażeń gramatyki na podstawie której będzie działał
interpreter. Na ten moment nie mają one działać. Możliwe że usunę wszytkie te metody, więc lepiej się 
do nich zanadto nie przywiązywać.
"""
from abc import ABC
from typing import NamedTuple

"""
Pomyśl o tym aby przemieścić część pól do klasy bazowej
"""

class Expression(ABC):
    def __init__(self, *args, **kwargs):
        super().__init__()
    def evaluate(self) -> float | bool | None:
        pass

class Literal(Expression):
    def __init__(self, token : tuple[str, str]):
        super().__init__()
        self.token = token
    def evaluate(self):
        if self.token[0] == "NUMBER":
            return float(self.token[1])
        elif self.token[0] == "BOOL":
            value = self.token[1]
            if value == "true":
                return True
            if value == "false":
                return False

class Unary(Expression):
    def __init__(self, operator : tuple[str, str], expr : Expression):
        super().__init__()
        self.operator = operator
        self.expr = expr
    def evaluate(self):
        result = self.expr.evaluate()
        if self.operator[1] == "MINUS":
            if isinstance(result, float):
                return (-1) * result
        elif self.operator[1] == "NOT":
            if isinstance(result, bool):
                return not result

class Binary(Expression):
    def __init__(self, expr1 : Expression, operator : tuple[str, str], expr2 : Expression): 
    # zastanów się nad typem operatora
        super().__init__()
        self.operator = operator
        self.left_expr = expr1
        self.rigth_expr = expr2
    def evaluate(self):
        left_result = self.left_expr.evaluate()
        right_result = self.rigth_expr.evaluate() 
        # logiczne
        if self.operator[1] == "AND":
            if isinstance(left_result, bool) and isinstance(right_result, bool):
                return left_result and right_result
        if self.operator[1] == "OR":
            if isinstance(left_result, bool) and isinstance(right_result, bool):
                return left_result or right_result
        # porównania
        if self.operator[1] == "NEQUAL": # uwzględnij logiczne!!!
            if isinstance(left_result, float) and isinstance(right_result, float):
                return left_result != right_result
        if self.operator[1] == "DEQUAL":
            if isinstance(left_result, float) and isinstance(right_result, float):
                return left_result == right_result
        if self.operator[1] == "GEQUAL":
            if isinstance(left_result, float) and isinstance(right_result, float):
                return left_result >= right_result
        if self.operator[1] == "LEQUAL":
            if isinstance(left_result, float) and isinstance(right_result, float):
                return left_result <= right_result
        if self.operator[1] == "LESS":
            if isinstance(left_result, float) and isinstance(right_result, float):
                return left_result < right_result
        if self.operator[1] == "GREATER":
            if isinstance(left_result, float) and isinstance(right_result, float):
                return left_result > right_result

        # arytmetyka
        if self.operator[1] == "MINUS":
            if isinstance(left_result, float) and isinstance(right_result, float):
                return left_result - right_result
        if self.operator[1] == "PLUS":
            if isinstance(left_result, float) and isinstance(right_result, float):
                return left_result + right_result
        if self.operator[1] == "SLASH":
            if isinstance(left_result, float) and isinstance(right_result, float):
                return left_result / right_result
        if self.operator[1] == "STAR":
            if isinstance(left_result, float) and isinstance(right_result, float):
                return left_result * right_result

class Group(Expression):
    def __init__(self, expr : Expression):
        super().__init__()
        self.expr = expr
    def evaluate(self):
        return self.expr.evaluate()