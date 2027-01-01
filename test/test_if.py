import pytest
from src.interpreter import Interpreter

def test_tokenizer_variable_declaration():
    """Test sprawdzający działanie instrukcji if"""
    inter = Interpreter()
    out1 = inter.test_self("var num = 10; \n if num < 20; \n num = 0; \n end; \n num;")
    out2 = inter.test_self("var num = 10; \n if num > 20; \n num = 0; \n end; \n num;")
    assert out1 == 0 and out2 == 10