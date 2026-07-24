suma = 0
for i in range(1, 5 + 1, 1):
    nota = float(input())
    while nota < 0 or nota > 100:
        print("nota invalida")
        nota = float(input())
        suma = suma + nota
        if i == 1:
            mayor = nota
            menor = nota
        else:
            if nota > mayor:
                mayor = nota
            else:
                if nota < menor:
                    menor = nota
prom = suma / 5
if prom >= 60:
    print("aprobo")
else:
    print("reprobo")
print(prom)
mayor = float(input())
print(menor)
print(mayor)