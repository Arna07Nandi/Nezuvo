class SymbolTable:

    def __init__(self):
        self.symbols = {}

    def define(self, name, value):
        self.symbols[name] = value

    def lookup(self, name):

        if name not in self.symbols:
            raise NameError(f"Variable '{name}' is not defined")

        return self.symbols[name]