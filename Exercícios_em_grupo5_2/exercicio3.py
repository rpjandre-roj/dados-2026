#Fazer um algoritmo para que seja lida uma determinada quantidade de números. O usuário deverá ser perguntado se deseja continuar (S/s) caso outro caracter for digitado o programa será finalizado somando o total dos números digitados e exibindo a média. 

#VARIÁVEIS
soma = 0
quantidade = 0

#ESTRUTURA DE REPETIÇÃO
while True:
    numero = float(input("Digite um número: "))
    print(numero)
    soma += numero
    quantidade += 1

#CONDICIONAL
    resposta = input("Deseja continuar?: ")
    if resposta == "S" or resposta == "s":
        continue
    else:
        break

#RESULTADO FINAL
if quantidade > 0:
    media = soma / quantidade
    print(f"A soma total dos números é: {soma} e a média é: {media}.")
else:
    print("Nenhum número foi digitado.")



