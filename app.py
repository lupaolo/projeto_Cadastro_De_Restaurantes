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
    print('1. Cadastrar restaurante')
    print('2. Listar restaurantes')
    print('3. Ativar restaurante')
    print('4. Sair\n')

def voltar_ao_menu_principal():
    input('\nDigite uma tecla para voltar ao menu: ')
    main()

def finalizar_app():
    exibir_subtitulo('Finalizando App...')

def opcao_invalida():
    print('opção inválida')
    voltar_ao_menu_principal()

def exibir_subtitulo(texto):
    os.system('cls')
    print(texto)
    print()

def exibir_restaurantes():
    exibir_subtitulo('Listando os restaurantes')
    for lista_restaurante in lista_restaurantes:
        nome_restaurante = lista_restaurante['nome']
        categoria_restaurante = lista_restaurante['Categoria']
        ativo = lista_restaurante['ativo']
        print(f'- {nome_restaurante} | {categoria_restaurante} | {ativo}')
    voltar_ao_menu_principal() 

def cadastrar_novo_restaurante():
    exibir_subtitulo('Cadastro de novos restaurantes')
    nome_restaurante = input('Digite o nome do restaurante que deseja cadastrar: ')
    categoria = input(f'Qual será a categoria do restaurante {nome_restaurante}: ')
    dados_restaurante = {'nome':nome_restaurante,'Categoria':categoria,'ativo':False}
    print(f'O restaurante {nome_restaurante} foi cadastrado com sucesso')
    lista_restaurantes.append(dados_restaurante)
    voltar_ao_menu_principal()

def ativa_restaurante():
    exibir_subtitulo('Ativação de novos restaurantes\n\nAtivando Restaurantes...\nRestaurantes ativados:')
    for restaurante in lista_restaurantes:
        print(restaurante)
    voltar_ao_menu_principal()

def escolher_opcao():
    try:
        opcao_escolhida = int(input('Escolha uma opção: '))
        # opcao_escolhida = int(opcao_escolhida)

        if opcao_escolhida == 1: 
            cadastrar_novo_restaurante()
        elif opcao_escolhida == 2: 
            exibir_restaurantes()
        elif opcao_escolhida == 3: 
            ativa_restaurante()
        elif opcao_escolhida == 4: 
            finalizar_app()
        else: 
            opcao_invalida()
    except:
        opcao_invalida()

def main():
    os.system('cls')
    exibir_nome_do_programa()
    exibir_opcoes()
    escolher_opcao()

if __name__ == '__main__':
    main()