numeros = []

for i in range(10):
    num = int(input(f"Ingrese el número {i + 1}: "))
    numeros.append(num)

mayor = numeros[0]
menor = numeros[0]
suma = 0

for num in numeros:
    suma += num

if num > mayor:
        mayor = num
        if num < menor:
            menor = num

promedio = suma / 10

contador = 0

for num in numeros:
    if num > promedio:
        contador += 1

print("Mayor:", mayor)
print("Menor:", menor)
print("Promedio:", promedio)
print("Cantidad de números por encima del promedio:", contador)