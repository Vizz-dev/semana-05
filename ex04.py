s = float(input("digite o seu salario: "))

reajuste = 0

if (s <= 400) and (s>0):
    reajuste = 15
    print("seu reajuste é de",reajuste,"%")

elif (s >= 800) and (s>400):
    reajuste = 12 
    print("seu reajuste é de",reajuste,"%")

elif (s >= 1200) and (s>800):
    reajuste = 10
    print("seu reajuste é de",reajuste,"%")

elif (s >= 2000) and (s>800):
    reajuste = 7
    print("seu reajuste é de",reajuste,"%")

elif (s >= 2000) and (s>2000):
    reajuste = 4
    print("seu reajuste é de",reajuste,"%")  

