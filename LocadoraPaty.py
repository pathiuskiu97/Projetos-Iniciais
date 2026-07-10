#Locadora da Paty

#Lista de títulos disponíveis
#Nome, gênero, disponível (D = Disponível, I = Indisponível)
filmes = [
    ['Os Vingadores', 'ação', 'D'],
    ['A Era do Gelo 1', 'animação', 'I'],
    ['Toy Story 1', 'animação', 'D'],
    ['Batman', 'ação', 'D'],
    ['Encanto', 'animação', 'I'],
    ['Homem Aranha', 'ação', 'I'],
    ['Espião Infiltrado', 'comédia', 'D'],
    ['Até Que A Sorte Nos Separe', 'comédia', 'I'],
    ['Fratura', 'drama', 'D']
]

continuar = True

while continuar:
    #Menu inicial
    opcao = input(
        'O que você deseja fazer?\n'
        '1 - Buscar filme\n'
        '2 - Cadastrar filme\n'
        '3 - Ver catálogo de filmes\n'
        '4 - Sair\n'
        'Opção: '
    )

    #Opção 1: Buscar filme
    if opcao == '1':
        filme = input('Digite o nome do filme: ')
        encontrado = False

        for filme_item in filmes:
            if filme_item[0].lower() == filme.lower():  # .lower() retorna uma nova string com todas as letras maiúsculas convertidas para minúsculas.
                encontrado = True  # verdadeiro

                if filme_item[2] == 'D':
                    print('Filme disponível')
                else:
                    print('Filme indisponível')

                break

        if not encontrado:
            print('Filme não encontrado')

    #Opção 2: Cadastrar filme
    elif opcao == '2':
        novo_filme = input('Nome do novo filme: ')
        novo_genero = input('Gênero do novo filme: ')

        filmes.append([novo_filme, novo_genero, 'D'])

        print('\nFilme cadastrado com sucesso!\n')

        for filme in filmes:
            print(filme)

    #Opção 3: Catálogo de filmes
    elif opcao == '3':
        for filme in filmes:
            status = "Disponível" if filme[2] == 'D' else "Indisponível"  #Para alterar a sigla
            print(f"{filme[0]} - {filme[1]} - {status}")

    #Opção 4: Sair
    elif opcao == '4':
        continuar = False

    #Opção inválida
    else:
        print('Opção inválida.')