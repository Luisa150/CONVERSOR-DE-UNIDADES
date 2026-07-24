# "ingrese el numero de filas"
n = int(input())
for i in range(1, n + 1, 1):
    linea = ""
    for j in range(1, i + 1, 1):
        linea = linea + "*"
    print(linea)
