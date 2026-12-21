symbols = [' ', '(', ')', '{', '}', ';', '\n', '\t', ]
two_char_ops = ['==', '!=', '<=', '>='] # to zostanie wykorzystane do naprawienia błędów powodowanych przez wyrażenia typu "a==b" (bez spacji)
keywords = ['var', 'logic', 'if', 'while', 'end']

token_type = {
    # Operatory matematyczne
    '+': 'PLUS', '-': 'MINUS', '*': 'STAR', '/': 'SLASH', '=': 'EQUAL',
    # poniżej inne znaczki
    ';': 'SEMICOLON', '(': 'LPAREN', ')': 'RPAREN', '{': 'LBRACE', '}': 'RBRACE',
    # logiczne
    '==': 'DEQUAL', '!=': 'NEQUAL', '<=': 'LEQUAL', '>=': 'GEQUAL', '<': 'LESS', '>': 'GREATER', '&': 'AND', '|': 'OR', '!': 'NOT',
    # słowa klucze - wypisane dla spójności
    'var': 'VAR', 'logic': 'LOGIC', 'if': 'IF', 'while': 'WHILE', 'end' : 'END',
    # inne - wypisane dla spójności
    'NUMBER': '', 'IDENTIFIER': '', 'BOOLEAN': ''
}
"""W praktyce token_type istnieje bardziej jako część dokumentacji, a nie faktyczny kawałek kodu"""

class Lexer:
    """Klasa obsługująca wczytywanie lexemów i tworzenie tokenów"""
    def __init__(self, input) -> None:
        self.source_code = input
        self.lexemes = []
        self.tokens = []

    def scanner(self):
        """
        Metoda skanująca źródło i dzieląca go na jednoski znaczeniowe (bez klasyfikacji)

        UWAGA: wpisanie "a==b" spowoduje niepoprawne działanie; tj. wczytanie tego jako jeden lexem
        (a później rozpoznanie jako identyfikator)
        """
        self.lexemes = []
        lexeme = ""
        for i, char in enumerate(self.source_code): # enumaerate jest po to aby można było spojrzeć naprzód w source_code

            if char not in symbols:
                lexeme += char # wczytujemy znaki do momentu natrafienia na symbol

                if i + 1 < len(self.source_code): 
                    next_char = self.source_code[i + 1] # zaglądamy krok dalej
                    if next_char in symbols: # jeśli trafiamy na symbol to znaczy, że lexem się kończy
                        self.lexemes.append(lexeme)
                        lexeme = ""
                else: # jeśli kończy się kod źródłowy to nie czytamy dalej
                    self.lexemes.append(lexeme)
                    lexeme = ""
            else: # jeśli trafiamy na symbol to go oddzielnie dodajemy 
                self.lexemes.append(char)
                lexeme = ""

    def tokenizer(self):
        """Metoda ta kategoryzuje lexemy i pomija te które nie pasują do żadnej kategorii"""
        self.tokens = []
        
        for lexem in self.lexemes:
            if lexem in (' ', '\n', '\t', '\r'):
                continue
            if lexem in keywords:
                t_type = lexem.upper()
            elif lexem in token_type:       # Uwaga! Niestety ale kiedy wklepiemy np. "12ewewd" 
                t_type = token_type[lexem]  # to będzie to zapisane jako 'NUMBER'
            elif lexem[0].isdigit():        # także o ile narazie jest ok, to jeszcze trzeba to poprawić
                t_type = 'NUMBER'

                # na tym etapie powinieneś zadbać o to aby ten lexem faktycznie zawsze był liczbą!!
                # TYPY! TYPY! TYPY!
                
            elif lexem in ['true', 'false']:
                t_type = 'BOOLEAN'
            else:
                t_type = 'IDENTIFIER'
                
            self.tokens.append((t_type, lexem))

        return self.tokens
        
    def flush(self):
        self.tokens = []
        self.lexemes = []