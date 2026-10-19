import random
import time
jogadores = {}

for i in range(4):
    resultado = random.randint(1, 6)
    jogadores[f"Jogador {i+1}"] = resultado

for jogador, resultado in jogadores.items():
    print(f'{jogador} tirou {resultado}')
    time.sleep(0.7)

print('RANKING DOS JOGADORES')

for jogador in sorted(jogadores, key=jogadores.get, reverse=True):
    print(f"{jogador}: {jogadores[jogador]}")
    time.sleep(0.7)