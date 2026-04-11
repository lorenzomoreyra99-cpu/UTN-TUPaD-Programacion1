matriz=[1,2,3,4,5,6]
matriz[2]=10
matriz.append(7)
print(f"{matriz}")


filas = 3
columnas = 4

matriz_personas=[[0] * columnas for persona in range(filas)]

print("Ingrese los datos para la matriz: ")
for i in range(filas):
    for j in range(columnas):
            matriz_personas[i][j] = input(f"Ingresar el valor para la posicion {i+1} {j+1}: ")

print("Datos ingresados")
for i in range(filas):
      for j in range(columnas):
            print(f"Indice [{i}][{j}]: {matriz_personas[i][j]}")