horas = float(input("ingrese las horas trabajadas:"))
valor_hora = 15000
if horas <= 40:
    salario_bruto = horas 
    valor_hora
else:
    horas_extra = horas - 40
    salario_bruto =(40 * valor_hora) + (horas_extra * valor_hora * 1.5)
    if salario_bruto > 1500000:
        descuento = salario_bruto * 0.04
    else:
        descuento = 0

    salario_neto = salario_bruto - descuento

    print("\nRESULTADOS")
    print("salario bruto:",salario_bruto)
    print("descuento:", descuento)
    print("salario neto:", salario_neto)
