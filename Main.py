import numpy as np
import copy

numeros = np.random.permutation(9) + 1  # del 1 al 9 sin repetir
matriz = numeros.reshape(3,3)

print("Matriz inicial\n")
print(matriz)

matriz = matriz.tolist() # convierte la matriz en una lista

#matriz objetivo
objetivo = [
    [1,2,3],
    [4,5,6],
    [7,8,9],
] 

visitados = set()

#convertir la matriz a tupla
def matriz_a_tupla(m):
    return tuple(tuple(fila) for fila in m)

# generador de intercambios
def obtener_intercambios(m):
    intercambio = []
    for i in range(3):
        for j in range(3):
            for x in range(3):
                for y in range(3):
                    if (i, j) != (x, y):
                        nueva = copy.deepcopy(m)
                        nueva[i][j], nueva[x][y] = nueva[x][y], nueva[i][j]
                        intercambio.append(nueva)
    return intercambio

# busqueda en profundidad
def dfs(m, profundidad=0, limite=20):
    if m == objetivo:
        print("\n¡Matriz ordenada!")
        for fila in m:
            print(fila)
        return True

    if profundidad > limite:
        return False

    clave = matriz_a_tupla(m)

    if clave in visitados:
        return False

    visitados.add(clave)

    for vecino in obtener_intercambios(m):
        if dfs(vecino, profundidad + 1, limite):
            return True

    return False

dfs(matriz)
