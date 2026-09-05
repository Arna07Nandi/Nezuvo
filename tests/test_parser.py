from src.lexer import Lexer
from src.parser import Parser

lexer = Lexer("age + 10")

parser = Parser(lexer)

node = parser.parse_expression()

print(node)