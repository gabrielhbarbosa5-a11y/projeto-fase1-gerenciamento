import funcoes

pessoas = funcoes.carregar_dados()

while True:
    opcao = funcoes.menu(['Cadastrar pessoa', 'Listar pessoas', 'Salvar dados', 'Sair'])
    if opcao == 1:

        funcoes.titulo('Cadastrar nova pessoa')
        funcoes.cadastrar_pessoa(pessoas)

    elif opcao == 2:

        funcoes.listar_pessoas(pessoas)

    elif opcao == 3:
        funcoes.salvar_dados(pessoas)

    elif opcao == 4:
        funcoes.salvar_dados(pessoas)
        print('Saindo do sistema.')
        break

