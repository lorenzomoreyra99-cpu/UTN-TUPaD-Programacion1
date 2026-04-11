#1) Crear una lista con las notas de 10 estudiantes.
#● Mostrar la lista completa.
#● Calcular y mostrar el promedio.
#● Indicar la nota más alta y la más baja.

notas=[8.5,2,4,5.5,6.9,8.1,7.4,10,3.4,7.2]
print(f"Las notas 10 son las siguientes:{notas}")

cantidad_notas=len(notas)
cant_suma=0

for i in notas:
    cant_suma+=i

promedio=cant_suma/cantidad_notas
print(f"El promedio de notas es: {promedio}")

nota_mas_alta=notas[0]
nota_mas_baja=notas[0]

for i in notas:
    if i < nota_mas_baja:
        nota_mas_baja=i

for i in notas:
    if i > nota_mas_alta:
        nota_mas_alta=i

print(f"La nota mas baja es {nota_mas_baja} y la mas alta es {nota_mas_alta}")

