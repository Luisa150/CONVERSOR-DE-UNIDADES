import random

numero = random.randint(1, 100)
intentos = 0

while True:
    adivina = int(input("Adivina el número: "))
    intentos += 1
    if adivina > numero:
        print("muy alto")
    elif adivina < numero:
        print("muy bajo")
    else:
        print("¡correcto!")
        break

    print("Intentos:" ,intentos )
       