#13) Dada la siguiente lista de puntajes de un videojuego:
#● Mostrar el puntaje más alto y el más bajo.
#● Mostrar la lista ordenada de mayor a menor (ranking).
#● Indicar en qué posición del ranking se encuentra el puntaje 990.

puntajes = [450, 1200, 875, 990, 300, 1500, 640]

puntaje_mas_alto=puntajes[0]
puntaje_mas_bajo=puntajes[0]

for i in puntajes:
    if i > puntaje_mas_alto:
        puntaje_mas_alto=i
    if i < puntaje_mas_bajo:
        puntaje_mas_bajo=i

print(f"El puntaje mas alto es: {puntaje_mas_alto} y el mas bajo es {puntaje_mas_bajo}")

indice_puntaje=puntajes.index(990)

print(f"El puntaje 990 se encuentra en el indice: {indice_puntaje+1}")