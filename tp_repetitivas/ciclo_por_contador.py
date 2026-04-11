#se va a repetir una accion mientras una expresion logica sea verdadera.
cont=1 #donde se suma el contador
while cont < 5:
    print("Ingrese un numero",cont) #se inprime 10 veces
    cont=cont+1 #variable que cuenta

print("--------")

cont=5
while cont > 0:
    print("Ingrese un numero",str(cont) + "", end="") #se inprime 10 veces
    cont=cont-1