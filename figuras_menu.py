print("MENU")
print("1. area de un circulo")
print("2. area de un rectangulo")
print("3. area de un triangulo")
print("4. perimetro de un cuadrado")
print("5. salir")

opcion = int(input("seleccione una opcion: "))
if opcion == 1:
    radio = float(input("ingrese el radio : "))
    area = 3.1416 * radio ** 2
    print("El area del circulo:", area)

elif opcion == 2:
        base = float(input("ingrese la base : "))
        altura = float(input("ingrese la altura : "))
        area = base * altura
        print("El area del rectangulo:", area)
    
elif opcion == 3:
        base = float(input("ingrese la base : "))
        altura = float(input("ingrese la altura : "))
        area = (base * altura) / 2
        print("El area del triangulo:", area)
    
elif opcion == 4:
        lado = float(input("ingrese el lado del cuadrado: "))
        perimetro = lado * 4
        print("El perimetro del cuadrado:", perimetro)
    
elif opcion == 5:
        print("programa finalizado.")
    
else:
        print("opcion invalida.")