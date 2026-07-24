# "ingrese un numero decimal"
numero = int(input())
binario = ""
while numero > 0:
    residuo = numero % 2
    binario = str(residuo) + binario
    numero = int(numero) // 2
print("el numero en binario es:" + binario)
