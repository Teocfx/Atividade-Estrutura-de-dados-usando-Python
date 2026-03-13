"""1. Conversor de Medidas: Peça ao usuário uma distância em metros e
exiba o valor convertido em centímetros e milímetros.
"""

distanciaMetros = float(input("Digite a distância em metros "))

distanciaCm = distanciaMetros*100  
distanciaMm = distanciaMetros * 1000

print(distanciaCm)
print(distanciaMm)