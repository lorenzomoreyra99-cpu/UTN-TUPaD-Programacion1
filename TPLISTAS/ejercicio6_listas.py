#6) Dada una lista con 7 números, rotar todos los elementos una posición hacia la derecha (el último pasa a ser el primero)

lista=[1,2,3,4,5,6,7]

num_eliminado=lista.pop()

lista.insert(0, num_eliminado)

print(lista)