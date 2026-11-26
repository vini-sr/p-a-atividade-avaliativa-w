################################################################
# Descrição: Conta os numeros impares e calcula o percentual.
# Parâmetros de entrada: 10 numeros inteiros.
# Valores de saída: Quantidade e percentual de numeros impares.
# Autor: Vinicius Lee
################################################################

a = []
impares = 0

for i in range(10):
    valor = int(input("Digite um numero inteiro: "))
    a.append(valor)

    if valor % 2 != 0:
        impares = impares + 1

percentual = impares / 10 * 100

print("Quantidade de impares:", impares)
print("Percentual de impares:", percentual, "%")
