qtd = int(input("Digite o tamanho do vetor: "))

valores = [0] * qtd

for i in range(qtd):
    valor = int(input(f"Digite o {i + 1}° valor: "))
    valores[i] = valor


posicao1 = int(input("\nDigite a primeira posicao: ")) - 1

if posicao1 < qtd and posicao1 >= 0:
    posicao2 = int(input("\nDigite a segunda posicao: ")) - 1

    if posicao2 < qtd and posicao2 >= 0:
        soma = valores[posicao1] + valores[posicao2]
        print("Soma dos valores: " + soma)

    else:
        print("Indice não encontrado")
else:
    print("Indice não encontrado")


