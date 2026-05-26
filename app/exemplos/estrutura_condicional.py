idade = float(input("idade:"))

if idade >= 18:
    print("maior de idade")

senha = float(input("senha:"))

if senha == 45576:
    print("acesso liberado")
else:
    print("acesso negado")

nota = float(input("nota:"))

if nota >=8:
    print("execelente")
elif nota >=7:
    print("aprovado")
elif nota >= 5:
    print("recuperação")
else:
    print("reprovado")