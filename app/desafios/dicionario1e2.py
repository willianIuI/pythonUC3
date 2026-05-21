funcionario = {
    "nome": "Jose",
    "idade": 23,
    "trabalho": "guarda"
}

INF = input("qual voce uqer ver")

if INF == 'nome':
    print(funcionario["nome"])
elif INF == 'idade':
    print(funcionario["idade"])
elif INF == 'trabalho':
    print(funcionario["trabalho"])
else:
    print("informação não encontrada")