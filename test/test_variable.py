import pytest
from src.interpreter import Interpreter

def test_variable_operations():
    """Test sprawdzający działanie deklaracji i modyfikacji wartości zmiennej"""
    inter = Interpreter()
    out = inter.test_self(["var num = 10;", "num + 10;"])
    assert out == 20