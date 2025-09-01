qtdDias = int(input("Digite a quantidade de dias: "))

frequencias = [0] * qtdDias  
soma = 0

for i in range(qtdDias): 
    frequencia = int(input(f"Digite a frequencia de alunos do {i+1}° dia: "))
    frequencias[i] = frequencia
    soma += frequencia

maior = max(frequencias)
menor = min(frequencias)
media = soma / qtdDias

diaMaior = 0
diaMenor = 0

for i in range(qtdDias):   
    if frequencias[i] == maior:
        diaMaior = i + 1
    if frequencias[i] == menor:
        diaMenor = i + 1

print(f"Media de presenças: {media}")
print(f"Dia com mais presença: {diaMaior}° dia")
print(f"Dia com menos presença: {diaMenor}° dia")
