lista = []

vezes = 0

while vezes <5:
    newlist = int(input("insira: "))
    lista.append(newlist)

    vezes += 1

if vezes == 5:
    print(lista)

    print("soma", sum(lista))