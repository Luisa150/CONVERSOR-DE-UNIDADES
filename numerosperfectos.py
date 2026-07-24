for num in range(1, 500 + 1, 1):
    suma = 0
    for divisor in range(1, num, 1):
        if num % divisor == 0:
            suma = suma + divisor
        if suma == num:
            print(num)
