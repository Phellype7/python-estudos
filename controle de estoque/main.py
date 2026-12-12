with open('produtos.txt', 'r', encoding='utf-8') as arquivo:
    linhas = arquivo.readlines()
with open("produtos_formatados.txt", "w", encoding="utf-8") as novo:
    for linha in linhas:
        dados = linha.strip().split(";")
        codigo = dados[0].zfill(4)
        nome = dados[1].strip().title()
        marca = dados[2].strip().title()
        valor = 'R$ ' + dados[3].strip()
        novo.write(codigo + ";" + nome + ";" + marca + ";" + valor + "\n")

codigos = []
qtds = []
with open('estoque.txt', 'r', encoding='utf-8') as arquivo:
    linhas = arquivo.readlines()
    for linha in linhas:
        dados = linha.strip().split(";")
        codigos.append(dados[0].strip())
        qtds.append(int(dados[1].strip()))
with open('vendas.txt', 'r', encoding='utf-8') as arquivo:
    linhas = arquivo.readlines()
    for linha in linhas:
        dados = linha.strip().split(";")
        codigo = dados[0].strip()
        operacao = dados[1].strip()
        qtd = int(dados[2].strip())
        for i in range(len(codigos)):
            if codigos[i] == codigo:
                posicao = i
