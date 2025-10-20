nome_aluno = input("Digite o nome do aluno: ")

notas_aluno = []
for nota in range(4):
    nota = float(input("Digite a nota: "))
    notas_aluno.append(nota)
soma_notas =  0

for nota in notas_aluno:
    soma_notas += nota

media_aluno = soma_notas / len(notas_aluno)

print(f"A média de {nome_aluno} é: {media_aluno:.2f}")

if media_aluno >= 6.0:
    print("Status: Aprovado")
else:
    print("Status: Reprovado")
    


