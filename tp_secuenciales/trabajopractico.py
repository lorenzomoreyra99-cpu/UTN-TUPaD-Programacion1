#actividad 1
print("Hola Mundo")

#actividad 2

nombre=input("¿Tu nombre?")

print(f"Hola {nombre}")

#actividad 3
nombre=input ("Ingrese su Nombre")

apellido=input ("iIngrese su Apellido")

edad=int(input ("Ingrese su Edad"))

residencia=input ("Lugar de residencia")

print(f"Hola {nombre} {apellido}, wow {edad} años que joven eres! Nos agrada saber que vives en {residencia}")

#actividad 4

radio=int(input("Ingrese el radio de un circulo: "))

pi=3.14159

area=pi * radio * radio

perimetro=2 * pi * radio

print(f"El area de un circulo es {area} y su perimetro es {perimetro}")

#actividad 5

segundos=int(input("Ingrese una cantidad de segundos: "))

hora=3600

resultado= segundos  / hora

print(f"La cantidad de segundos que elegiste equivale a {resultado} hora/as")

#actividad 6

numero=int(input("Ingrese un numero: "))
print("Su tabla de multiplicar es: ")
print(numero * 1)
print(numero * 2)
print(numero * 3)
print(numero * 4)
print(numero * 5)
print(numero * 6)
print(numero * 7)
print(numero * 8)
print(numero * 9)
print(numero * 10)

#actividad 7

print("Escribe dos numeros enteros distinto del 0")

a=int(input("Primer numero: "))
b=int(input("Segundo numero: "))

suma=a+b
resta=a-b
mult=a*b
div=a/b

print(f"Se obtienen los siguientes resultados suma: {suma}, resta: {resta}, multiplicacion: {mult}, division: {div}")

#actividad 8

peso=float(input("Indique su peso en kg: "))
altura=float(input("Indique su altura en mestros: "))

indice= peso / (altura**2)

print(f"Su indice de masa corporal es: {indice} ")

#actividad 9

celsius=float(input("Por favor indique una temperatura en grados celsius: "))

fahrenheit= 9 / 5 * celsius + 32

print(f"El equivalente a grados fahrenheit es : {fahrenheit}")

#actividad 10

print("Por favor escribe 3 numeros")
a=int(float(input("Primer numero: ")))
b=int(float(input("Segundo numero: ")))
c=int(float(input("Tercer numero: ")))

promedio= (a + b + c) / 3

print(f"El promedio de tus numeros es: {promedio}")
