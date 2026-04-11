#2) Pedir al usuario que cargue 5 productos en una lista.
#● Mostrar la lista ordenada alfabéticamente. Investigue el uso del método sorted().
#● Preguntar al usuario qué producto desea eliminar y actualizar la lista.

productos=[0]*5

print("A continuacion ingrese 5 productos: ")

for i in range(5):
    productos[i]=input("Ingrese 5 productos: ")

print(f"Los productos que cargaste fueron: {productos}")
print("/-------------------/")
productos=sorted(productos)
print(f"Tus productos ordenados alfabeticamente: {productos}")

print("Desea eliminar algun elemento?")
while True:
    opcion=input("Presione 1 para eliminar productos, presione 2 para salir: ")
    opcion_int=int(opcion)
    if opcion_int == 1:
            producto_eliminado=input("Ingrese el producto que desea eliminar: ")
            if producto_eliminado in productos:
                productos.remove(producto_eliminado)
                print("Producto eliminado correctamente")
            else:   
                producto_eliminado=input("Error. Escriba un producto que haya ingresado: ")
                productos.remove(producto_eliminado)
                print("Producto eliminado correctamente")
    if opcion_int == 2:
            print("Proceso terminado.")
            break

print(f"La lista actulizada es: {productos}")

