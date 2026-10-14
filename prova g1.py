biblioteca = [["Iracema", "José de Alencar", 1865],
              ["O CORTIÇO", "Aluisio Azevedo", 1890],
              ["Urupês", "Monteiro Lobato", 1918]]

print("""
0 - sair
1 - títulos antes de determinado ano
2 - verificar autor
3 - dados do acervo""")

for titulo, autor, ano in biblioteca:
    titulos_corte = []
    a_maius = autor.upper()
    t_title = titulo.title()
    
    opcao = int(input("Qual opção? "))
    
    if opcao == 0:
        print("saindo...")
        break
    
    if opcao == 1:
        ano_corte = int(input("Ano de corte: "))
        if ano < ano_corte:
            titulos = titulo.upper()
            titulos_corte.append(titulos)
            titulos_corte.append(ano)
            print(titulos_corte)
        else:
            print("não tem livros antes deste ano de corte")
            
    if opcao == 2:
        nome_autor = input("Nome do autor: ").title()
        if nome_autor in biblioteca:
            print(f"Tem livros do {nome_autor}").upper(nome_autor)
        else:
            print("Não tem esse autor na biblioteca")
            
    if opcao == 3:
        print(f"Livro: {t_title} - Autor: {a_maius}")



vendas = ["Teclados:150.0", "Mouse:80.0", "Monitor:900.0"]

preço_final =

            
                      
                
        
        









