#EXERCÍCIO 2
#2)Leia a idade de uma determinada quantidade de pessoas que também deverá ser informada pelo usuário e diga no final quantos são de maior e menor idade.

#ENTRADA
numero_de_pessoas = int(input("Digite n° de pessoas: "))
#CONTADORES
maiores_de_idade = 0
menores_de_idade = 0

# REPETIÇÃO E CONDICIONAIS
for i in range(numero_de_pessoas):
    idade = int(input("Digite a idade: "))
    if idade >= 18:
        print("Pessoa maior de idade.")
        maiores_de_idade += 1
    else:
        print("Pessoa menor de idade.")
        menores_de_idade += 1

#RESULTADO FINAL
print(f"Total maiores de idade:{maiores_de_idade}")
print(f"Total menores de idade:{menores_de_idade}")

    



