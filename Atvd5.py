qtd = int(input("Digite a quantidade de funcionarios: "))

funcionarios = [0] * qtd

for i in range(qtd):
    numFuncionarios = int(input(f"Digite o numero de identificacao do {i + 1}° funcionario: "))
    funcionarios[i] = numFuncionarios


num = int(input("\nDigite o numero de identificacao: "))

for i in range(qtd):
    if num == funcionarios[i]:
        indice = i + 1
        print("Posicao no indice do funcionario: " + indice)
    else:
        print("Esse funcionario não existe")

