from src.symbol_table import SymbolTable


class SemanticAnalyzer:

    def __init__(self):
        self.symbol_table = SymbolTable()

    def analyze_variable_declaration(self, node):
        value = node.value.value

        self.symbol_table.define(node.name, value)
    def analyze_identifier(self, node):
        return self.symbol_table.lookup(node.name)

    def analyze_binary_expression(self, node):
        left = self.analyze_identifier(node.left)
        right = node.right.value

        return left, node.operator, right