numeros = []
pares = []
impares = []

for i in range(20):
    num = int(input(f"Ingrese el número {i + 1}: "))
    numeros.append(num)

for num in numeros:
    if num % 2 == 0:
        pares.append(num)
    else:
        impares.append(num)

print("Lista completa:", numeros)
print("Números pares:", pares)
print("Números impares:", impares)