
# PARTE 1: formatar as contas

with open("contas.txt", "r", encoding="utf-8") as arquivo:
    linhas = arquivo.readlines()

with open("contas.txt", "w", encoding="utf-8") as arquivo:
    for linha in linhas:
        dados = linha.strip().split(";")

        numero = dados[0]
        nome = dados[1].strip().title()
        cpf = dados[2].strip().replace(".", "").replace("-", "")
        tipo = dados[3].strip().lower()

        if len(cpf) != 11 or not cpf.isdigit():
            cpf = "CPF INVALIDO"

        codigo = numero[-3:]

        if tipo == "corrente":
            codigo += "C"
        elif tipo == "poupanca":
            codigo += "P"
        elif tipo == "salario":
            codigo += "S"

        arquivo.write(codigo + ";" + nome + ";" + cpf + "\n")


# PARTE 2: carregar os saldos

numeros_contas = []
valores_saldos = []

with open("saldos.txt", "r", encoding="utf-8") as arquivo:
    for linha in arquivo:
        dados = linha.strip().split(";")

        numeros_contas.append(dados[0])
        valores_saldos.append(float(dados[1]))


# PARTE 3: atualizar as operacoes

erros = []

with open("operacoes.txt", "r", encoding="utf-8") as arquivo:
    for linha in arquivo:
        dados = linha.strip().split(";")

        conta = dados[0]
        operacao = dados[1].upper()
        valor = float(dados[2])

        posicao = -1

        for i in range(len(numeros_contas)):
            if numeros_contas[i] == conta:
                posicao = i

        if posicao == -1:
            erros.append("Conta " + conta + ": conta nao encontrada")

        elif operacao == "DEPOSITO":
            valores_saldos[posicao] += valor

        elif operacao == "SAQUE":
            if valores_saldos[posicao] >= valor:
                valores_saldos[posicao] -= valor
            else:
                erros.append("Conta " + conta + ": saldo insuficiente para saque")

        elif operacao == "TRANSFERENCIA":
            destino = dados[3]
            posicao_destino = -1

            for i in range(len(numeros_contas)):
                if numeros_contas[i] == destino:
                    posicao_destino = i

            if posicao_destino == -1:
                erros.append("Transferencia: conta de destino nao encontrada")

            elif valores_saldos[posicao] >= valor:
                valores_saldos[posicao] -= valor
                valores_saldos[posicao_destino] += valor

            else:
                erros.append("Conta " + conta + ": saldo insuficiente para transferencia")


# PARTE 4: salvar os saldos atualizados

with open("saldos_atualizados.txt", "w", encoding="utf-8") as arquivo:
    for i in range(len(numeros_contas)):
        linha = numeros_contas[i] + ";" + format(valores_saldos[i], ".2f") + "\n"
        arquivo.write(linha)


# PARTE 5: salvar as operacoes rejeitadas

with open("operacoes_rejeitadas.txt", "w", encoding="utf-8") as arquivo:
    for erro in erros:
        arquivo.write(erro + "\n")


print("Arquivos criados com sucesso!")