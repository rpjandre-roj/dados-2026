# ENTRADA
valor1 = float(input("Digite o primeiro valor: "))
valor2 = float(input("Digite o segundo valor: "))
operador = input("Digite o operador: ")

# CALCULADORA
match operador:
    case "+":
        resultado = valor1 + valor2
        print(f"{valor1} + {valor2} = {resultado}")
    case "-":
        resultado = valor1 - valor2
        print(f"{valor1} - {valor2} = {resultado}")
    case "*":
        resultado = valor1 * valor2
        print(f"{valor1} * {valor2} = {resultado}")
    case "/":
        if valor2 != 0:
            resultado = valor1 / valor2
            print(f"{valor1} / {valor2} = {resultado}")
        else:
            print("Erro: não é possível dividir por zero.")
    case _:
        print("Operador inválido")