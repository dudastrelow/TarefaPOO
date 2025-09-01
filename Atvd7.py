qtd = int(input("Digite qa quantidade de compromissos: "))

compromissos = [0] * qtd

for i in range(qtd):
    compromisso = (input(f"Digite o {i + 1}° compromisso(s): "))
    compromissos[i] = compromisso

indice = int(input("\nDigite o indice que deseja: ")) - 1

if indice < qtd and indice >= 0:
    print("Compromisso: " + compromissos[indice])

else:
    print("Indice não encontrado")


