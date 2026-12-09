def pedir_numero(numero):
    return float(input(numero))


def suma(a, b):
    return a + b

def resta(a, b):
    return a - b

def multiplicacion(a, b):
    return a * b

def division(a, b):
    if b == 0:
        return "Error: División por cero"
    return a / b

def imprimir_resultados():
    print(f"|+|Suma: {suma(a, b)}")
    print(f"|-|Resta: {resta(a, b)}")
    print(f"|*|Multiplicación: {multiplicacion(a, b)}")
    print(f"|/|División: {division(a, b)}")


#EL MAIN
a = pedir_numero("Número 1: ")
b = pedir_numero("Número 2: ")
imprimir_resultados()