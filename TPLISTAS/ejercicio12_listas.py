#12) Pedir al usuario que ingrese 8 números enteros y almacenarlos en una lista.
#● Mostrar la lista original.
#● Mostrar la lista ordenada de menor a mayor.
#● Mostrar la lista ordenada de mayor a menor.

lista_num=[0]*8

for i in range(8):
    lista_num[i]=input("Ingrese 8 numeros enteros: ")
print(lista_num)

lista_menor_mayo=sorted(lista_num)

print(f"Lista ordenada de menor a mayor: {lista_menor_mayo}")

lista_menor_mayo.reverse()

print(f"Lista ordenada de mayor a menor: {lista_menor_mayo}")