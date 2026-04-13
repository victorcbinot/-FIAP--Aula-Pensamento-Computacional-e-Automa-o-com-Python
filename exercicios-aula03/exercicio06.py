n1 = int(input("Digite um número: "))
n2 = int(input("Digite um número: "))
operacao = (input("Digite um caractere matematico: "))

if operacao == "*":
    calculo1 = n1 * n2
    print(f"{calculo1}")
elif operacao == "+":
    calculo2 = n1 + n2
    print(f"{calculo2}")
elif operacao == "-":
    calculo3 = n1 - n2
    print(f"{calculo3}")
else:
    calculo4 = n1 / n2
    print(f"{calculo4}")

