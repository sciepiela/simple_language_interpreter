"""
Plik ten chwilowo zawiera tylko kilka struktur danych na użytek lexera. W przyszłości zapewne znajdzie się tutaj klasa z metodami tokenizer i scanner
"""
symbols = [' ', '(', ')', '{', '}', ';', '\n', '\t', ]
two_char_ops = ['==', '!=', '<=', '>='] # to zostanie wykorzystane do naprawienia błędów powodowanych przez wyrażenia typu "a==b" (bez spacji)
keywords = ['var', 'logic', 'if', 'while']

token_type = {
    # Operatory matematyczne
    '+': 'PLUS', '-': 'MINUS', '*': 'STAR', '/': 'SLASH', '=': 'EQUAL',
    # poniżej inne znaczki
    ';': 'SEMICOLON', '(': 'LPAREN', ')': 'RPAREN', '{': 'LBRACE', '}': 'RBRACE',
    # logiczne
    '==': 'DEQUAL', '!=': 'NEQUAL', '<=': 'LEQUAL', '>=': 'GEQUAL', '<': 'LESS', '>': 'GREATER', '&': 'AND', '|': 'OR', '!': 'NOT',
    # słowa klucze - wypisane dla spójności
    'var': 'VAR', 'logic': 'LOGIC', 'if': 'IF', 'while': 'WHILE',
    # inne - wypisane dla spójności
    'NUMBER': '', 'IDENTIFIER': '', 'BOOLEAN': ''
}