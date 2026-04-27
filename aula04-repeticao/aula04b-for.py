for count_music in range (3):
    print(f"Música {count_music}")


# for de 1 até 11, pulante de 2 em 2

for i in range (1, 12, 2):
    print(i)


qnt_musica = int(input("Digite a quantidade de musicas que vc tem na playits (DB): "))

for i in range (qnt_musica):
    print(f"Música {i}")


for i in range(0, 4):
    for j in range (0, 3, 2):
        print(f"i:{i}, j{j}")