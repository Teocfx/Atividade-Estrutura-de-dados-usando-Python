"""2. Calculadora de Desconto: Crie um programa que receba o preço de
um produto e um percentual de desconto. Exiba o novo valor."""

preco = float(input("Digite o preço da mercadoria" ))
desconto =float(input("Digite o desconto da mercadoria" ))

valorDesconto =  preco * desconto/100
precoDesconto = preco - valorDesconto

print(f"O novo valor com desconto é: R$ {precoDesconto:.2f}")