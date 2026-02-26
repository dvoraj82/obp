class OldPrinter:
    def print_text(self, text):
        print(f'Tisknu na nove tisknarne: {text}')


class Printer:
    def print(self, message):
        print(f'Tisknu na nove tisknarne: {message}')
 
class Adapter(Printer):
    def __init__(self):
        self.old_printer = OldPrinter()
    
    def print(self, message):
        self.old_printer.print_text(message)


if __name__ == "__main__":
    printer = Printer()
    printer.print("Hello, World!")

    ...