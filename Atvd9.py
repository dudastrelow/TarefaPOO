qtd = int(input("Digite a quantidade de funcionarios: "))

salarios = [0] * qtd
salariosReajuste = [0] * qtd

for i in range(qtd):
    salario = float(input(f"Digite o salario do {i + 1}° funcionario: "))
    salarios[i] = salario

for i in range(qtd):
    salariosReajuste[i] = salarios[i] * 1.1  
    print(f"Salario reajustado do {i + 1}° funcionario: {salariosReajuste[i]}")

for i in range(qtd):
    if salariosReajuste[i] > 5000:
        print(f"O funcionario {i + 1} agora recebe acima de 5000 mil")
