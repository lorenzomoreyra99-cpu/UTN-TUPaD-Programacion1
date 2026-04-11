#11) Crear una lista con los nombres de 10 estudiantes.
#● Solicitar al usuario que ingrese un nombre a buscar.
#● Indicar si el nombre se encuentra en la lista.
#● Mostrar la posición en la que aparece.
#● Si no se encuentra, informar que no está en la lista.

nombres = ["Juan", "Maria", "Pedro", "Camila", "Sofia", "Gian", "Juliana", "Tomas", "Lucas", "Valentina"]

print(nombres)

while True:
    nombre_a_buscar=input("Ingrese un nombre que desee buscar: ")
    if nombre_a_buscar in nombres:
        indice=nombres.index(nombre_a_buscar)
        print(f"Nombre localizado en la ubicacion: {indice+1}")
        break     
    else:
        print("Error ingrese un nombre valido: ")