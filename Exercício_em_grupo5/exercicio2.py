#SOLICITAR NOTAS
nota1 = float(input("Digite sua nota: "))
nota2 = float(input("Digite sua nota: "))
nota3 = float(input("Digite sua nota: "))
nota4 = float(input("Digite sua nota: "))

#CÁUCULO DE MÉDIA
media = (nota1 + nota2 + nota3 + nota4) / 4

#CONDICIONAL
if media > 7:
    print(f"Média {media:.1f} Aprovado")
else:
    print(f"Média {media:.1f} Reprovado")