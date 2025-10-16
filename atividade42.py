# Cadastro de Produtos
# Peça o nome e preço de 5 produtos usando um laço for.
# Ao final, exiba o nome de todos e a soma total dos preços.
nomes = []
soma_precos = 0
for i in range(5):
    nome = input(f"Nome do produto {i+1}: ")
    preco = float(input(f"Preço do produto {i+1}: R$ "))
    nomes.append(nome)
    soma_precos += preco
print("\nProdutos cadastrados:")
for nome in nomes:
    print(nome)
print(f"\nSoma total dos preços: R$ {soma_precos:.2f}")
