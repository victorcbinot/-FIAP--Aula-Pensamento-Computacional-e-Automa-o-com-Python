cp = 0
while cp < 10:
    cp += 1
    #Para não aparecer o 3
    if cp == 3:
        continue #Continue, nesse caso, ignora o 3
    #Para não exibir nenhum número dps do 7
    if cp == 7:
        break
    print(f"Produto {cp}")
print ()
#while decrescente de 4 até 1
i = 4
while i >= 1:
    print(f"Produto {i}")
    i -= 1
