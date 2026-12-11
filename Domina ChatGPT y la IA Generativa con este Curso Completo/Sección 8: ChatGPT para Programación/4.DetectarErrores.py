import random

def calcular_promedio(lista_numeros):
    """Calcula el promedio de una lista de números."""
    suma = sum(lista_numeros)
    promedio = suma / len(lista_numeros) # Puede fallar si la lista está vacía
    return promedio

def generar_lista():
    """Genera una lista con 5 números aleatorios."""
    lista = []
    for i in range(5):
        numero = random.randint(1, 100)
        lista.append(numero)
    return lista

def main():
    print("Generando lista de números aleatorios...")
    numeros = generar_lista()
    print("Lista generada:", numeros)

    print("\nCalculando el promedio...")
    promedio = calcular_promedio(numeros)  # Puede fallar si la lista está vacía
    print("El promedio es:", promedio)

    print("\nAccediendo al sexto elemento de la lista...")
    print(numeros[5])  # Error de índice (solo hay 5 elementos)

    print("\nDivisión entre cero...")
    resultado = 10 / 0  # Error de división por cero

    print("\nIntentando acceder a una variable no definida...")
    print(variable_no_existente)  # Error de referencia

    print("\nConcatenando número con texto incorrectamente...")
    mensaje = "El número generado es: " + numeros[0]  # Error de tipo de datos
    print(mensaje)

if __name__ == "__main__":
    main()
