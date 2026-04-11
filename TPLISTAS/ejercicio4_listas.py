#4) Dada una lista con valores repetidos:
#● Crear una nueva lista sin elementos repetidos.
#● Mostrar el resultado.

datos=[1,3,5,3,7,1,9,5,3]
datos_nuevos=[]

for i in datos:
    if i not in datos_nuevos:
        datos_nuevos.append(i)
print(datos_nuevos)