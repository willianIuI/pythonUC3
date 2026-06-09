class conta:
    def __init__(self):
        self.valor=0

    def soma(self):
        self.valor += 1

    def diminuir(self):
        self.valor -= 1

    def varado(self):
        return f"valor: {self.valor}"

