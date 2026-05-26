"""
op1        logico   op2
operando1     >     operador2
operando1     >=     operador2
operando1     <     operador2
operando1     <=     operador2
operando1     ==     operador2
operando1     not     operador2
operando1     and     operador2
operando1     or     operador2
resultados Valor true/False
"""

num1 = int(input("digite um numero: "))
num2 = int(input("digite o segundo numero: "))

if num1 > num2:
    print(f"maior: {num1}. menor: {num2}") 

elif num1 < num2:
    print(f"maior: {num2}. menor: {num1}")

else:
    print(f"{num1} e {num2} são iguais")

if num1 != num2:
    print(f"{num1} não é igual a {num2}") 