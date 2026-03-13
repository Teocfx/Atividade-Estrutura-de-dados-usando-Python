"""4. Idade em Dias: Solicite o nome e a idade de uma pessoa. Calcule e
exiba: "Olá [nome], você já viveu aproximadamente [idade * 365] dias"."""

idade = int(input("Digite sua idade"))
nome = input("Digite seu nome")

idadeDias = idade * 365

print(f"Olá {nome}, você já viveu aproximadamente {idadeDias} dias.")