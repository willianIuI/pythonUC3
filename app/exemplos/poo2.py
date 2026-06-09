class teclado:
    def __init__(self,marca,preco,cor):
        self.marca = marca
        self.preco = preco
        self.cor = cor

    def __str__(self):
        return f"Marca: {self.marca}\n preço:{self.preco}\n cor:{self.cor}"

produto = teclado("logtec", 7.50, "preto")
print(produto)
produto2 = teclado("lmaster", 18.50, "branco")
print(produto2)

#herança

class Animal:
    def __init__(self,revestimento):
        self.revestimento = revestimento

    def __str__(self):
        return f"tipo de revestimento: {self.revestimento}"

class carnivero(Animal):
    def comer(self):
        return "esta comendo carne"

class Mamifero(Animal):
    def comer(self):
        return "esta mamando"

tartaruga = Mamifero("escamas")
print(tartaruga.comer())


#poliomorfismo
class passaro:
    def voar(self):
        return "voando alto"
    
class aviao:
    def voar(self):
        return "aviao em velocidade de cruzeiro"
def decola(obj):
    print(obj.voar())

decola(passaro())
decola(aviao())