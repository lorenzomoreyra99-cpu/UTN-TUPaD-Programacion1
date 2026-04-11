#3) Generar una lista con 15 números enteros al azar entre 1 y 100.
#● Crear una lista con los pares y otra con los impares.
#● Mostrar cuántos números tiene cada lista.

lista_num=[]
num_pares=[]
num_inpares=[]

import random

for i in range(15):
    lista_num.append(random.randint(1, 100))
print(lista_num)

for i in lista_num:
    if i % 2 == 0:
        num_pares+=[i]
    else:
        num_inpares+=[i]

print(f"Pares: {num_pares}")
print(f"Impares: {num_inpares}")

cant_lista_pares=len(num_pares)
cant_lista_inmpares=len(num_inpares)

print(f"La lista de numeros pares tiene {cant_lista_pares} numeros")
print(f"La lista de inpares tiene {cant_lista_inmpares} numeros")