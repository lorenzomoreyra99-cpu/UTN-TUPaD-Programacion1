num = int(input("Ingrese un numero entero: "))

suma = 0
if num >= 0 :
    for i in range(num+1):
   
        suma += i
    print("La suma es", suma)

cant_numeros = 100

cant_inpares = 0
cant_pares = 0
cant_neg = 0
cant_pos = 0

cant_numeros=int(input("Ingrese 100 numeors"))

for i in range(cant_pares):
    if i % 2 != 0:
        cant_inpares+=1
    if i % 2 == 0:
        cant_pares+=1
    if i < 0:
        cant_neg+=1
    if i >= 0:
        cant_pos+=1
print(f"la cantidad de pares es {cant_pares}, de inpares es {cant_inpares} de positivos es {cant_pos} de negativos es {cant_neg}")