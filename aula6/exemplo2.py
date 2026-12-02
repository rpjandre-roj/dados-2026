#LISTA COM "for"
nomes = ["Ana", "Roberto", "Carlos", "Sandro"]
procurar = input("Digite o nome procurado: ")

#ESTRUTURA PERCORRIDA
for nome in nomes:
    if procurar == nome:
        print("Nome encontrado")
        break
else:
    print("Nome não encontrado")
