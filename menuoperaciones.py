while True:
    print("MENU")
    print("1.SUMAR")
    print("2.RESTAR")
    print("3.MULTIPLICAR")
    print("4.DIVIDIR")
    print("5.POTENCIA")
    print("6.SALIR")
    print("SELECCIONE UNA OPCION")
    opcion = int(input())

    if opcion == 6:
        print("programa finalizado")
        print("fin")
    else:
        print("ingrese el primer numero")
        a = float(input())
        print("ingrese el segundo numero")
        b = float(input())
        if opcion == 1:
            resultado = a + b
            print(resultado)
        else:
            if opcion == 2:
                resultado = a - b
                print(resultado)
            else:
                if opcion == 3:
                    resultado = a * b
                    print(resultado)
                else:
                    if opcion == 4:
                        resultado = a / b
                        print(resultado)
                    else:
                        if opcion == 5:
                            resultado = a ** b
                            print(resultado)
