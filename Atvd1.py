quantidadeProdutos = int(input("Digite a quantidade de produtos no estoque: "))

quantidades = [0] * quantidadeProdutos  

for i in range(quantidadeProdutos): 
    quantidades[i] = float(input(f"Digite o preço do {i+1}° produto: "))

indice = int(input("Digite o indice do produto que deseja saber o preco: "))

if indice < quantidadeProdutos and indice >= 0:
    print("Preco do produto: " + quantidades[indice])
else:
    print("Indice invalido")
