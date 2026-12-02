#5)Peça uma palavra ao usuário e conte quantas vogais ela possui.

#ENTRADA

palavra = str(input("Digite uma palavra: ")).upper().lower()
contador_vogais = 0

#ESTRUTURA DE REPETIÇÃO E CONDICIONAL
for letra in palavra:
    if letra in "aáâãeéêiíoóôõuú":
        contador_vogais += 1
#RESULTADO FINAL
print(f"O número total de vogais da palavra {palavra} é {contador_vogais}")