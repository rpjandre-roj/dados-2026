#EXCERCÍCIO 1
#1)Pedir o usuário para digitar um número e mostrar a tabuada desse número
#ENTRADA
valor = int(input("Digite o valor: "))

#CONDICIONAL
for i in range(1,11):
    print(f"{valor} X {i} = {valor * i}")