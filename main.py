from operaciones import sumar, restar, multiplicar, dividir, potencia
from validaciones import pedir_numeros, pedir_numeros_divi
def main():
    operaciones = {'1': sumar, '2': restar, '3': multiplicar, '4': dividir, '5': potencia}
    while True:
        mostrar_menu()
        opcion = input('Seleccione una opción: ')
        if opcion == '0':
            print('Saliendo de la calculadora...')
            break
        elif opcion in operaciones:
            if opcion == '4':
                a, b = pedir_numeros_divi()
            else:
                a, b = pedir_numeros()
            resultado = operaciones[opcion](a, b)
            print(f'El resultado de la operación es: {resultado}')
        else:
            print('Opción inválida. Por favor seleccione una opción válida.')
def mostrar_menu():
    print('\n------Calculadora------')
    print('¿Qué operación desea realizar?')
    print('1. Sumar')
    print('2. Restar')
    print('3. Multiplicar')
    print('4. Dividir')
    print('5. Potencia')
    print('0. Salir')
if __name__ == "__main__":
    main()