#-------------------------------
#Estrutura Condicional Simples
#-------------------------------

# nota = 7.0
# if nota < 6:
#     print("Reprovado")
#     print("Fim")

#-------------------------------
#Estrutura Condicional Composta
#-------------------------------
# nota_final = 7.0
# if nota_final < 6:
#     print("Reprovado")
# else:
#     print("Aprvado")
#     print("Fim")

#-------------------------------
#Estrutura Condicional Encadeada 1.0
#-------------------------------

# nota_final = 7.0
# if nota_final < 4:
#     print("Reprovado")
# else:
#     if nota_final < 6:
#         print("Recuperação")
#     else:
#         print("Aprovado")
# print("Fim")


#-------------------------------
#Estrutura Condicional Encadeada 2.0
#-------------------------------

nota_final = 7.0
if nota_final < 4:
    print("Reprovado")
elif nota_final < 6:
    print("Recuperação")
else:
    print("Aprovado")
print("Fim")