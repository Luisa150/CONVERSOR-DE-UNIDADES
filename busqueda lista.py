numeros = []

for i in range(10):
    num = int(input(f"Ingrese el número {i + 1}: "))
    numeros.append(num)

buscar = int(input("Ingrese el número que desea buscar: "))

encontrado = False

for num in numeros:
    if num == buscar:
        encontrado = True

if encontrado:
    print("El número sí está en la lista.")
else:
    print("El número no está en la lista.")
