class carro:
    def __init__(self,motor, quantas_rodas):
        self.motor = motor
        quantas_rodas = quantas_rodas

    def __init__(self):
        pass

    def andar(self):
        print("carro esta andando")

#e
class conta:
    def __init__(self):
        pass

class funcionario:
    nome = ""
    idade = 0
    cargo = ""

car1 = carro("v8",4)
car2 = carro("v6",4)
car3 = carro()
car3.motor = "v2"
car3.andar()

class client:
    def __init__(self, nome, cpf, telefone, email):
        self.nome = nome
        self.cpf = cpf
        self.telefone = telefone
        self.email = email

cl1 = client(nome = "jose", cpf = "532543", telefone = "212223243", email = "@jege")

print(cl1.nome)
print(car1.motor)

