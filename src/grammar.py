"""
Ten plik zawiera klasy wyrażeń gramatyki. Jest jeszcze niepełny i część z klas może nie działać w pełni poprawnie
"""
from abc import ABC

workspace = {}

class Node(ABC):
    """Klasa bazowa po której dziedziczą wszystkie klasy wyrażeń dostępnych w języku"""
    def __init__(self, *args, **kwargs):
        super().__init__()
    def evaluate(self) -> float | bool | None:
        pass

class DeclarationStatement(Node):
    """Klasa obsługująca deklarację zmiennej"""
    def __init__(self, type, name, value):
        super().__init__(type)
        self.value = value
        self.name = name
        self.type = type
    def evaluate(self):
        evValue = self.value.evaluate()
        if ((self.type == "VAR" and not isinstance(evValue, float)) or
            (self.type == "BOOLEAN" and not isinstance(evValue, bool))):
            print("TYPE ERROR")
        workspace[self.name] = evValue
        return evValue

class AssignmentStatement(Node):
    """Klasa obsługująca przypisanie zmiennej nowej wartości"""
    def __init__(self, name, newValue):
        super().__init__()
        self.newValue = newValue
        self.name = name[1]
    def evaluate(self):
        evValue = self.newValue.evaluate()
        if self.name not in workspace:
            print("ASSIGNMENT ERROR", self.name)
            return -1
        else:
            workspace[self.name] = evValue
            return evValue

class IfStatement(Node):
    """Klasa obsługująca wyrażenia warunkowe"""
    def __init__(self, condition, body):
        super().__init__()
        self.condition = condition
        self.body = body
    def evaluate(self):
        condEval = self.condition.evaluate()
        if condEval:
            eval = None
            for statement in self.body:
                eval = statement.evaluate()
            return eval
        else:
            return condEval

class WhileStatement(Node):
    """Klasa obsługująca pętle while - nie działa"""
    def __init__(self, condition, body):
        super().__init__()
        self.condition = condition
        self.body = body
    def evaluate(self):
        condEval = self.condition.evaluate()
        eval = None
        if condEval == False:
            return False
        while condEval:
            condEval = self.condition.evaluate()
            eval = None
            for statement in self.body:
                eval = statement.evaluate()
        else:
            return eval

class Literal(Node):
    """Klasa obsługująca wyrażenia terminalne - liczby, wartości logiczne, identyfikatory"""
    def __init__(self, token : tuple[str, str]):
        super().__init__()
        self.token = token
    def evaluate(self):
        if self.token[0] == "NUMBER":
            return float(self.token[1]) # aż do rozwiązania drzewa wartość tokenu nie jest liczbą
        elif self.token[0] == "BOOLEAN": # nie jestem pewien czy tak powinno być
            value = self.token[1]
            if value == "true":
                return True
            if value == "false":
                return False
        elif self.token[0] == "IDENTIFIER":
            return workspace[self.token[1]]

class Unary(Node):
    """Klasa obsługująca wyrażenia unarne"""
    def __init__(self, operator : tuple[str, str], expr : Node):
        super().__init__()
        self.operator = operator
        self.expr = expr
    def evaluate(self):
        result = self.expr.evaluate()
        if self.operator[0] == "MINUS":
            if isinstance(result, float):
                return (-1) * result
        elif self.operator[0] == "NOT":
            if isinstance(result, bool):
                return not result

class Binary(Node):
    """Klasa obsługująca wyrażenia binarne"""
    def __init__(self, expr1 : Node, operator : tuple[str, str], expr2 : Node): 
    # zastanów się nad typem operatora
        super().__init__()
        self.operator = operator
        self.left_expr = expr1
        self.rigth_expr = expr2
    def evaluate(self):
        left_result = self.left_expr.evaluate()
        right_result = self.rigth_expr.evaluate() 
        # logiczne
        if self.operator[0] == "AND":
            if isinstance(left_result, bool) and isinstance(right_result, bool):
                return left_result and right_result
        if self.operator[0] == "OR":
            if isinstance(left_result, bool) and isinstance(right_result, bool):
                return left_result or right_result
        # porównania
        if self.operator[0] == "NEQUAL": # uwzględnij logiczne!!!
            if ((isinstance(left_result, float) and isinstance(right_result, float)) 
                or (isinstance(left_result, bool) and isinstance(right_result, bool))):
                return left_result != right_result

        if self.operator[0] == "DEQUAL":
            if ((isinstance(left_result, float) and isinstance(right_result, float)) 
                or (isinstance(left_result, bool) and isinstance(right_result, bool))):
                return left_result == right_result

        if self.operator[0] == "GEQUAL":
            if isinstance(left_result, float) and isinstance(right_result, float):
                return left_result >= right_result
        if self.operator[0] == "LEQUAL":
            if isinstance(left_result, float) and isinstance(right_result, float):
                return left_result <= right_result
        if self.operator[0] == "LESS":
            if isinstance(left_result, float) and isinstance(right_result, float):
                return left_result < right_result
        if self.operator[0] == "GREATER":
            if isinstance(left_result, float) and isinstance(right_result, float):
                return left_result > right_result

        # arytmetyka
        if self.operator[0] == "MINUS":
            if isinstance(left_result, float) and isinstance(right_result, float):
                return left_result - right_result
        if self.operator[0] == "PLUS":
            if isinstance(left_result, float) and isinstance(right_result, float):
                return left_result + right_result
        if self.operator[0] == "SLASH":
            if isinstance(left_result, float) and isinstance(right_result, float):
                return left_result / right_result
        if self.operator[0] == "STAR":
            if isinstance(left_result, float) and isinstance(right_result, float):
                return left_result * right_result