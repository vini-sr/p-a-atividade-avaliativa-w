################################################################
# Descrição: Monta o vetor B com a soma de 1 ate cada valor de A.
# Parâmetros de entrada: 20 numeros inteiros para o vetor A.
# Valores de saída: Elementos do vetor B.
# Autor: Vinicius Lee
################################################################

a = []
b = []

for i in range(20):
    valor = int(input("Digite um numero: "))
    a.append(valor)

for valor in a:
    soma = 0

    for numero in range(1, valor + 1):
        soma = soma + numero

    b.append(soma)

print("Elementos do vetor B:")
for valor in b:
    print(valor)
