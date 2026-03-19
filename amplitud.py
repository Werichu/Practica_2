import numpy as np
import copy
from collections import deque #importar colas de doble extremo (fifo)

numeros = np.random.permutation(9) + 1  # del 1 al 9 sin repetir
matriz = numeros.reshape(3,3)

print("Matriz inicial\n")
print(matriz)

matriz = matriz.tolist()  # convierte la matriz en una lista

# matriz objetivo
objetivo = [
    [1,2,3],
    [4,5,6],
    [7,8,9],
] 

# convertir la matriz a tupla
def matriz_a_tupla(m):
    return tuple(tuple(fila) for fila in m)

# generador de intercambios
def obtener_intercambios(m):
    intercambios = []
    for i in range(3):
        for j in range(3):
            for x in range(3):
                for y in range(3):
                    if (i, j) != (x, y):
                        nueva = copy.deepcopy(m)
                        nueva[i][j], nueva[x][y] = nueva[x][y], nueva[i][j]
                        intercambios.append(nueva)
    return intercambios

# busqueda en amplitud
def bfs(inicial):
    cola = deque()
    visitados = set()

    cola.append(inicial)
    visitados.add(matriz_a_tupla(inicial))

    while cola:
        actual = cola.popleft()

        if actual == objetivo:
            print("\n¡Matriz ordenada!")
            for fila in actual:
                print(fila)
            return True

        for vecino in obtener_intercambios(actual):
            clave = matriz_a_tupla(vecino)

            if clave not in visitados:
                visitados.add(clave)
                cola.append(vecino)

    return False

# mostrar mtriz ordenada
bfs(matriz)