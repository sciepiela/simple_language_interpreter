"""
Interpreter jest na wczesnym etapie rozwoju, możliwe że w przyszłości część metod trafi do oddzielnych klas
"""
from parser import Parser, workspace
from typing import List
from lexer import *

class Interpreter:
    """Główna klasa zarządzająca zasobami interpretera, zawiera również metody odpowiadające za skanowanie i tokenizację"""
    def __init__ (self): 
        self.input_line = ""
        self.had_error = False
        self.source_code = []
        self.output = 0 # output musi działać trochę inaczej -> narazie wczytuje tylko jedną linijkę :(
        self.tokens = []

    def run_self (self):
        """Metoda wykonująca główną pętlę programu (na ten moment obsługa wprowadzania przez terminal)"""
        print("In order to quit type: 'quit;'\nIn order to run your code type: 'run;'")
        while self.input_line != "quit;":
            self.prompt()

            if self.input_line == "run;":
                for line in self.source_code:
                    self.lexer = Lexer(line)
                    self.lexer.scanner()
                    self.tokens = self.lexer.tokenizer()
                    self.parser = Parser(self.tokens)
                    self.out_tree = self.parser.parse()
                    self.output = self.parser.evaluate_tree(self.out_tree)
                    self.lexer.flush()

                print(self.output)
            else:
                self.source_code.append(self.input_line)

            if self.had_error:
                self.throw_error()

    def prompt(self):
        """Metoda wczytująca dane z terminala, możliwe że zostanie usunięta"""
        self.input_line = input("> ")

    def throw_error(self):
        """Po implementacji ta metoda będzie wyrzucała sformatowany błąd"""
        pass


    def test_self(self, lines : List[str]):
        """Metoda stworzona na potrzeby testów"""
        self.source_code = lines
        for line in self.source_code:
            self.lexer = Lexer(line)
            self.lexer.scanner()
            self.tokens = self.lexer.tokenizer()
            print(self.tokens)
            self.parser = Parser(self.tokens)
            self.out_tree = self.parser.parse()
            self.output = self.parser.evaluate_tree(self.out_tree)
            self.lexer.flush()

        return self.output

def main():
    interpreter = Interpreter()
    interpreter.run_self()

if __name__ == "__main__":
    main()