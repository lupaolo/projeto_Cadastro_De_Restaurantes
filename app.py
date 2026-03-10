import os

lista_restaurantes = [{'nome': 'Praça', 'Categoria':'Japonesa','ativo':False },{'nome': 'Pizza Suprema', 'Categoria':'Pizza','ativo':True },{'nome': 'Cantina', 'Categoria':'Italiana','ativo':False }]

def exibir_nome_do_programa():
    print("""
░██████╗░█████╗░██████╗░░█████╗░██████╗░  ███████╗██╗░░██╗██████╗░██████╗░███████╗░██████╗░██████╗
██╔════╝██╔══██╗██╔══██╗██╔══██╗██╔══██╗  ██╔════╝╚██╗██╔╝██╔══██╗██╔══██╗██╔════╝██╔════╝██╔════╝
╚█████╗░███████║██████╦╝██║░░██║██████╔╝  █████╗░░░╚███╔╝░██████╔╝██████╔╝█████╗░░╚█████╗░╚█████╗░
░╚═══██╗██╔══██║██╔══██╗██║░░██║██╔══██╗  ██╔══╝░░░██╔██╗░██╔═══╝░██╔══██╗██╔══╝░░░╚═══██╗░╚═══██╗
██████╔╝██║░░██║██████╦╝╚█████╔╝██║░░██║  ███████╗██╔╝╚██╗██║░░░░░██║░░██║███████╗██████╔╝██████╔╝
╚═════╝░╚═╝░░╚═╝╚═════╝░░╚════╝░╚═╝░░╚═╝  ╚══════╝╚═╝░░╚═╝╚═╝░░░░░╚═╝░░╚═╝╚══════╝╚═════╝░╚═════╝░  
""")

def exibir_opcoes():
    '''Essa Função é responsável por exibir as opções que podem ser digitadas pelo usuário

    Outputs:
    - Exibe as opções 
    '''
    print('1. Cadastrar restaurante')
    print('2. Listar restaurantes')
    print('3. Alternar o estado do restaurante')
    print('4. Sair\n')

def voltar_ao_menu_principal():
    '''Essa Função é responsável por voltar ao menu principal
    
    Inputs:
    - Digite qualquer tecla

    Outputs:
    - chama a função main e volta ao menu principal
    '''
    input('\nDigite uma tecla para voltar ao menu: ')
    main()

def finalizar_app():
    '''Essa Função é responsável por mostrar a mensagem de finalizar o App
    
    Outputs:
    - Exibe a mensagem Finalizando App...
    '''
    exibir_subtitulo('Finalizando App...')

def opcao_invalida():
    '''Essa Função é responsável por indicar opções inválidas que o usuário digitou e redirecioná-lo ao menu principal

    Outputs:
    - Exibe "Opção inválida" e redireciona o usuário para o menu principal 
    '''
    print('opção inválida')
    voltar_ao_menu_principal()

def exibir_subtitulo(texto):
    '''Essa Função é responsável por exibir um subtítulo de sua preferência 
    
    Inputs:
    - Escreva um subtítulo

    Outputs:
    - Exibe o seu subtítulo
    '''
    os.system('cls')
    linha = '*'*(len(texto))
    print(linha)
    print(texto)
    print(linha)

def exibir_restaurantes():
    '''Essa Função é responsável por exibir todos os restaurantes cadastrados

    Outputs:
    - utiliza um for para percorrerr o dicionário de restaurantes e mostrar suas categorias nomes e se estão ativados
    '''
    exibir_subtitulo('Listando os restaurantes')
    print(f'{'Nome do restaurante'.ljust(22)} | {'Categoria'.ljust(20)} | {'Status'}')
    for lista_restaurante in lista_restaurantes:
        nome_restaurante = lista_restaurante['nome']
        categoria_restaurante = lista_restaurante['Categoria']
        ativo = 'ativado' if lista_restaurante['ativo'] else 'desativado'
        print(f'- {nome_restaurante.ljust(20)} | {categoria_restaurante.ljust(20)} | {ativo}')
    voltar_ao_menu_principal() 

def cadastrar_novo_restaurante():
    '''Essa Função é responsável por cadastrar um novo restaurante
    
    Inputs:
    - Nome do restaurante
    - Categoria

    Outputs:
    - Adiciona um novo restaurante a lista de restaurantes
    '''
    exibir_subtitulo('Cadastro de novos restaurantes')
    nome_restaurante = input('Digite o nome do restaurante que deseja cadastrar: ')
    categoria = input(f'Qual será a categoria do restaurante {nome_restaurante}: ')
    dados_restaurante = {'nome':nome_restaurante,'Categoria':categoria,'ativo':False}
    print(f'O restaurante {nome_restaurante} foi cadastrado com sucesso') #colocando os inputs em um dicionário
    lista_restaurantes.append(dados_restaurante) #dando append no dicionário que já tinha dados com dados novos
    voltar_ao_menu_principal()

def alterne_estado_restaurante():
    '''Essa Função é responsável por ativar os restaurantes
    
    Inputs:
    - Nome do restaurante

    Outputs:
    - Altera o status ativo para "ativado" ou "desativado"
    '''
    exibir_subtitulo('Alternação de estado do restaurante')
    print()
    nome_restaurante = input('Digite o nome do restaurante que você deseja alterar o estado: ')
    restaurante_encontrado = False
    for restaurante in lista_restaurantes:
        if nome_restaurante == restaurante['nome']:
            restaurante_encontrado = True
            restaurante['ativo'] = not restaurante['ativo']
            mensagem =f'O restaurante {nome_restaurante} foi ativado com sucesso' if restaurante['ativo'] else f'O restaurante {nome_restaurante} foi desativado com sucesso'
            print(mensagem)
            voltar_ao_menu_principal()
    if not restaurante_encontrado:
            print('Restaurante não encontrado')

def escolher_opcao():
    '''Essa Função é responsável por exibir o menu, oferecer ao usuário as opções de exibição, cadastro, alterna status e finaliza o app
    
    Inputs:
    - Opção escolhida

    Outputs:
    - Tela de cadastro
    - Tela de exibição dos restaurantes
    - Tela alternar status
    - Finalizar App
    '''
    try:
        opcao_escolhida = int(input('Escolha uma opção: '))
        # opcao_escolhida = int(opcao_escolhida)

        if opcao_escolhida == 1: 
            cadastrar_novo_restaurante()
        elif opcao_escolhida == 2: 
            exibir_restaurantes()
        elif opcao_escolhida == 3: 
            alterne_estado_restaurante()
        elif opcao_escolhida == 4: 
            finalizar_app()
        else: 
            opcao_invalida()
    except:
        opcao_invalida()

def main():
    '''Essa Função é responsável por iniciar o programa e chamar as funções principais do aplicativo de restaurante
    também está sendo usada no contexto de voltar ao menu principal sem reiniciar a aplicação por completo

    Outputs:
    - Limpa a Tela
    - Exibe o nome do programa
    - Exibe as opções que o usuário pode digitar 
    - Chama a função de input do menu de escolha
    '''
    os.system('cls')
    exibir_nome_do_programa()
    exibir_opcoes()
    escolher_opcao()

if __name__ == '__main__':
    main()