idade = 20
possui_habilitacao = True

#CONDICIONAL
if idade >= 18 and possui_habilitacao:
    print("Pode dirigir.")
else:
    print("Não pode dirigir.")

print("pode dirifir." if idade >= 18  and possui_habilitacao else "Não pode dirigir.")