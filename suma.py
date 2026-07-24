suma = 0
positivos = 0
negativos = 0
cantidad = 0

while True:
    num =int(input("ingrese un numero ( -1 para terminar): "))
    if num == -1:
        break
    suma += num
    cantidad += 1
    if num >= 0:
        positivos += 1
    else:
        negativos += 1
        if cantidad > 0:
            promedio = suma / cantidad
        else:
            promedio = 0
            print("suma:", suma)
            print("positivos:", positivos)
            print("negativos:", negativos)
            print("promedio:", promedio)