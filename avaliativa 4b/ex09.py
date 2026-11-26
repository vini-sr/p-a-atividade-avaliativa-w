################################################################
# Descrição: Le os vetores A e B e junta os valores no vetor C.
# Parâmetros de entrada: 12 valores validos para A e 12 para B.
# Valores de saída: Vetor C com 24 elementos.
# Autor: Vinicius Lee
################################################################

a = []
b = []

print("Digite valores para A que sejam divisiveis por 2 ou 3.")

while len(a) < 12:
    valor = int(input("Digite um valor para A: "))

    if valor % 2 == 0 or valor % 3 == 0:
        a.append(valor)
    else:
        print("Valor invalido. Tente novamente.")

print("Digite valores para B que nao sejam multiplos de 5.")

while len(b) < 12:
    valor = int(input("Digite um valor para B: "))

    if valor % 5 != 0:
        b.append(valor)
    else:
        print("Valor invalido. Tente novamente.")

c = a + b

print("Elementos do vetor C:")
for valor in c:
    print(valor)
