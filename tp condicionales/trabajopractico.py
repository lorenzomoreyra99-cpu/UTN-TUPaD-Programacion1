#actividad 1
edad=int(input("Por favor ingrese su edad: "))

if edad >= 18:
    print("Usted es mayor de edad")

#actividad 2

nota=int(input("Por favor ingrese su nota: "))

if nota >= 6:
    print("Aprobado")
else:
    print("Desaprobado")

#actividad 3

numero=int(input("Ingrese un numero: "))

if numero % 2 == 0:
    print("Ha ingresado un numero par")
else:
    print("Por favor ingrese un numero par")

#actividad 4

edad=int(input("Por favor ingrese su edad: "))

if edad < 12:
    print("Usted es un niño")
elif edad >= 12 and (edad < 18):
    print("Usted es un adolescente")
elif edad >= 18 and (edad < 30):
    print("Ustdes es un adulto joven")
else:
    print("Ustdes es un adulto mayor")

#actividad 5

contraseña=input("Ingrese una contraseña de entre 8 y 14 caracteres: ")

if len(contraseña) >= 8 and (len(contraseña) <= 14):
    print("Ha ingresado una contraseña correcta")
else: 
    print("Contraseña invalida")

#actividad 6

consumo=int(input("Ingrese su consumo mensual de energia: "))

if consumo <= 150:
    print("Consumo bajo")
elif consumo >= 150 and (consumo <= 300):
    print("Consumo medio")
elif consumo >= 300 and consumo <= 500:
    print("Consumo alto")
else:
    print("Considere medidas de ahorro energetico")

#actividad 7 
texto=str(input("Escriba una palabra: "))

if texto[-1].lower() in "aeiou":
    texto += "!"
    print(texto) 
else:
    print(texto)

#actividad 8

nombre=str(input("Ingrese su nombre: "))
numero=int(input("Ingrese 1 si quierese su nombre en mayuscula, 2 si lo quiere en minuscula y 3 la primera en mayuscula: "))

if nombre and (numero == 1):
    print(nombre.upper())
elif nombre and (numero == 2):
    print(nombre.lower())
elif nombre and (numero == 3):
    print(nombre.title())

#actividad 9

magnitud=int(input("Escriba la magnitud del terremoto: "))

if magnitud < 3:
    print("Muy leve")
elif magnitud >= 3 and magnitud < 4:
    print("Leve")
elif magnitud >= 4 and magnitud < 5:
    print("Moderado")
elif magnitud >= 5 and magnitud < 6:
    print("Fuerte")
elif magnitud >= 6 and magnitud < 7:
    print("Muy fuerte")
elif magnitud >= 7:
    print("Extremo")

#actividad 10

hemisferio=input("Por favor ingrese su hemisferio (N/S): ").upper()
mes=int(input("Ingrese el mes actual en numero (1 al 12): "))
dia=int(input("Ingrese el dia actual (1-31): "))

if (1 <= mes <= 12) and (1 <= dia <= 31):
    match hemisferio:
        case "S":
            if(mes == 12 and dia >=21) or (mes == 3 and dia >= 20) or (mes == 1 and mes == 2):
                print("Verano")
            elif (mes== 3 and dia >= 21) or (mes==6 and dia >=20) or (mes == 4 and mes == 5):
                print("otoño")
            elif (mes== 6 and dia >= 21) or (mes==9 and dia >=20) or (mes == 7 and mes == 8):
                print("invierno")
            else:
                print("Primavera")
        case "N":
            if(mes == 12 and dia >=21) or (mes == 3 and dia >= 20) or (mes == 1 and mes == 2):
                print("Invierno")
            elif (mes== 3 and dia >= 21) or (mes==6 and dia >=20) or (mes == 4 and mes == 5):
                print("Primaveraño")
            elif (mes== 6 and dia >= 21) or (mes==9 and dia >=20) or (mes == 7 and mes == 8):
                print("Verano")
            else:
                print("Otoño")
        case _:
            print("Hemisferio herroneo.")


   
