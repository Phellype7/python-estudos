funcionarios = [
    [" ana maria silva ", "ti", "PRJ-9988"],
    ["pedro henrique santos", "rh", "ADM-1234"],
    ["MARIA CLARA SOUZA", "financeiro", "FIN-5544"]
]

for nome_completo, setor, codigo_interno in funcionarios:

    crachas = []

    nome = nome_completo.strip().title().split(" ")[0]
    setor_id = setor.strip().upper()
    codigo = codigo_interno[4:]

    if len(setor_id) < 4:
        setor = setor_id + "X" * (4 - len(setor_id))
    else:
        setor = setor_id[:4]

    crachas.append(nome)
    crachas.append(setor)
    crachas.append(codigo)

    print(*crachas)