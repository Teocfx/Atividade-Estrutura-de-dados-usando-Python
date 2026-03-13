"""10.Estatísticas de Lista: Crie uma função que receba uma lista de 5
números inseridos pelo usuário. A função deve retornar o maior valor, o
menor e a soma total.
"""

def lista ():
    
    maior_numero = max(numeros)
    menor_numero = min(numeros)
    soma_numeros = sum(numeros)
   
    int(input("Digite 5 números"))

numeros= []
print("Por favor, insira 5 números:")
for i in range(5):
    numero = int(input(f"Número {i+1}: "))
    numeros.append(numero)

maior_numero = max(numeros)
menor_numero = min(numeros)
soma_numeros = sum(numeros)
print(f"O maior número é: {maior_numero}")
print(f"O menor número é: {menor_numero}")
print(f"A soma total dos números é: {soma_numeros}")