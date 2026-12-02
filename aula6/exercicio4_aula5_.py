#4)Peça ao usuário para digitar uma string e verifique se ela é um palíndromo (lê-se igual de trás para frente) usando for

#ENTRADA
texto = input("Digite uma palavra: ")
texto_invertido = ""

#ESTRUTURA DE REPETIÇÃO
for letra in texto:
    texto_invertido = letra + texto_invertido
    print(texto_invertido)

#CONDICIONAL
if texto_invertido == texto:
    print(f"A palavra {texto} é um palíndromo.")
else:
    print(f"A palavra {texto} não é um palíndromo.")