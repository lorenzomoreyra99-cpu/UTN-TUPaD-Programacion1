#10) Una tienda registra las ventas de 4 productos durante 7 días, en una matriz de 4x7.
#● Mostrar el total vendido por cada producto.
#● Mostrar el día con mayores ventas totales.
#● Indicar cuál fue el producto más vendido en la semana.

import random

productos = ["Leche", "Pan", "Huevos", "Queso"]
dias = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes", "Sábado", "Domingo"]

cant_productos = len(productos)
cant_dias = len(dias)

matriz_productos=[]

for i in range(cant_productos):
    filas=[]
    for j in range(cant_dias):
        ventas=random.randint(10, 50)
        filas.append(ventas)
    matriz_productos.append(filas)


for filas in matriz_productos:    
    print(filas)

print("Total vendido por cada producto: ")

total_vendido=[]
for i in range(cant_productos):
    total=0
    for j in range(cant_dias):
        total+= matriz_productos[i][j]
    total_vendido.append(total)
    print(f"{productos[i]}: {total} unidades")

dia_acumulado=0
dia_mas_vendido=0
for j in range(cant_dias):
    suma_dia=0
    for i in range(cant_productos):
        suma_dia+=matriz_productos[i][j]
    if suma_dia > dia_acumulado:
        dia_acumulado=suma_dia
        dia_mas_vendido=j
print(f"El dia con mas ventas es {dias[dia_mas_vendido]}")
    


mayor_ventas = 0
producto_mayor = 0
for i in range(cant_productos):
    if total_vendido[i] > mayor_ventas:
        mayor_ventas = total_vendido[i]
        producto_mayor = i

print(f"El producto más vendido fue {productos[producto_mayor]} con {mayor_ventas} unidades")