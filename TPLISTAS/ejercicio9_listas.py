#9) Representar un tablero de Ta-Te-Ti como una lista de listas (3x3).
#● Inicializarlo con guiones "-" representando casillas vacías.
#● Permitir que dos jugadores ingresen posiciones (fila, columna) para colocar "X" o "O".
#● Mostrar el tablero después de cada jugada.
print("Te presentamos el tablero Ta-Te-Ti")

cant_filas = 3
cant_columnas = 3

matriz_tateti = [["-"] * cant_columnas for tateti in range(cant_filas)]

turno = "X"

while True:


    for i in range(cant_filas):
        for j in range(cant_columnas):
            print(matriz_tateti[i][j], end=" ")
        print()
    print()

    print(f"Turno del jugador {turno}")

    fila = int(input("Ingrese fila (0-2): "))
    columna = int(input("Ingrese columna (0-2): "))

    if matriz_tateti[fila][columna] == "-":
        matriz_tateti[fila][columna] = turno

        if turno == "X":
            turno = "O"
        else:
            turno = "X"
    else:
        print("Casilla ocupada")