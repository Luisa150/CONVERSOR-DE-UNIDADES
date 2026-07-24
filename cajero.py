saldo = 2000000
opcion = 0
while opcion != 4:
    print("MENU")
    print("1.consultar saldo")
    print("2.consignar")
    print("3.retirar")
    print("4.salir")
    opcion = int(input())
    if opcion == 1:
        print("saldo actual: {}".format(saldo))
    else:
        if opcion == 2:
            print("ingrese el dinero a consignar")
            dinero = float(input())
            saldo = saldo + dinero
            print("nuevo saldo")
            dinero = float(input())
        else:
            if opcion == 3:
                print("ingrese el dinero a retirar")
                dinero = float(input())
                if dinero <= saldo:
                    saldo = saldo - dinero
                    print("retiro exitoso")
                    print("el saldo actualizado")
                else:
                    print("saldo insuficiente")
                    opcion = int(input())
                    if opcion == 4:
                        print("gracias por usar el cajero")
                    else:
                        print("opcion invalida")
