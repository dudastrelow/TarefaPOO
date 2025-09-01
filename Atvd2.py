qtd = int(input("Digite a quantidade de funcionarios: "))

funcionarios = [0] * qtd

for i in range(qtd):
    nomeFuncionarios = input(f"Digite o nome do {i + 1}° funcionario: ")
    funcionarios[i] = nomeFuncionarios


nome = input("\nDigite um nome: ")

if nome in funcionarios:
    print("Esse funcionario existe \nFuncionario: " + nome)
else:
    print("Esse funcionario não existe")

