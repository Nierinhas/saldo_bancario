def ver_saldo(saldo):
    print(f"Saldo: R$ {saldo:.2f}")


def depositar(saldo, historico):
    try:
        deposito = float(input("Qual valor deseja depositar? "))
    except ValueError:
        print("Digite um número válido.")
        return saldo

    if deposito > 0:
        saldo += deposito
        historico.append(deposito)
        print("Depósito efetuado com sucesso!")
        print(f"Saldo atual: R$ {saldo:.2f}")
    else:
        print("Valor inválido.")

    return saldo


def sacar(saldo, historico):
    try:
        saque = float(input("Qual valor deseja sacar? "))
    except ValueError:
        print("Digite um número válido.")
        return saldo

    if saque <= 0:
        print("Valor inválido.")
    elif saldo >= saque:
        saldo -= saque
        historico.append(saque * -1)
        print("Saque efetuado com sucesso!")
        print(f"Saldo atual: R$ {saldo:.2f}")
    else:
        print("Saldo insuficiente.")

    return saldo


def mostrar_extrato(historico, saldo):
    if not historico:
        print("Nenhuma operação realizada.")
        return

    print("\n=== EXTRATO ===")
    for valor in historico:
        if valor > 0:
            print(f"Depósito: R$ {valor:.2f}")
        else:
            print(f"Saque: R$ {abs(valor):.2f}")

    print(f"\nSaldo final: R$ {saldo:.2f}")


# -----------------

saldo = 0.0
historico = []

while True:
    print("\n=== Caixa Eletrônico ===")
    print("1 - Ver saldo")
    print("2 - Depositar")
    print("3 - Sacar")
    print("4 - Extrato")
    print("0 - Sair")

    opcao = input("Escolha uma opção: ").strip()

    if opcao == "1":
        ver_saldo(saldo)

    elif opcao == "2":
        saldo = depositar(saldo, historico)

    elif opcao == "3":
        saldo = sacar(saldo, historico)

    elif opcao == "4":
        mostrar_extrato(historico, saldo)

    elif opcao == "0":
        print("Encerrando programa...")
        break

    else:
        print("Opção inválida.")
