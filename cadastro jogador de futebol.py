cadastro = {}
gol_tot = 0
list_gol = []

nome = input('Nome do jogador: ')
partidas = int(input(f'Quantas partidas {nome} jogou? '))

cadastro['jogador'] = nome
cadastro['jogos'] = partidas

for i in range(partidas):

    gols = int(input(f'Quantos gols na partida {i+1}? '))
    list_gol.append(gols)
    gol_tot += gols

cadastro['gols'] = list_gol
cadastro['total'] = gol_tot

print(f'O jogador {nome} jogou {partidas} partidas.')
for i in range(partidas):
    print(f'Na partida {i+1}, fez {list_gol[i]} gols')

print(f'Total de gols: {gol_tot}')
