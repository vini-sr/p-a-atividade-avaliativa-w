################################################################
# Descrição: Calcula o quociente inteiro usando um laco.
# Parâmetros de entrada: Dividendo e divisor.
# Valores de saída: Quociente inteiro da divisao.
# Autor: Vinicius Lee
################################################################

dividendo = int(input("Digite o dividendo: "))
divisor = int(input("Digite o divisor: "))

if divisor == 0:
    print("Nao e possivel dividir por zero.")
else:
    quociente = 0
    resto = abs(dividendo)
    valor_divisor = abs(divisor)

    while resto >= valor_divisor:
        resto = resto - valor_divisor
        quociente = quociente + 1

    if (dividendo < 0 and divisor > 0) or (dividendo > 0 and divisor < 0):
        quociente = -quociente

    print("Quociente inteiro:", quociente)
