def pedir_numeros():
   while True:
        try:
            a = float(input('Ingrese el primer número: '))
            break
        except ValueError:
            print('Error: Por favor ingrese números válidos.')
   while True:
        try:
            b = float(input('Ingrese el segundo número: '))
            break
        except ValueError:
            print('Error: Por favor ingrese números válidos.')
   return a, b
def pedir_numeros_divi():
    while True:
     try:
        a=float(input('Ingrese el primer número: '))
        break
     except ValueError:
        print('Error: Por favor ingrese un número válido.')     
    while True:
        try:
            b = float(input('Ingrese el segundo número (no puede ser cero): '))
            if b == 0:
                print('Error: El divisor no puede ser cero. Intente nuevamente.')
            else:
                return a, b
        except ValueError:
            print('Error: Por favor ingrese un número válido.')