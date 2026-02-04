def linha(tam=30):
    print('-' * tam)


def titulo(msg, tam=30):
    linha(tam)
    print(f'{msg}'.center(tam))
    linha(tam)


def ler_nome(msg):
    while True:
        nome = input(msg).strip()
        if nome == '':
            print('Entrada vazia.')
            continue
        else:
            return nome


def ler_int(msg, minimo=None, maximo=None):
    while True:
        try:
            entrada = input(msg).strip()

            if entrada == '':
                print('Entrada vazia.')
                continue

            valor = int(entrada)

            if minimo is not None and valor < minimo:
                print(f'ERRO! Por favor digite um valor maior ou igual {minimo}')
                continue
            if maximo is not None and valor > maximo:
                print(f'ERRO! Por favor digite um valor menor ou igual a {maximo}')
                continue
        except ValueError:
            print('ERRO! Por favor digite um número inteiro válido.')
        else:
            return  valor


def menu(lista):
    linha()
    for i,item in enumerate(lista, start=1):
        print(f'{i} -> {item}')

    linha()
    opcao = ler_int('Sua opção: ',
                  minimo= 1,
                  maximo= len(lista))
    return opcao


def cadastrar_pessoa(lista):
    pessoa = {'nome' : ler_nome('Nome: ' ), 'idade' : ler_int('Idade: ',
                                                                minimo=1)}
    nova_lista = lista.append(pessoa)

    return nova_lista


def listar_pessoas(lista):
    if len(lista) == 0:
        print('Nenhuma pessoa Cadastrada')
    else:
        linha()
        print('Lista de Pessoas'. center(30))
        linha(60)
        for i,pessoa in enumerate(lista,start=1):
            print(f'{i:>2}-> Nome: {pessoa["nome"]:<20} | Idade: {pessoa["idade"]:>4}')
        linha(60)


def salvar_dados(lista):
    """
    Recebe a lista de pessoas e salva no arquivo dados.txt
    Formato de cada linha:
    nome;idade
    """
    with open('Dados/dados.txt', 'w') as arquivo:
        for pessoa in lista:
            arquivo.write(f'{pessoa["nome"]};{pessoa["idade"]}\n')


def carregar_dados():
    """
    Lê o arquivo dados.txt e devolve uma lista de dicionários
    Cada dicionário representa uma pessoa
    """
    lista = []

    try:
        with open('Dados/dados.txt', 'r') as arquivo:
            for l in arquivo:
                lin = l.strip()
                dados = lin.split(';')
                idade = int(dados[1])
                pessoa = {'nome' : dados[0], 'idade': idade}
                lista.append(pessoa)

    except FileNotFoundError:
        print('Arquivo não encontrado')

        return lista
    else:
        return lista