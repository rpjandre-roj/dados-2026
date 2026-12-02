#4)Peça ao usuário para digitar uma string e verifique se ela é um palíndromo (lê-se igual de trás para frente) usando for

#ENTRADA
palavra = str(input("Digite uma palavra: ")).lower()
invertida = ""

#ESTRUTURA DE REPETIÇÃO
for i in range(len(palavra) - 1, -1, -1):
    invertida += palavra[i]

#CONDICIONAL
if invertida == palavra:
    print(f"A palavra {palavra} é um palíndromo.")
else:
    print(f"A palavra {palavra} não é um palíndromo.")