quantidadeAtletas = int(input("Digite a quantidade de Atletas que participaram: "))

quantidades = [0] * quantidadeAtletas  
somaPontuacao = 0
somaMedia = 0

for i in range(quantidadeAtletas): 
    quantidades[i] = int(input(f"Digite a pontuação do atleta {i+1}: "))
    somaPontuacao += quantidades[i]

media = somaPontuacao / quantidadeAtletas

for i in range(quantidadeAtletas): 
    if quantidades[i] > media:
        somaMedia += 1

print("\nValor de todos os pontos dos atletas: ", somaPontuacao)
print("Valor médio das pontuações: ", media)
print("Quantidade de atletas que ficaram com a pontuação acima da média: ", somaMedia)
