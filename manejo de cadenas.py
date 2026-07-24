numeros = []

for i in range(10):
    num = int(input(f"Ingrese el número {i + 1}: "))
    numeros.append(num)

for i in range(len(numeros)):
    for j in range(len(numeros) - 1 - i):
        if numeros[j] > numeros[j + 1]:
            aux = numeros[j]
            numeros[j] = numeros[j + 1]
            numeros[j + 1] = aux

print("Lista ordenada:")
print(numeros)
