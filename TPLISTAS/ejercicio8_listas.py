#8) Crear una matriz con las notas de 5 estudiantes en 3 materias.
#● Mostrar el promedio de cada estudiante.
#● Mostrar el promedio de cada materia.

import random

filas = 5
columnas = 3

matriz_notas = []

for i in range(filas):
    fila = []
    for j in range(columnas):
        nota = random.randint(1, 10)
        fila.append(nota)
    matriz_notas.append(fila)

print("Notas:")
for fila in matriz_notas:
    print(fila)

print("\nPromedio de cada estudiante:")
for i in range(filas):
    suma = 0
    for j in range(columnas):
        suma += matriz_notas[i][j]
    promedio = suma / columnas
    print(f"Estudiante {i+1}: {promedio:.2f}")
    
print("\nPromedio de cada materia:")
for j in range(columnas):
    suma = 0
    for i in range(filas):
        suma += matriz_notas[i][j]
    promedio = suma / filas
    print(f"Materia {j+1}: {promedio:.2f}")


