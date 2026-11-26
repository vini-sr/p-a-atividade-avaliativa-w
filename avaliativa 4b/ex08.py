################################################################
# Descrição: Monta o vetor B usando a regra do indice par ou impar.
# Parâmetros de entrada: 15 numeros reais para o vetor A.
# Valores de saída: Elementos calculados do vetor B.
# Autor: Vinicius Lee
################################################################

a = []
b = []

for i in range(15):
    valor = float(input("Digite um numero: "))
    a.append(valor)

for i in range(15):
    if (i + 1) % 2 == 0:
        resultado = a[i] / 2
    else:
        resultado = a[i] * 1.5

    b.append(resultado)

print("Elementos do vetor B:")
for valor in b:
    print(valor)
