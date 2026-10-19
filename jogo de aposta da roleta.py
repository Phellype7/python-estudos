import random
import time

roleta = {'v': 'vermelho', 'p': 'preto'}
fichas = 1000

while True:
    print(f'SALDO: {fichas} FICHAS')
    aposta = int(input('''
1 - APOSTAR NO VERMELHO
2 - APOSTAR NO PRETO
3 - APOSTAR EM UM NUMERO
0 - SAIR
QUAL A SUA APOSTA? '''))

    if aposta == 0:
        print('SAINDO...')
        break

    qtd = int(input('VALOR DA APOSTA: '))

    if qtd <= 0:
        print('VALOR INVÁLIDO')

    elif qtd > fichas:
        print('VOCÊ NÃO TEM FICHAS SUFICIENTES')

    else:
        if aposta == 1:
            resultado = random.choice(list(roleta.values()))

            print(f'A ROLETA ESTA GIRANDO...')
            time.sleep(1)
            print(f'O RESULTADO FOI {resultado.upper()}!')

            if resultado == 'vermelho':
                fichas += qtd * 2
                print(f'PARABÉNS!! VOCÊ VENCEU A APOSTA, GANHOU {qtd * 2} FICHAS')
            else:
                fichas -= qtd
                print(f'NÃO FOI DESSA VEZ! VOCÊ PERDEU {qtd} FICHAS')

        if aposta == 2:
            resultado = random.choice(list(roleta.values()))

            print(f'A ROLETA ESTA GIRANDO...')
            time.sleep(1)
            print(f'O RESULTADO FOI {resultado.upper()}!')

            if resultado == 'preto':
                fichas += qtd * 2
                print(f'PARABÉNS!! VOCÊ VENCEU A APOSTA, GANHOU {qtd * 2} FICHAS')
            else:
                fichas -= qtd
                print(f'NÃO FOI DESSA VEZ! VOCÊ PERDEU {qtd} FICHAS')

        if aposta == 3:
            num_rol = random.randint(0, 36)
            numero = int(input('QUAL O NUMERO DA APOSTA? '))

            if numero < 0 or numero > 36:
                print('A ROLETA SÓ VAI ATÉ 36!')
            else:
                print(f'A ROLETA ESTA GIRANDO...')
                time.sleep(1)
                print(f'O RESULTADO FOI {num_rol}!')

                if numero == num_rol:
                    fichas += qtd * 36
                    print(f'PARABÉNS!! VOCÊ VENCEU A APOSTA, GANHOU {qtd * 36} FICHAS')
                else:
                    fichas -= qtd
                    print(f'NÃO FOI DESSA VEZ! VOCÊ PERDEU {qtd} FICHAS')

    if fichas <= 0:
        print('VOCÊ FALIU!')
        break