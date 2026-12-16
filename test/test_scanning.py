import pytest
from src.lexer import Lexer

def test_tokenizer_variable_declaration():
    """Test sprawdzający skanowanie i tokenizowanie"""
    lexer = Lexer("var x = 10 - (2 * 3);")

    lexer.scanner()
    tokens = lexer.tokenizer()

    
    expected_tokens = [ ('VAR', 'var'), ('IDENTIFIER', 'x'), ('EQUAL', '='), ('NUMBER', '10'),
        ('MINUS', '-'), ('LPAREN','('), ('NUMBER', '2'), ('STAR', '*'), ('NUMBER', '3'),
        ('RPAREN', ')'), ('SEMICOLON',';')]
    
    assert tokens == expected_tokens