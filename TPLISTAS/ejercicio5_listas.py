#5) Crear una lista con los nombres de 8 estudiantes presentes en clase.
#● Preguntar al usuario si quiere agregar un nuevo estudiante o eliminar uno existente.
#● Mostrar la lista final actualizada

estudiantes=["Juan","Pedro","Camila","Natalia","Candela","Gian","Julian","Tomas"]
print(estudiantes)
while True:
    opcion=input("Si desea agragar un nuevo estudiante presione 1, si desea eliminar un estduainte presione 2, si desea abandonar el sistema presione 3: ")
    opcion_int=int(opcion)
    if opcion_int == 1:
        estudiante_agregado=input("Ingrese el nombre del nuevo estudiante: ")
        estudiantes.append(estudiante_agregado)
        print(f"Nueva lista: {estudiantes}")
    elif opcion_int == 2:
        estudiante_eliminado=input("Ingrese el nombre del estudiante a eliminar: ") #Me gustaria una ayuda para que usuario ingrese nombre en minuscula y sea valido
        estudiantes.remove(estudiante_eliminado)
        print(f"Nueva lista: {estudiantes}")
    elif opcion_int == 3:
        print(f"Nueva lista: {estudiantes}")
        break
    print("Saludos!")