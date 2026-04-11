#7) Crear una matriz (lista anidada) de 7x2 con las temperaturas mínimas y máximas de una semana.
#● Calcular el promedio de las mínimas y el de las máximas.
#● Mostrar en qué día se registró la mayor amplitud térmica

import random

matriz_dias = ["Lunes","Martes","Miercoles","Jueves","Viernes","Sabado","Domingo"]
matriz_temperatura= []

filas=7
columnas=2

for i in range(filas):
        minima = random.randint(8, 18)
        maxima = random.randint(20, 30)
        matriz_temperatura.append([minima, maxima])

matriz_dias_temp=[[matriz_dias], [matriz_temperatura]]

cant_filas=len(matriz_dias_temp)
cant_columnas=len(matriz_dias_temp[0])

for fila in range(cant_filas):
    for columna in range(cant_columnas):
        print(matriz_dias_temp[fila][columna], end="")
    print()

suma_min = 0

suma_max = 0

for i in range(7):
     suma_min += matriz_temperatura[i][0]
     suma_max += matriz_temperatura[i][1]

promedio_min = suma_min / 7
promedio_max = suma_max / 7

mayor_amplitud = 0
dia_mayor = ""

for i in range(7):
    amplitud = matriz_temperatura[i][1] - matriz_temperatura[i][0]
    
    if amplitud > mayor_amplitud:
        mayor_amplitud = amplitud
        dia_mayor = matriz_dias[i]
    

print(f"Promedio de minima: {promedio_min:.2f}, promedio de maxima: {promedio_max:.2f} y el dia con mayor amplitud termica es: {dia_mayor}")