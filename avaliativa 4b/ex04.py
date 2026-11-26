################################################################
# Descrição: Calcula a area dos comodos e a area total da casa.
# Parâmetros de entrada: Nome, largura e comprimento dos comodos.
# Valores de saída: Area de cada comodo e area total da residencia.
# Autor: Vinicius Lee
################################################################

area_total = 0

while True:
    nome = input("Digite o nome do comodo: ")
    largura = float(input("Digite a largura em metros: "))
    comprimento = float(input("Digite o comprimento em metros: "))

    area = largura * comprimento
    area_total = area_total + area

    print("Area do comodo", nome, ":", area, "m2")

    continuar = input("Deseja calcular outro comodo? (SIM/NAO): ").upper()

    if continuar == "NAO" or continuar == "NÃO":
        break

print("Area total da residencia:", area_total, "m2")
