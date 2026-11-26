################################################################
# Descrição: Le 20 temperaturas e calcula menor, maior e media.
# Parâmetros de entrada: 20 temperaturas em graus Celsius.
# Valores de saída: Menor temperatura, maior temperatura e media.
# Autor: Vinicius Lee
################################################################

a = []

for i in range(20):
    temperatura = float(input("Digite a temperatura: "))
    a.append(temperatura)

menor = a[0]
maior = a[0]
soma = 0

for temperatura in a:
    if temperatura < menor:
        menor = temperatura

    if temperatura > maior:
        maior = temperatura

    soma = soma + temperatura

media = soma / 20

print("Menor temperatura:", menor)
print("Maior temperatura:", maior)
print("Media:", media)
