################################################################
# Descrição: Calcula o total de grãos de trigo em um tabuleiro.
# Parâmetros de entrada: Não possui.
# Valores de saída: Total de grãos nas 64 casas.
# Autor: Vinicius Lee
################################################################

graos = 1
total = 0

for casa in range(1, 65):
    total = total + graos
    print("Casa", casa, ":", graos, "graos")
    graos = graos * 2

print("Total de graos:", total)
