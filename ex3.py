"""3. Analisador de Texto: Peça para o usuário digitar uma frase e mostre
quantos caracteres ela possui (usando len()) e qual o tipo do dado
(usando type()).
"""

frase = input("Digite uma frase: ")

quantChar = len(frase)
tipo = type(frase)

print(f"A frase tem {quantChar} caracteres e é do tipo {tipo}")