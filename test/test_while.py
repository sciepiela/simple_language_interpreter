import pytest
from src.interpreter import Interpreter

def test_tokenizer_variable_declaration():
    """Test sprawdzający działanie instrukcji if"""
    inter = Interpreter()
    out = inter.test_self("var num = 0; \n while num < 10; \n num = num + 1; \n end; \n num;")
    assert out == 11