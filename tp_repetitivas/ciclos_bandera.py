umbral = 10 #limite al que queremos llegar
sumatoria = 0 #variable donde se acumulan y los num q ponga el usuario hasta llegar al umbral
cont = 0 #arranca en 0 pq en el cont de abajo se actuliza en 1

while sumatoria < umbral: #mientras la sumatoria de los num ingresados sema menos al umbral se va a seguir imprimindo
    cont+=1 #aca se actuliza el cont que se imprime
    print("Ingrese un numero: ", cont) #cont muestra la cantidad de veces q imprime
    num = int(input()) #num q pido al usuario
    sumatoria += num # aca cada vez q se ponga un numero se acumula y suma hasta llegar al umbral, cuando llega corta el ciclo
print("La sumatoria es", sumatoria, "el pormedio de valores leidos es", sumatoria/cont)

