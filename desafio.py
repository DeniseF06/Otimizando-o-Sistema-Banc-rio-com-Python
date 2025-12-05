def depositar(saldo, valor, extrato, /):
             if valor > 0:
                saldo += valor
                extrato += f"Depósito: R$ {valor:.2f}\n"
                print("Depósito efetuado com sucesso!")

             else:
                 print("Operação falhou! O valor informado é inválido.")
            
             return saldo, extrato

def sacar (*, saldo, valor, extrato, limite, numero_saques, limite_saques):
    excedeu_saldo = valor > saldo
    excedeu_limite = valor > limite
    excedeu_saques = numero_saques >= limite_saques

    if excedeu_saldo:
        print("Operação falhou! Você não tem saldo suficiente.")

    elif excedeu_limite:
        print("Operação falhou! O valor do saque excede o limite.")

    elif excedeu_saques:
        print("Operação falhou! Número máximo de saques excedido.")

    elif valor > 0:
        saldo -= valor
        extrato += f"Saque: R$ {valor:.2f}\n"
        numero_saques += 1
        print("Saque efetuado com sucesso!")

    else:
        print("Operação falhou! O valor informado é inválido.")

    return saldo, extrato, numero_saques

def imprimir_extrato(saldo,/,*, extrato):
    print("\n================ EXTRATO ================")
    print("Não foram realizadas movimentações." if not extrato else extrato)
    print(f"\nSaldo: R$ {saldo:.2f}")
    print("==========================================")

def criar_usuário():
     
     print("Nos informe os dados a seguir:")
     usuário = {}

     usuário["nome"] = input("Nome: ")
     usuário["data de nascimento"] = input("Data de nascimento: ")

     while True:
         
         cpf = input("CPF (apenas números):")
         cpf_existe = False
         for pessoa in usuários:
             if pessoa["CPF"] == cpf:
                 cpf_existe = True
                 break
                
         if cpf_existe:
             print("CPF já cadastrado! Digite outro.")
         else:
             usuário["CPF"] = cpf
             break
                 
     usuário["endereço"] = {"logradouro":input("Logradouro:"), "número":input("Número:"), "bairro":input("Bairro:"), "cidade":input("Cidade:"), "UF":input("UF:") 
     }
       
     usuários.append(usuário)

     print("Usuário cadastrado com sucesso!")

     return usuário

def criar_conta():
    if not usuários:
        print("Não é possível criar conta, cadastre um usuário.")
        return
    else:
        print("Criando conta...")

        numero_conta = len(contas) + 1 
        cpf = input("Informe o CPF do usuário: ")

        for usuário in usuários:
            if usuário["CPF"] == cpf:
                conta = {
                    "agência": agencia,
                    "número": numero_conta,
                    "titular": usuário
             }
                contas.append(conta)

                print("\nConta criada com sucesso!")
                print(f"Agência: {agencia}")
                print(f"Número da conta: {numero_conta}")
                print(f"Titular: {usuário['nome']}")
            
            else:
                 print("Usuário não encontrado. Crie o usuário antes da conta.")


def menu():
    return """

    [d] Depositar
    [s] Sacar
    [e] Extrato
    [u] Criar usuário
    [c] Criar conta corrente
    [q] Sair

    => """

usuários = []
contas = []
agencia = "0001"

saldo = 0
limite = 500
extrato = ""
numero_saques = 0
limite_saques = 3

while True:

    opcao = input(menu())

    if opcao == "d":
        valor = float(input("Informe o valor do depósito: "))
        saldo, extrato = depositar(saldo, valor, extrato) 

    elif opcao == "s":
         valor = float(input("Informe o valor do saque: "))
         saldo, extrato, numero_saques = sacar(
            saldo=saldo,
            valor=valor,
            extrato=extrato,
            limite=limite,
            numero_saques=numero_saques,
            limite_saques=limite_saques,
        )

    elif opcao == "e":
         imprimir_extrato(saldo, extrato=extrato)
        
    elif opcao == "u":
         criar_usuário()

    elif opcao == "c":
         criar_conta()
        
    elif opcao == "q":
         break

    else:
         print("Operação inválida, por favor selecione novamente a operação desejada.")