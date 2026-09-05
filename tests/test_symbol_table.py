from src.symbol_table import SymbolTable

table = SymbolTable()

table.define("age", 25)

print(table.lookup("age"))
print(table.lookup("score"))