intentos = 0
while True:
    clave = input("ingrese la contraseña: ")
    intentos += 1
    if clave == "admin123":
        break
    print("contraseña incorrecta.")
print("intentos:", intentos)