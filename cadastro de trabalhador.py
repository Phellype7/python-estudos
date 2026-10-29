import datetime
ano_atual = datetime.date.today().year
cadastro = {}

nome = input('Nome: ')
nasc = int(input('Ano de nascimento: '))
ctps = int(input('Carteira de trabalho (0 = não tem): '))

cadastro['nome'] = nome
cadastro['idade'] = ano_atual - nasc
cadastro['carteira'] = ctps

if ctps == 0:

    print(f'- Nome: {cadastro["nome"]}')
    print(f'- Idade: {cadastro["idade"]}')
    print(f'- CTPS: {ctps}')

else:
    contr = int(input('Ano de contratação: '))
    sala = float(input('Salário: R$'))

    cadastro['contrato'] = contr
    cadastro['salario'] = sala
    cadastro['aposentadoria'] = cadastro['idade'] + ((cadastro['contrato'] + 35) - ano_atual)

    print(f'- Nome: {cadastro["nome"]}')
    print(f'- Idade: {cadastro["idade"]}')
    print(f'- CTPS: {cadastro["carteira"]}')
    print(f'- Contratação: {cadastro["contrato"]}')
    print(f'- Salário: {cadastro['salario']}')
    print(f'- Aposentadoria: {cadastro["aposentadoria"]}')