#ENTRADAS
nome = input("Digite nome: ")
idade = int(input("Digite idade: "))
condicao_especial = input("Digite condição: ")

#CONDICIONAL
if idade > 65 or condicao_especial == "deficiente" or condicao_especial == "gestante":
    print(f"{nome} - Fila preferencial")
else:
    print(f"{nome} - Fila comum")