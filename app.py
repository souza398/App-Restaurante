import os

restaurantes = [{"nome":"Praça", "categoria":"Japonesa", "ativo":False}, 
                {"nome":"Pizza Suprema", "categoria":"Pizza", "ativo":True}, 
                {"nome":"Cantina", "categoria":"Italiano", "ativo":False}]

def exibir_nome_do_programa():
    """Exibe o nome do programa"""
    print('''
░██████╗░█████╗░██████╗░░█████╗░██████╗░  ███████╗██╗░░██╗██████╗░██████╗░███████╗░██████╗░██████╗
██╔════╝██╔══██╗██╔══██╗██╔══██╗██╔══██╗  ██╔════╝╚██╗██╔╝██╔══██╗██╔══██╗██╔════╝██╔════╝██╔════╝
╚█████╗░███████║██████╦╝██║░░██║██████╔╝  █████╗░░░╚███╔╝░██████╔╝██████╔╝█████╗░░╚█████╗░╚█████╗░
░╚═══██╗██╔══██║██╔══██╗██║░░██║██╔══██╗  ██╔══╝░░░██╔██╗░██╔═══╝░██╔══██╗██╔══╝░░░╚═══██╗░╚═══██╗
██████╔╝██║░░██║██████╦╝╚█████╔╝██║░░██║  ███████╗██╔╝╚██╗██║░░░░░██║░░██║███████╗██████╔╝██████╔╝
╚═════╝░╚═╝░░╚═╝╚═════╝░░╚════╝░╚═╝░░╚═╝  ╚══════╝╚═╝░░╚═╝╚═╝░░░░░╚═╝░░╚═╝╚══════╝╚═════╝░╚═════╝░  
''')

def exibir_opcoes():
    """Exibe as opções do menu principal"""
    print('1. Cadastrar restaurante')
    print('2. Listar restaurantes')
    print('3. Alternar estado do restaurante')
    print('4. Sair\n')

def Finalizar_app():
    """Finaliza o programa"""
    exibir_subtitulo("Finalizando o programa...")

def voltar_ao_menu_principal():
    """Volta para o menu principal"""
    input("\nDigite uma tecla para voltar ao menu principal... ")
    main()

def opcao_invalida():
    """Exibe uma mensagem de opção inválida"""
    print("Opção inválida!\n")
    voltar_ao_menu_principal()

def exibir_subtitulo(texto):
    """Exibe um subtítulo formatado"""
    os.system('cls')
    linha = "*" * (len(texto))
    print(linha)
    print(texto)
    print(linha)
    print()

def listar_restaurantes():
    """Lista os restaurantes cadastrados"""
    exibir_subtitulo("Listando os restaurantes")

    print(f"{"Nome do restaurante".ljust(22)} | {"Categoria".ljust(22)} | Status")
    for restaurante in restaurantes:
        nome_restaurante = restaurante["nome"]
        categoria = restaurante["categoria"]
        ativo ="ativado" if restaurante["ativo"] else "desativado"
        print(f"- {nome_restaurante.ljust(20)} | {categoria.ljust(20)} | {ativo}")
    voltar_ao_menu_principal()


def cadastrar_restaurante_novo():
    """Cadastra um novo restaurante"""
    exibir_subtitulo("Cadastrando um novo restaurante")
    nome_do_restaurante = input("Digite o nome do restaurante que deseja cadastrar: ")
    categoria = input(f"Digite a categoria do restaurante {nome_do_restaurante}: ")
    dados_do_restaurante = {"nome": nome_do_restaurante, "categoria": categoria, "ativo": False}
    restaurantes.append(dados_do_restaurante)
    print(f"O restaurante {nome_do_restaurante} foi cadastrado com sucesso!\n")
    voltar_ao_menu_principal()

def alternar_estado_restaurante():
    """Alterna o estado de um restaurante entre ativado e desativado"""
    exibir_subtitulo("Alternando o estado do restaurante")
    nome_restaurante = input("Digite o nome do restaurante que deseja alternar o estado: ")
    restaurante_encontrado = False
    for restaurante in restaurantes:
        if nome_restaurante == restaurante["nome"]:
            restaurante_encontrado = True
            restaurante["ativo"] = not restaurante["ativo"]
            mensagem = f"O restaurante {nome_restaurante} foi ativado com sucesso" if restaurante["ativo"] else f"O restaurante {nome_restaurante} foi desativado com sucesso"
            print(mensagem)

    if not restaurante_encontrado:
        print(f"O restaurante {nome_restaurante} não foi encontrado!")

    voltar_ao_menu_principal()

def escolher_opcao():
    """Lê a opção escolhida pelo usuário e executa a ação correspondente"""
    try:
        opcao_escolhida = int(input('Escolha uma opção: '))
        if opcao_escolhida == 1:
            cadastrar_restaurante_novo()
        elif opcao_escolhida == 2:
            listar_restaurantes()
        elif opcao_escolhida == 3:
            alternar_estado_restaurante()
        elif opcao_escolhida == 4:
            Finalizar_app()
        else:
            opcao_invalida()
    except:
        opcao_invalida()

def main():
    """Função principal do programa"""
    os.system('cls')
    exibir_nome_do_programa()
    exibir_opcoes()
    escolher_opcao()

if __name__ == "__main__":
    main()