from funcoes import *

lista_pessoas = carregar_dados()

while True:
    opcao = menu(['Cadastrar pessoa', 'Listar pessoas', 'Sair'])

    if opcao == 1:
        titulo('Cadastrar nova pessoa')
        cadastrar_pessoa(lista_pessoas)

    elif opcao == 2:
        listar_pessoas(lista_pessoas)

    elif opcao == 3:
        print('Saindo do sistema.')
        break

salvar_dados(lista_pessoas)