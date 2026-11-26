################################################################
# Descrição: Mostra as potências de base 3 do expoente 0 ao 15.
# Parâmetros de entrada: Não possui.
# Valores de saída: Resultado das potências de base 3.
# Autor: Vinicius Lee
################################################################

resultado = 1

for expoente in range(16):
    print("3 elevado a", expoente, "=", resultado)
    resultado = resultado * 3
