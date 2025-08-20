from time import sleep

menu = """

[1] Depositar
[2] Sacar
[3] Extrato
[0] Sair

=> """

limite = 500
numero_saques = 0
LIMITE_SAQUES = 3



def depositos(saldo,extrato, /):
    
    deposito = float(input('Digite o valor a ser depositado: '))

    if deposito > 0:
        saldo += deposito
        extrato += f'você depositou o valor de R$ {deposito:.2f}\n'
        print(f"\nvocê depositou o valor de R$ {deposito:.2f}")

    else:
        print("valor invalido, digite novamente a opção")

    return saldo , extrato


def saques():
    global saldo
    global numero_saques
    global extrato
    global LIMITE_SAQUES

    if numero_saques < LIMITE_SAQUES:

        saque = float(input("Digite a quantia a ser sacada: "))

        if saque > 500:
             print("você excedeu o valor limite de saque")

        elif saque <= 0:
            print(f"não é possivel realizar um saque no valor de R$ {saque:.2f} refaça a operação!")

        elif saque <= 500 and saldo >= saque:
            print("Aguarde Enquanto processamos seu saque...")
            sleep(3)
            print(f"\nvocê sacou o valor de R$ {saque}")
            saldo -= saque
            numero_saques += 1
            extrato += f"Você realizou um saque no valor de R$ {saque:.2f}\n"
         
        else:
            print(f"seu saldo total é de R$ {saldo:.2f} e não foi possível fazer o saque no valor de R$ {saque:.2f}")
    else:
        print("você excedeu o numero de operações diarias!")



while True:

    opcao = input(menu)

    if opcao == "1":  #OPERAÇÃO DE DEPOSITO
        
        saldo , extrato = depositos(0, "")

    elif opcao == "2":  #OPERAÇÃO DE SAQUE!
            
        saques()
                      
    elif opcao == "3":

        print("Não foram realizadas movimentações." if not extrato else extrato)
        print(f"\nSaldo: R$ {saldo:.2f}")
       

    elif opcao == "0":
        print('obrigado por usar nosso sistema!')
        break

    else:
        print("A opção escolhida é invalida, selecione novamente uma opção")
