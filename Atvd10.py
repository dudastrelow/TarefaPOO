fluxos = [0] * 24  
soma = 0

for i in range(24): 
    fluxo = int(input(f"Digite o fluxo de veiculos a(s) {i+1} hora(s): "))
    fluxos[i] = fluxo
    soma += fluxo

maior = max(fluxos)
menor = min(fluxos)
media = soma / 24

horaMaior = 0
horaMenor = 0

for i in range(24):   
    if fluxos[i] == maior:
        horaMaior = i + 1
    if fluxos[i] == menor:
        horaMenor = i + 1

print(f"Media de veiculos em um periodo: {media}")
print(f"Horario com mais fluxo: {horaMaior} hora(s)")
print(f"Horario com menos fluxo: {horaMenor}° horas(s)")
