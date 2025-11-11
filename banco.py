from time import sleep

def menu():
    menu = """

    [1] Depositar
    [2] Sacar
    [3] Extrato
    [4] Cadastrar Usuario
    [5] Criar Conta
    [0] Sair
    => """
    return input(menu)
 
def depositos(saldo,extrato, /):
    
    deposito = float(input('Digite o valor a ser depositado: '))

    if deposito > 0:
        saldo += deposito
        extrato += f'você depositou o valor de R$ {deposito:.2f}\n'
        print(f"\nvocê depositou o valor de R$ {deposito:.2f}")

    else:
        print("valor invalido, digite novamente a opção")

    return saldo , extrato

def saques(*,saldo,numero_saques,extrato,LIMITE_SAQUES):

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

    return saldo, extrato, numero_saques

def extratos(saldo,/,*,extrato):

    print("Não foram realizadas movimentações." if not extrato else extrato)
    print(f"\nSaldo: R$ {saldo:.2f}")
    return saldo, extrato

def cadastro_usuario(usuario):

    nome = input("Digite Seu nome completo: ").strip()
    data_nascimento = input("Digite sua data de nascimento (DD/MM/AAAA): ").strip()

    cpf = int(input("Digite o CPF (APENAS NÚMEROS): ").strip())

    for c in usuario:
        if c['cpf'] == cpf:
            print("CPF já cadastrado! Não foi possivel cadastrar novamente.")
            return usuario
    
    logradouro = input("Digite seu endereço (logradouro,n° - bairro - cidade/estado): ").strip()

    usuarios = {
        "nome": nome,
        "data_nascimento": data_nascimento,
        "cpf": cpf,
        "endereco": logradouro
    }

    usuario.append(usuarios)
    print(f"Usuario {nome} cadastrado com sucesso!")
    return usuario

def criar_conta(contas, usuario):

    cadastrar_conta = int(input("Digite o CPF do usuário para criar a conta: ").strip())

    usuario_encontrado = None
    for c in usuario:
        if c['cpf'] == cadastrar_conta:
            usuario_encontrado = c
            break

    if usuario_encontrado:
        
        numero_conta = len(contas) + 1
        conta = {
            "agencia": "0001",
            "numero_conta": numero_conta,
            "usuario": usuario_encontrado
        }
        contas.append(conta)
        print(f"Conta criada com sucesso! Agência: {conta['agencia']}, Número da conta: {conta['numero_conta']}")
    else:
        print("Usuário não encontrado. Cadastre o usuário primeiro!")

    return contas

def main():

    saldo = 0
    extrato = ""
    numero_saques = 0
    LIMITE_SAQUES = 3
    usuario = []
    contas = []


    while True:

        opcao = menu()

        if opcao == "1":  #OPERAÇÃO DE DEPOSITO
            
            saldo , extrato = depositos(saldo, extrato)

        elif opcao == "2":  #OPERAÇÃO DE SAQUE!
                
            saldo , extrato , numero_saques = saques(saldo= saldo, numero_saques= numero_saques, extrato=extrato, LIMITE_SAQUES= LIMITE_SAQUES)
                        
        elif opcao == "3":

            saldo , extrato = extratos(saldo, extrato=extrato)

        elif opcao == "4":  # criar usuário
            usuario = cadastro_usuario(usuario)

        elif opcao == "5":
            contas = criar_conta(contas,usuario)

        elif opcao == "0":
            print('obrigado por usar nosso sistema!')
            break

        else:
            print("A opção escolhida é invalida, selecione novamente uma opção")

main()