"""6. Par ou Ímpar: Crie um programa que peça um número inteiro e diga se
ele é par ou ímpar usando o operador de resto % (Dica: use if/else).
  """

numero= int(input("Digite um número inteiro!"))

if (numero % 2 ==0):
    print(f"O número {numero} é par")

else:
    print(f"O número {numero} é impar")
    