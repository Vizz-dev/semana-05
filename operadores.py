#verificação de um ano bissexto
#se o ano for divisivel for 400
#se o ano for divisivel por 4 e não divisivel por 100

""" n1 = float(input("digite o ano: "))

bissexto = n1 % 400 == 0

soma = 0

if bissexto == 0:
    print("esse ano é bissexto")
    soma = 0

elif bissexto != 0:
    soma = n1 % 4 == 0
    print("esse ano não é bissexto, mas dividivel por quatro")

elif bissexto != 0:
    soma = n1 % 100 != 0 
    print("esse ano não é bissexto, e não divisivel por 100")

else:
    print("tente novamente") """

ano = int(input("digite o ano: "))

if (ano % 400 == 0) or ((ano % 4 == 0) and (ano % 100 != 0)):
    print("Ano bissexto")
else:
    print("Nao eh ano bissexto")

