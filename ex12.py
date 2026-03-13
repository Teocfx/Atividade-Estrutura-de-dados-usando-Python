"""12.O Desafio Final (Final Boss): Crie um sistema de cadastro para 3
alunos. Para cada aluno, guarde em um dicionário: nome, idade e uma
lista com 3 notas. No final, exiba o nome de cada aluno e sua média
formatada."""

aluno1= {"nome": "Alice", "idade": 20, "notas": [8, 7, 9]}
aluno2= {"nome": "joao", "idade": 22, "notas": [6, 8, 7]}
aluno3= {"nome": "pedro", "idade": 21, "notas": [9, 9, 8]}

alunos = [aluno1, aluno2, aluno3]
for aluno in alunos:
    nome = aluno["nome"]
    notas = aluno["notas"]
    media = sum(notas) / len(notas)
    print(f"{nome} - Média: {media:.2f}")