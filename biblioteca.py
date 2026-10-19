biblioteca = [["Iracema", "José de Alencar", 1865],
              ["O CORTIÇO", "Aluísio Azevedo", 1890],
              ["Urupês", "Monteiro Lobato", 1918]]

print("""
0 - sair
1 - títulos antes de determinado ano
2 - verificar autor
3 - dados do acervo""")

while True:
    opcao = int(input("Qual opção? "))

    if opcao == 0:
        print("saindo...")
        break

    if opcao == 1:
        ano_corte = int(input("Ano de corte: "))
        titulos_corte = []

        for titulo, autor, ano in biblioteca:
            if ano < ano_corte:
                titulos = titulo.upper()
                titulos_corte.append([titulos, ano])

        if titulos_corte:
            print(titulos_corte)
        else:
            print("não tem livros antes deste ano de corte")

    elif opcao == 2:
        nome_autor = input("Nome do autor: ").strip().lower()
        encontrado = False

        for titulo, autor, ano in biblioteca:
            if nome_autor == autor:
                print(f"Tem livros do {nome_autor}")
                encontrado = True

        if not encontrado:
            print("Não tem esse autor na biblioteca")

    elif opcao == 3:
        for titulo, autor, ano in biblioteca:
            a_maius = autor.upper()
            t_title = titulo.title()
            print(f"Livro: {t_title} - Autor: {a_maius}")

    else:
        print("opção inválida")