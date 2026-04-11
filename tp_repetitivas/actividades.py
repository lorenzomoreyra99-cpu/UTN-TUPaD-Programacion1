#actvididad 1
for cont in range(101):
    print(cont)

#actividad 2

numero = int(input("Ingresa un número entero: "))  
digitos = len(str(abs(numero)))  
print(f"El número {numero} tiene {digitos} dígitos.")

#actividad 3

n1 = int(input("Ingrese un primer numero :")) 
n2 = int(input("Ingrese un segundo numero: ")) 

suma=0 
if n1 < n2: 
    for i in range (n1+1,n2):
         suma = suma + i 
print(f"La suma entre sus numeros enteros es: {suma}") 

#actividad 4

print("Ingrese numeros enteros para sumarlos entre si. Ingrese 0 para detener la suma.")

suma=0

while True:
    numero = int(input("Ingrese un numero: "))
    if numero==0:
        break
    suma += numero

print(f"La suma de sus numeros es: {suma}")

#actividad 5

i = ""

while i != 6:
    i = int(input("Ingrese un numero entre 0 y 9: "))
    
print("Adiviaste el numero!")
  
#actividad 6

for i in range(0,101,2):
    print(i)

#actividad 7 

entero=int(input("Ingrese un numero entero: "))

for i in range(0,entero-1):
    entero += i

print(f"La suma de los numeros comprendidos entre 0 y su numero entero es: {entero} ")

#atividad 8

pares = 0
inpares = 0
positivos = 0
negativos = 0

for i in range(20):
    numero=int(input("Ingrese 100 numeros enteros: "))
    if numero % 2 == 0:
       pares += 1
    if numero % 2 != 0:
        inpares += 1
    if numero > 0:
        positivos += 1
    if numero < 0:
        negativos += 1

print(f"La cantidad de numeros pares es:{pares}, La cantidad de inpares es: {inpares}, la cantidad de positivos es: {positivos} y la cantidad de negativos es: {negativos} ")

#actividad 9

suma = 0
cantnumeros=0
print("Ingrese 100 numeros enteros para calcular la media. Ingrese 0 para calcular la cantidad ingresada hasta el momento.")

for i in range(100):
    numero = int(input("Ingrese un numero: "))
    if numero == 0:
        break
    suma = suma + numero 
    cantnumeros+=1
    media = suma / cantnumeros

print(f"La media hasta el momento es: {media} ")

#actividad 10

numero = int(input("Ingrese un número entero: "))
invertido = 0
numero_original = numero  

while numero != 0:
    digito = numero % 10           
    invertido = invertido * 10 + digito  
    numero = numero // 10

print(f"El número {numero_original} invertido es: {invertido}") 