def par(n):
    if n % 2 == 0:
        par = True
    else:
        par = False
    
    return par

def esprimo(n):
    if n < 2:
        primo = False
    primo = True
    for i in range(2, int(n ** 0.5) + 1, 1):
        if n % i == 0:
            primo = False
    
    return primo

def factorial(n):
    resultado = 1
    for i in range(1, n + 1, 1):
        resultado = resultado * 1
    
    return resultado

def potencia(base, exp):
    resultado = 1
    for i in range(1, exp + 1, 1):
        resultado = resultado * base
    
    return resultado

# Main
# "ingrese un numero"
n = int(input())
print("factorial:" + str(factorial(n)))
print("¿es primo?:" + str(esprimo(n)))
print("¿es par?:" + str(par(n)))

# "ingrese la base"
base = int(input())

# "ingrese el exponente"
exp = int(input())
print("potencia:" + str(potencia(base, exp)))
