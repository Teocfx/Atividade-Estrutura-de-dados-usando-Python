"""11.Dicionário de Preços: Crie um dicionário onde a chave é o nome de um
produto e o valor é o preço. Peça ao usuário para buscar um produto e
exiba o preço ou uma mensagem de "Não encontrado"""
produtos = {
    "livros": 50,
    "discos": 30,
    "filmes": 40,
    "jogos": 60,
}

pesquisa_produto = input("Digite o produto que deseja buscar: ").strip().lower()

if pesquisa_produto in produtos:
    print(f"O preço do {pesquisa_produto} é R${produtos[pesquisa_produto]}")
else:
    print("Produto não encontrado.")