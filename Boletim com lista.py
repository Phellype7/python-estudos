alunos = []
while True:
    nome = input("Nome: ")
    nota1 = float(input("Nota 1: "))
    nota2 = float(input("Nota 2: "))

    media = (nota1 + nota2) / 2
    alunos.append([nome, nota1, nota2, media])

    continuar = input("Deseja continuar? [S/N] ").lower()

    if continuar == "n":
        print(f'Noº  NOME           MÉDIA')
        for num, (no,n1,n2,me) in enumerate(alunos):
            print(f'{num}    {no}            {me:.1f}')
        break

mostrar = int(input("Mostrar nota de qual aluno? [999 termina] "))

while mostrar != 999:
    if mostrar < len(alunos):
        nome, nota1, nota2, media = alunos[mostrar]
        print(f"As notas de {nome} são {nota1} e {nota2}")
    else:
        print("Aluno não encontrado!")

    mostrar = int(input("Mostrar nota de qual aluno? [999 termina] "))