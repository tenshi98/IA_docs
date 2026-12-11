#CÓDIGO SIN MODULACIÓN

import random

numeros = [random.randint(1, 100) for _ in range(5)]
print("Lista generada:", numeros)

suma = sum(numeros)
promedio = suma / len(numeros)
print("El promedio es:", promedio)

pares = [num for num in numeros if num % 2 == 0]
print("Números pares:", pares)

#PEDIRLE A CHATGPT QUE MODULE EL CÓDIGO

import random

def generar_lista(cantidad):
    """Genera una lista de números aleatorios."""
    return [random.randint(1, 100) for _ in range(cantidad)]

def calcular_promedio(lista):
    """Calcula el promedio de una lista de números."""
    return sum(lista) / len(lista) if lista else 0

def filtrar_pares(lista):
    """Devuelve una lista con los números pares."""
    return [num for num in lista if num % 2 == 0]

# Uso de funciones
numeros = generar_lista(5)
print("Lista generada:", numeros)
print("El promedio es:", calcular_promedio(numeros))
print("Números pares:", filtrar_pares(numeros))
