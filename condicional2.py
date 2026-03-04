from math import*

n1 = float(input("digite o primeiro número: "))
n2 = float(input("digite o segundo número: "))

operacao = input("Digite a operacao(+ , - , * , /)")

resultado = 0

if operacao == "+":
    resultado = n1 + n2

elif operacao == "-":
    resultado = n1 - n2

elif operacao == "*":
    resultado = n1 * n2

elif operacao == "/":
    resultado = n1 / n2

else:
    print("operacao invalida", operacao)

print("resultado = ", resultado)

