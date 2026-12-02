from src.semantic_analyzer import SemanticAnalyzer
from src.ast.nodes import VariableDeclaration, NumberLiteral, Identifier


analyzer = SemanticAnalyzer()

node = VariableDeclaration(
    "age",
    NumberLiteral(25)
)

analyzer.analyze_variable_declaration(node)

print(analyzer.symbol_table.symbols)


identifier = Identifier("age")

print(analyzer.analyze_identifier(identifier))

from src.ast.nodes import BinaryExpression


expression = BinaryExpression(
    Identifier("age"),
    "+",
    NumberLiteral(10)
)

print(analyzer.analyze_binary_expression(expression))