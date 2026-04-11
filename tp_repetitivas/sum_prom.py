cant_numeros = 5 #establece hasta donde va el rango
suma = 0 #varibale que lleva acumulada la sumatoria

for cont in range(1,cant_numeros+1): #+1 para que llegue de 1 a 5
    print("ingrese un numero", cont) #cont en este print se una para contar las veces que pide el numero al usuario
    num = int(input()) #variable que usamos para sumarle numeros a suma
    suma += num #aca suma almacena y acumula los num que escriba el susuario

print("La sumatoria es", suma, "el promedio es", suma/cant_numeros)