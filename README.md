# Interpreter prostego języka

Celem tego projektu jest utworzenie interpretera mogącego przetwarzać prosty
język programowania.

Aby go uruchomić należy wykonać interpreter.py z folderu src.
W przyszłości zostanie to poprawione.

Na ten moment Interpreter obsługuje podstawowe działania logiczne i arytmetyczne, oraz zmienne.

**Struktura programu**
Interpreter.py - główny plik, zawierający klasę Interpreter obsługujący ogólną logikę programu.
lexer.py - zawiera klasę Lexer, która wczytuje i kategoryzuje jednostki znaczeniowe.
parser.py - zawiera klasę Parser, która buduje drzewo składniowe z klas z pliku grammar.py.
grammar.py - zawiera klasy opisujące wyrażenia języka (Binary, Unary itd.) .

W przyszłości zostanie dodana tutaj pełna dokumentacja projektu.

**Założenia języka:**

typy zmiennych:
var - zmienna numeryczna
logic - zmienna logiczna (true/false)

instrukcje warunkowe:
if <warunek>
<kod>
end;

pętle:
while <warunek>
<kod>
end;

