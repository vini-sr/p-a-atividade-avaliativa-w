################################################################
# Descrição: Calcula a soma, a média e a quantidade de valores.
# Parâmetros de entrada: Valores positivos; negativo encerra.
# Valores de saída: Soma, média e quantidade de valores lidos.
# Autor: Vinicius Lee
################################################################

soma = 0
quantidade = 0

while True:
    valor = float(input("Digite um valor (negativo para parar): "))

    if valor < 0:
        break

    soma = soma + valor
    quantidade = quantidade + 1

if quantidade > 0:
    media = soma / quantidade
else:
    media = 0

print("Somatorio:", soma)
print("Media:", media)
print("Total de valores:", quantidade)
