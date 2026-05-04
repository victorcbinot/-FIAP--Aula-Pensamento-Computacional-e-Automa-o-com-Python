lista_frutas = ["Maça", "Banana", "Pêssego"]

#lista_frutas[0] = "Maça"
#lista_frutas[1] = "Banana"
#lista_frutas[2] = "Pêssego"
print(lista_frutas[0])

lista_frutas.append("Uva")
#lista_frutas[3] = "Uva"
print(lista_frutas)

for i in range(len(lista_frutas)):
    print(lista_frutas[i])

print()

for fruta in lista_frutas:
    print(fruta)