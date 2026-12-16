import pytest
from src.interpreter import Interpreter

def test_tokenizer_variable_declaration():
    """Test sprawdzający parsowanie prostej arytmetyki"""
    inter = Interpreter()
    out = inter.test_self(["( 2 + 2 ) * 4;"])
    assert out == 16