numero1 = int(input("Digite um número: "))
numero2 = int(input("Digite um número: "))

if numero1 > numero2:
    print(f"{numero1}")
elif numero2 > numero1:
    print(f"{numero2}")
else:
    print("Os dois números são iguais")