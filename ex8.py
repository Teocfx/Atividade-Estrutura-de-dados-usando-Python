"""8. Tabuada Personalizada: Peça um número e exiba a tabuada dele de 1
a 10 utilizando a estrutura for e a função range()."""


numero = int(input("Digite um número pra ver a tabuada: "))

for i in range(1, 11):
    resultado = numero * i
    
    print(f"{numero} x {i} = {resultado}")