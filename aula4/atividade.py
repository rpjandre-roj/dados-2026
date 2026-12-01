nome = input("Nome do cliente:")
saldo = float(input("Digite o saldo do cliente:"))
saque = float(input("Digite o valor do saque:"))

if saque <= 0:
    print("VAlor do saque inválidado.")
elif saque > saldo:
    print("Valor insufuciente para realizar o saque.")
else:
    #saldo = saldo - saque
    saldo-= saque
    print(f"Saque realizado com sucesso. \n seu saudo atual é R${saldo:.2f}")
    