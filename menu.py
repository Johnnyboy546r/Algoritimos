print(".:Menu de sistemas:.")

while (True): #faz primeiro e testa depois
    print("1 - Cadastrar")
    print("2 - Editar")
    print("3 - Deletar")
    print("4 - Exibir")
    print("5 - sair")

    try: #tratamento de erro/exceção
        op_menu = int(input("Digite a opção desejada: "))
    except ValueError:
        print("Erro: opção inválida! tente novamente!")
        continue
    
    match op_menu: #em piseudocodigo seria o escolha
        case 1:
            print("Iniciar Cadastro")
        case 2:
            print("Iniciar Edição")
        case 3:
            print("Deletar Cadastro")
        case 4:
            print("Listar Cadastro")

    if op_menu != 5:
        continue
    else:
        print("\nApp rncerrada pelo usuário!\n")
        break
