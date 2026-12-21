import pytest
from src.interpreter import Interpreter

def test_tokenizer_variable_declaration():
    """Test sprawdzający działanie instrukcji if"""
    inter = Interpreter()
    out = inter.test_self("var num = 10; \n if num < 20; \n num = 0; \n end; \n num;")
    assert out == 0