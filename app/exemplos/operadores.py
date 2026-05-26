"""
poerador  função
+         soma
-         subtração
*         multiplicação
/         divisão
//        divisão
%         resto divisão
**        potencia
"""

num1 = int(input("digite um numero: "))
num2 = int(input("digite o segundo numero: "))

R1 = num1 + num2
print(f"soma: {R1}") 

R2 = num1 - num2
print(f"subtração: {R2}")

R3 = num1 * num2
print(f"multiplicação: {R3}")

R4 = num1 / num2
print(f"divisão: {R4}")

R5 = num1 // num2
print(f"divisão inteira: {R5}")

R6 = num1 % num2
print(f"resto: {R6}")

R7 = num1 ** num2
print(f"potencia: {R7}") 