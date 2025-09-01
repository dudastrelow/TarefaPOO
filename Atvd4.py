quantidadeDias = int(input("Digite a quantidade de dias que voce deseja registrar: "))

gastos = [0] * quantidadeDias  
somaGastos = 0

for i in range(quantidadeDias): 
    gasto = float(input(f"Digite o gasto do {i+1}° dia: "))
    gastos[i] = gasto
    somaGastos += gastos[i]

maior = max(gastos)
menor = min(gastos)

diaMaior = 0
diaMenor = 0

print("\nValor total dos gastos: ", somaGastos)

for i in range(quantidadeDias):   
    if gastos[i] == maior:
        diaMaior = i + 1
        print(f"Dia com maior gasto: {diaMaior}° dia \nValor: {maior:.2f}")

for i in range(quantidadeDias):   
    if gastos[i] == menor:
        diaMenor = i + 1
        print(f"Dia com menor gasto: {diaMenor}° dia \nValor: {menor:.2f}")
