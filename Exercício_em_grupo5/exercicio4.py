#ENTRADA
valor1 = float(input("Digite o primeiro valor: "))
valor2 = float(input("Digite o segundo valor: "))
operador = (input("Digite o operador: "))

#CALCULADORA 
if operador == "+":
    resultado = valor1 + valor2
elif operador == "-":
    resultado = valor1 - valor2
elif operador == "*":
    resultado = valor1 * valor2
elif operador == "/" and valor2 != 0:
    resultado = valor1 / valor2    
elif operador == "/" and valor2 == 0:
    print("Erro: não é possível dividir por zero.")
    
else:
    print("Operador inválido")
    

print(f"{valor1} {operador} {valor2} = {resultado}")