"""7. Maior de Três: Peça três números ao usuário e utilize as funções max()
e min() para mostrar qual é o maior e qual é o menor deles"""

numero1 = int(input("Digite o primeiro número" ))
numero2 = int(input("Digite o segundo número" ))
numero3 = int(input("Digite o terceiro número" ))

maiorNumero = max(numero1,numero2,numero3)
menorNumero = min(numero1,numero2,numero3)

print(f"O maior número digitado foi {maiorNumero} ")
print(f"O menor número digitado foi {menorNumero} ")