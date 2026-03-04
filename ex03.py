#determinando o quadrante em um plano cartesiano se baseando em dois números digitados pelo usuário

x=int(input("digite um número: "))
y=int(input("digite outro número: "))

if (x>0) and (y>0):
    print("está no Q1")

elif (x<0) and (y>0):
    print("está no Q2")

elif (x<0) and (y<0):
    print("está no Q3")

elif (x>0) and (y<0):
    print("está no Q4")

elif (x!=0) and (y==0):
    print("está eixo x")

elif (x==0) and (y!=0):
    print("está no eixo y")


else:
    print("está na origem")