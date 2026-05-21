class Aluno:
    def __init__(self, nome, idade):
        self.nome = nome
        self.idade = idade

    def estudar(self):
        print(f"{self.nome} está estudando!")

    def mostrar_dados(self):
        print(f"Nome: {self.nome}")
        print(f"Idade: {self.idade}")